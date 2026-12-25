"""get_wraps.py FOLDER: the 37 published wraps of PHerc. 139 (w023 to w059) on the 9.362 um scan, from the open data of the Vesuvius Challenge, one tifxyz a wrap. Files that are already there whole are not fetched again, so after a broken connection just start it once more"""
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = 'https://vesuvius-challenge-open-data.s3.amazonaws.com/'
MESH = '-on-20250728140407-9.362um-t2.tifxyz/'


def get(url, tries=6):
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return r.read()
        except OSError:
            if i == tries - 1:
                raise
            time.sleep(2 ** i)


def keys(prefix):
    token = ''
    while True:
        x = get(f'{ROOT}?list-type=2&prefix={prefix}{token}').decode()
        yield from ((k, int(s)) for k, s in re.findall(r'<Key>([^<]+)</Key>.*?<Size>(\d+)</Size>', x))
        t = re.search(r'<NextContinuationToken>([^<]+)', x)
        if not t:
            return
        token = '&continuation-token=' + urllib.request.quote(t[1], safe='')


out = Path(sys.argv[1])
x = get(f'{ROOT}?list-type=2&prefix=PHerc0139/segments/&delimiter=/').decode()
n = 0
for seg in re.findall(r'<Prefix>(PHerc0139/segments/[^<]*-(w\d{3})_[^<]*/)</Prefix>', x):
    files = [k for k in keys(seg[0] + 'mesh/') if MESH in k[0]]
    if files:
        (out / seg[1]).mkdir(parents=True, exist_ok=True)
        for k, size in files:
            f = out / seg[1] / k.rsplit('/', 1)[1]
            if not f.exists() or f.stat().st_size != size:
                f.write_bytes(get(ROOT + urllib.request.quote(k)))
        n += 1
        print(seg[1], len(files), 'files', flush=True)
print(n, 'wraps in', out)
if n != 37:
    sys.exit('there should be 37')
