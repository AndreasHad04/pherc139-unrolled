"""compare_wraps.py TURNS_DIR WRAPS_DIR OUT.json

Compares two sets of flattened sheets (tifxyz folders) of one scroll with no reference surface:
  double   share of a set's surface that lies within 3 voxels of ANOTHER sheet of the same set. Two windings cannot be at the same place, so this counts surface that repeats a sheet
  cover    for every turn of the first set: how much of it the second set covers (within 6 voxels), inside the planes the second set reaches
Both sets are filled in to a 4 voxel grid first (bilinear between the nodes of the mesh)."""
import argparse
import json
import re
from pathlib import Path

import cv2
import numpy as np
import tifffile
from scipy.spatial import cKDTree

GRID, NEAR, COVER = 4, 3.0, 6.0


def number(name):
    return int(re.search(r'(\d+)[a-z]?$', name)[1])


def load(folder):
    q = [tifffile.imread(folder / f'{c}.tif').astype(np.float32) for c in 'zyx']
    ok = (np.stack(q) > 0).all(0)
    s = int(round(1 / json.loads((folder / 'meta.json').read_text())['scale'][0] / GRID))
    h, w = ok.shape
    ys, xs = np.arange((h - 1) * s + 1) / s, np.arange((w - 1) * s + 1) / s
    mx, my = np.meshgrid(xs.astype(np.float32), ys.astype(np.float32))
    full = cv2.remap(ok.astype(np.float32), mx, my, cv2.INTER_LINEAR) > 0.999
    return np.stack([cv2.remap(c, mx, my, cv2.INTER_LINEAR) for c in q], -1)[full]


def area(folder, um, lo=-np.inf, hi=np.inf):
    """cm2 of the mesh itself, every quad with four nodes, measured in 3D"""
    q = np.stack([tifffile.imread(folder / f'{c}.tif').astype(np.float64) for c in 'zyx'], -1)
    ok = (q > 0).all(-1)
    a, b, c, d = q[:-1, :-1], q[1:, 1:], q[1:, :-1], q[:-1, 1:]
    z = (a + b + c + d)[..., 0] / 4
    k = ok[:-1, :-1] & ok[1:, 1:] & ok[1:, :-1] & ok[:-1, 1:] & (z >= lo) & (z <= hi)
    return float(np.linalg.norm(np.cross((b - a)[k], (d - c)[k]), axis=-1).sum()) / 2 * (um * 1e-4) ** 2


def double(folders, lo, hi):
    """one sheet after the other, only its three neighbours on each side are in memory"""
    out, total, twice, kept, trees = {}, 0, 0, {}, {}
    num = {number(f.name): f for f in folders}

    def points(n):
        if n not in kept:
            x = load(num[n])
            kept[n] = x[(x[:, 0] >= lo) & (x[:, 0] <= hi)]
        return kept[n]

    def tree(n):
        if n not in trees:
            trees[n] = cKDTree(points(n))
        return trees[n]
    for n in sorted(num):
        for m in [m for m in kept if m < n - 3]:
            del kept[m]
            trees.pop(m, None)
        x = points(n)[::7]
        if len(x) == 0:
            continue
        near = np.zeros(len(x), bool)
        for m in range(n - 3, n + 4):
            if m != n and m in num and len(points(m)):
                near |= np.isfinite(tree(m).query(x, distance_upper_bound=NEAR, workers=-1)[0])
        out[num[n].name] = round(float(near.mean()), 4)
        total += len(x)
        twice += int(near.sum())
    return dict(share=round(twice / total, 4), each=out)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('turns'), ap.add_argument('wraps'), ap.add_argument('out')
    a = ap.parse_args()
    find = lambda d: sorted(f for f in Path(d).expanduser().iterdir() if (f / 'z.tif').exists())  # noqa: E731
    A, B = find(a.turns), find(a.wraps)
    um = json.loads((A[0] / 'meta.json').read_text()).get('voxel_um', 9.362)
    P, I = [], []
    for f in B:
        P.append(load(f))
        I.append(np.full(len(P[-1]), number(f.name)))
    P, I = np.concatenate(P), np.concatenate(I)
    lo, hi = P[:, 0].min(), P[:, 0].max()
    r = dict(planes=[float(lo), float(hi)], turns=double(A, lo, hi), wraps=double(B, lo, hi), cover={})
    print('double, turns', r['turns']['share'], 'wraps', r['wraps']['share'], flush=True)
    t = cKDTree(P)
    for f in A:
        whole, inside = area(f, um), area(f, um, lo, hi)
        r['cover'][f.name] = e = dict(cm2=round(whole, 1), in_planes=round(inside, 1), covered=0.0, by={})
        x = load(f)
        x = x[(x[:, 0] >= lo) & (x[:, 0] <= hi)][::5]
        if len(x) == 0:
            continue
        d, i = t.query(x, distance_upper_bound=COVER, workers=-1)
        k = np.isfinite(d)
        u, c = np.unique(I[i[k]], return_counts=True)
        e['covered'] = round(float(k.mean()) * inside, 1)
        e['by'] = {int(u[j]): round(int(c[j]) / len(x) * inside, 1) for j in np.argsort(-c)[:4]}
    r['total'] = dict(turns_cm2=round(sum(v['cm2'] for v in r['cover'].values()), 1), turns_in_planes_cm2=round(sum(v['in_planes'] for v in r['cover'].values()), 1), wraps_cm2=round(sum(area(f, um) for f in B), 1), covered_cm2=round(sum(v['covered'] for v in r['cover'].values()), 1))
    Path(a.out).expanduser().write_text(json.dumps(r, indent=1))
    print(len(A), 'turns,', len(B), 'wraps,', r['total'])
