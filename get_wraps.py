"""get_wraps.py FOLDER: the 37 published wraps of PHerc. 139 (w023 to w059) on the 9.362 um scan, from the open data of the Vesuvius Challenge, one tifxyz a wrap"""
import re
import sys
import urllib.request
from pathlib import Path

ROOT = 'https://vesuvius-challenge-open-data.s3.amazonaws.com/'
MESH = '-on-20250728140407-9.362um-t2.tifxyz/'


def keys(prefix):
    token = ''
    while True:
        x = urllib.request.urlopen(f'{ROOT}?list-type=2&prefix={prefix}{token}').read().decode()
        yield from re.findall(r'<Key>([^<]+)', x)
        t = re.search(r'<NextContinuationToken>([^<]+)', x)
        if not t:
            return
        token = '&continuation-token=' + urllib.request.quote(t[1], safe='')


out = Path(sys.argv[1])
x = urllib.request.urlopen(f'{ROOT}?list-type=2&prefix=PHerc0139/segments/&delimiter=/').read().decode()
n = 0
for seg in re.findall(r'<Prefix>(PHerc0139/segments/[^<]*-(w\d{3})_[^<]*/)</Prefix>', x):
    files = [k for k in keys(seg[0] + 'mesh/') if MESH in k]
    if files:
        (out / seg[1]).mkdir(parents=True, exist_ok=True)
        for k in files:
            urllib.request.urlretrieve(ROOT + k, out / seg[1] / k.rsplit('/', 1)[1])
        n += 1
        print(seg[1], len(files), 'files', flush=True)
print(n, 'wraps in', out)
