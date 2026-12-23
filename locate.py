"""locate.py turns Z Y X          which turn passes through a point of the scan, and where on its mesh
locate.py turns SEGMENT_FOLDER  which turns a tifxyz segment of yours lies on

Coordinates are voxels of the 9.362 um scan 20250728140407. A segment that starts at another angle lies on two
neighbouring turns, that is normal. Three or more turns mean that the segment, or our turn, changes sheet somewhere."""
import argparse
import json
from pathlib import Path

import numpy as np
import tifffile
from scipy.spatial import cKDTree

UM = 9.362


def load(folder):
    q = np.stack([tifffile.imread(folder / f'{c}.tif') for c in 'zyx'], -1).astype(np.float32)
    return q, (q > 0).all(-1)


def near(q, ok, p):
    """distance of every point in p to the sheet (bilinear between its nodes), and the row and column there"""
    ok_near = ok & ((q > p.min(0) - 40) & (q < p.max(0) + 40)).all(-1)
    rc = np.argwhere(ok_near)
    if len(rc) < 4:
        return np.full(len(p), np.inf), np.zeros((len(p), 2))
    d0, k = cKDTree(q[ok_near], balanced_tree=False, compact_nodes=False).query(p, distance_upper_bound=60)
    lost = k == len(rc)
    k[lost] = 0
    s = np.arange(-4, 5) / 4
    a, b = (u.ravel() for u in np.meshgrid(s, s, indexing='ij'))
    best, at = d0.copy(), rc[k].astype(float)
    for u, v in zip(a, b):
        r, c = rc[k, 0] + u, rc[k, 1] + v
        i, j = np.floor(r).astype(int).clip(0, ok.shape[0] - 2), np.floor(c).astype(int).clip(0, ok.shape[1] - 2)
        f, g = (r - i)[:, None], (c - j)[:, None]
        full = ok[i, j] & ok[i + 1, j] & ok[i, j + 1] & ok[i + 1, j + 1] & (f[:, 0] >= 0) & (f[:, 0] <= 1) & (g[:, 0] >= 0) & (g[:, 0] <= 1)
        x = q[i, j] * (1 - f) * (1 - g) + q[i + 1, j] * f * (1 - g) + q[i, j + 1] * (1 - f) * g + q[i + 1, j + 1] * f * g
        d = np.where(full & ~lost, np.linalg.norm(x - p, axis=1), np.inf)
        w = d < best
        best[w], at[w] = d[w], np.stack([r, c], 1)[w]
    return best, at


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('turns', type=Path)
    ap.add_argument('what', nargs='+', help='Z Y X, or the folder of a segment')
    ap.add_argument('--far', type=float, default=10, help='voxels, farther than this is not on the sheet')
    ap.add_argument('--samples', type=int, default=5000)
    a = ap.parse_args()
    point = len(a.what) == 3
    if point:
        p = np.array([a.what], np.float32)
    else:
        q, ok = load(Path(a.what[0]))
        p = q[ok]
        p = p[np.random.default_rng(0).permutation(len(p))[:a.samples]]
    D, A, T = [], [], []
    for f in sorted(a.turns.iterdir()):
        m = json.loads((f / 'meta.json').read_text())
        lo, hi = (np.array(b[::-1]) for b in m['bbox'])                    # stored as x, y, z
        if ((p >= lo - 60) & (p <= hi + 60)).all(1).any():
            d, at = near(*load(f), p)
            D.append(d), A.append(at), T.append(m['turn'])
    if not T:
        raise SystemExit('no turn reaches that place')
    D, A, T = np.array(D), np.array(A), np.array(T)
    if point:
        for k in np.argsort(D[:, 0])[:3]:
            if np.isfinite(D[k, 0]):
                print(f'turn {T[k]:3d}  {D[k, 0] * UM / 1000:6.3f} mm away  mesh PHerc0139_t{T[k]:03d}  row {A[k, 0, 0]:.0f}  column {A[k, 0, 1]:.0f}')
        return
    k = D.argmin(0)
    on = D.min(0) <= a.far
    print(f'{len(p)} points of the segment, {100 * on.mean():.1f} % within {a.far * UM:.0f} um of a turn')
    for t in np.unique(k[on]):
        w = on & (k == t)
        if w.mean() >= 0.01:
            r, c = A[t, w].min(0), A[t, w].max(0)
            print(f'turn {T[t]:3d}  {100 * w.mean():5.1f} %  rows {r[0]:.0f} to {c[0]:.0f}, columns {r[1]:.0f} to {c[1]:.0f}, typical distance {np.median(D[t, w]) * UM:.0f} um')


if __name__ == '__main__':
    main()
