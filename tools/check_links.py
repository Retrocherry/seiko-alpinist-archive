#!/usr/bin/env python3
"""Checks that every remotely linked photograph still answers with an image."""
import re, glob, html, concurrent.futures as cf, urllib.request
t = ''.join(open(f).read() for f in glob.glob('*.html') + glob.glob('watches/*.html'))
U = sorted({html.unescape(u) for u in re.findall(r'<img[^>]*? src="(https?:[^"]+)"', t)})
def ok(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=25); return u, r.headers.get('content-type', '').startswith('image')
    except Exception as e: return u, False
bad = [u for u, g in cf.ThreadPoolExecutor(12).map(ok, U) if not g]
print(len(U), 'remote images,', len(bad), 'broken'); print('\n'.join(bad))
