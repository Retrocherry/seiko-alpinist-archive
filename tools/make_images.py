#!/usr/bin/env python3
"""Responsive AVIF + JPEG derivatives for the photographs the site uses (needs Pillow).
Run after adding an image:  python3 tools/make_images.py   ->  assets/photo/<id>-<width>.{avif,jpg}"""
import json, sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageOps
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets' / 'photo'
WIDTHS = (640, 1280, 1920)
GREY = {'hakuba-sanzan'}            # also exported in greyscale for the 1959 panel
def one(job):
    ident, src, grey = job
    im = ImageOps.exif_transpose(Image.open(ROOT / src)).convert('RGB')
    if ident == 'tsurugi-glacier': im = im.crop((0, 0, im.width, int(im.height * .74)))   # labels printed on the lower edge
    if grey: im = ImageOps.grayscale(im).convert('RGB'); ident += '-grey'
    made = []
    if (OUT / f'{ident}-640.avif').exists() and '--force' not in sys.argv: return ident, im.width, im.height, len(list(OUT.glob(f'{ident}-*.avif')))
    for w in WIDTHS:
        ww = min(w, im.width)
        if made and ww == made[-1]: break
        r = im.resize((ww, round(im.height * ww / im.width)), Image.LANCZOS)
        r.save(OUT / f'{ident}-{w}.avif', quality=58 if w > 700 else 55, speed=7)
        if w == 1280 or im.width < 1280 and not made: r.save(OUT / f'{ident}-1280.jpg', quality=78, optimize=True, progressive=True)
        made.append(ww)
    return ident, im.width, im.height, len(made)
if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    M = []
    for f in ('images.json', 'images_cc.json'):
        for i in json.loads((ROOT / 'research' / f).read_text())['images']:
            if i.get('file') and (ROOT / i['file']).exists(): M.append((i['id'], i['file']))
    jobs = [(i, f, False) for i, f in M] + [(i, f, True) for i, f in M if i in GREY]
    with ProcessPoolExecutor() as ex: res = list(ex.map(one, jobs))
    (ROOT / 'data').mkdir(exist_ok=True)
    (ROOT / 'data' / 'photos.json').write_text(json.dumps({a: {'w': w, 'h': h, 'n': n} for a, w, h, n in res}, indent=0))
    print(len(res), 'photos')
