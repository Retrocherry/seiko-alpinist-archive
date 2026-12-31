#!/usr/bin/env python3
"""Normalises research/*.json into one list of models (imported by build.py).

Every value that the research could not verify stays None and renders as "Unknown".
"""
import json, re, html, os, math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
import time
V = str(int(time.time()))
R = ROOT / 'research'
def load(name, default=None):
    p = R / name
    return json.loads(p.read_text()) if p.exists() else (default if default is not None else {})

vintage, sarb, prospex = load('vintage.json'), load('sarb.json'), load('prospex.json')
digital, regional = load('digital.json'), load('regional.json')
context, images = load('context.json'), load('images.json', {'images': []})
for extra in ('images_official2.json', 'images_cc.json', 'images_owner.json', 'images_digital.json'):          # later photo passes
    images['images'] += load(extra, {'images': []}).get('images', [])
curation = load('curation.json')          # editorial decisions (series text, story overrides, image picks)

E = lambda s: html.escape(str(s if s is not None else ''), quote=True)
def num(x):
    if x is None: return None
    if isinstance(x, (int, float)): return x
    m = re.search(r'-?\d+(?:\.\d+)?', str(x))
    return float(m.group()) if m else None
def clean_num(x):
    n = num(x)
    if n is None: return None
    return int(n) if float(n).is_integer() else n

CC_PAGES = {'6R15', '6R35', '6R54', '6R55', '6L35'}
CC_LIST = 'https://calibercorner.com/list-of-seiko-watch-movements'
def cc_url(cal):
    """Caliber Corner page for a calibre; falls back to its Seiko movement list when no page exists."""
    m = re.search(r'\b(\d[A-Z]\d{2})\b', str(cal or '').upper())
    return f"https://calibercorner.com/seiko-caliber-{m.group(1).lower()}/" if m and m.group(1) in CC_PAGES else CC_LIST

# ---------------------------------------------------------------- images
IMG = {i['id']: i for i in images.get('images', [])}
def img_rec(i, alt=None):
    if not i: return None
    if i.get('hotlink') or (i.get('url') and not i.get('file')):
        return {'src': i['url'], 'thumb': i['url'], 'alt': alt or i.get('alt') or i.get('subject'),
                'credit': i.get('credit') or '© Seiko Watch Corporation', 'source': i.get('source_page') or i.get('source_url'),
                'license': 'Official image, linked from Seiko' if 'seiko' in (i.get('credit') or '© Seiko').lower() else ('Owner photo, linked with credit' if 'photo:' in (i.get('credit') or '').lower() else 'Linked from the publisher with credit'), 'hotlink': True, 'transparent': i.get('transparent', True), 'white': i.get('white', False), 'caption': i.get('caption')}
    f = i.get('file'); f9 = i.get('file_900') or f
    return {'src': f, 'thumb': f9, 'alt': alt or i.get('alt') or i.get('subject'),
            'credit': f"{i.get('author') or 'Unknown author'}", 'source': i.get('source_url'),
            'license': i.get('license'), 'license_url': i.get('license_url'), 'hotlink': False,
            'caption': i.get('caption') or i.get('subject')}
def _rank(i):
    """Prefer Seiko's cut-out product shots, then openly licensed local photos, then dealer/press
    photos; small archived (Wayback) catalogue thumbnails come last."""
    cr, url = (i.get('credit') or '').lower(), i.get('url') or ''
    if 'web.archive.org' in url: return 3
    if url and 'seiko' in cr and 'via' not in cr and i.get('transparent', True): return 0
    if i.get('file'): return 1
    return 2
def watch_image(ref, alts=()):
    ref = (ref or '').upper()
    if not ref: return None
    keys = [ref] + [re.split(r'[\s(]', a.upper())[0] for a in alts if a]
    base = lambda r: re.sub(r'J1?$', '', r)
    hits = [i for i in images.get('images', []) if i.get('ref') and (i.get('kind') in (None, 'watches', 'official'))
            and any(base(i['ref'].upper()) == base(k) for k in keys)]
    if hits: return img_rec(sorted(hits, key=_rank)[0])
    for k in curation.get('watch_images', {}).get(ref, []):
        if k in IMG: return img_rec(IMG[k])
    return None

# ---------------------------------------------------------------- normalise models
def norm_model(m, era):
    mv, cs = m.get('movement') or {}, m.get('case') or {}
    ref = m.get('ref_primary') or m.get('id')
    t = (mv.get('type') or '').lower()
    mtype = 'quartz' if 'quartz' in t else 'automatic' if 'auto' in t else 'manual' if ('manual' in t or 'hand' in t or 'mechanical' in t) else None
    crystal = cs.get('crystal')
    ck = 'sapphire' if crystal and 'sapph' in crystal.lower() and 'sapphlex' not in crystal.lower() else 'acrylic' if crystal and 'acryl' in crystal.lower() else 'hardlex'
    dials = [d for d in (m.get('dial_colors') or []) if d]
    story = m.get('dial_story')
    if isinstance(story, str): story = {'text': story}
    lim = m.get('limited') or {}
    market = m.get('market')
    mk = (market or '').lower()
    jp_only = True if ('japan' in mk and ('only' in mk or 'domestic' in mk or 'jdm' in mk)) or mk.strip() in ('japan', 'japan (domestic)') else (False if mk and ('global' in mk or 'international' in mk or 'worldwide' in mk) else None)
    if jp_only is None and mk and ('us' in mk.split() or 'united states' in mk or 'usa' in mk): jp_only = False
    status = (m.get('status') or 'discontinued').split()[0].lower()
    if status not in ('current', 'limited', 'discontinued'): status = 'discontinued'
    if lim.get('is_limited') and status != 'current': status = 'limited' if status != 'discontinued' else 'discontinued'
    year = clean_num(m.get('year_intro'))
    msrp = m.get('msrp') or None
    msrp_label = None
    if msrp and msrp.get('amount'):
        cur = msrp.get('currency') or ''
        amt = msrp['amount']
        sym = {'USD': '$', 'JPY': '¥', 'EUR': '€', 'GBP': '£', 'AUD': 'A$'}.get(cur, cur + ' ')
        msrp_label = f"{sym}{amt:,.0f}" if isinstance(amt, (int, float)) else f"{sym}{amt}"
        if msrp.get('year'): msrp_label += f" ({msrp['year']})"
        if msrp.get('note') and 'excl' in str(msrp.get('note')).lower(): msrp_label += ' excl. tax'
    return {
        'id': re.sub(r'[^a-z0-9-]', '', (m.get('id') or ref).lower().replace(' ', '-')),
        'name': m.get('name') or ref, 'nickname': clean_nick(m.get('nickname')), 'rawSeries': m.get('series'),
        'year': year, 'period': m.get('production_period'), 'era': era,
        'refs': {'primary': ref, 'jp': m.get('ref_jp'), 'intl': m.get('ref_intl'), 'us': m.get('ref_us')},
        'mv': {'cal': mv.get('caliber'), 'type': mtype, 'typeLabel': {'quartz': 'Quartz', 'automatic': 'Automatic', 'manual': 'Manual-wind'}.get(mtype, mv.get('type')),
               'jewels': clean_num(mv.get('jewels')), 'bph': clean_num(mv.get('bph')), 'pr': clean_num(mv.get('power_reserve_h')),
               'hack': mv.get('hacking'), 'wind': mv.get('hand_winding'), 'acc': mv.get('accuracy'), 'gmt': mv.get('gmt'), 'notes': mv.get('notes')},
        'cs': {'dia': clean_num(cs.get('diameter_mm')), 'thick': clean_num(cs.get('thickness_mm')), 'l2l': clean_num(cs.get('lug_to_lug_mm')),
               'lug': clean_num(cs.get('lug_width_mm')), 'len': clean_num(cs.get('length_mm')), 'mat': cs.get('material'), 'crystal': crystal, 'crystalKind': ck,
               'wr': cs.get('water_resistance'), 'back': cs.get('caseback'), 'crown': cs.get('crown')},
        'dials': dials, 'story': story, 'compass': m.get('compass') or {'has': False, 'type': None}, 'gmt': bool(m.get('gmt')),
        'strap': m.get('strap_bracelet'), 'market': market, 'jpOnly': jp_only,
        'msrp': msrp, 'msrpLabel': msrp_label, 'status': status,
        'limited': {'is': bool(lim.get('is_limited')), 'qty': clean_num(lim.get('quantity'))},
        'url': m.get('official_url'), 'design': m.get('design_notes') or [], 'notes': m.get('notes'),
        'sources': m.get('sources') or [], 'unc': m.get('uncertain_fields') or [],
    }

def clean_nick(n):
    if not n: return None
    n = re.sub(r'\s*\(.*?\)', '', str(n)).strip().strip("'\"‘’“”")
    return n if n and n[0].isupper() and len(n) < 32 else None

models = []
for era, src in (('vintage', vintage), ('sarb', sarb), ('prospex', prospex), ('prospex', regional), ('digital', digital)):
    for m in src.get('models', []):
        models.append(norm_model(m, era))
seen = {}
for m in models:                      # de-duplicate by primary reference (later research wins)
    seen[m['refs']['primary'].upper()] = m
models = list(seen.values())
for k, ov in curation.get('model_overrides', {}).items():
    for m in models:
        if m['id'] == k or m['refs']['primary'].upper() == k.upper():
            for f, val in ov.items():
                if isinstance(val, dict) and isinstance(m.get(f), dict): m[f].update(val)
                else: m[f] = val

# ---------------------------------------------------------------- series
SERIES_RULES = curation.get('series', [])
def assign_series(m):
    ref = m['refs']['primary'].upper()
    for s in SERIES_RULES:
        if ref in [r.upper() for r in s.get('refs', [])]: return s['id']
        if s.get('match') and re.search(s['match'], ' '.join(str(x) for x in (ref, m['name'], m['rawSeries'] or '')), re.I): return s['id']
    return 'other'
series = {s['id']: dict(s, members=[]) for s in SERIES_RULES}
series.setdefault('other', {'id': 'other', 'name': 'Other Alpinist references', 'members': [], 'year': None})
for m in models:
    sid = assign_series(m)
    m['seriesId'] = sid
    m['seriesName'] = series[sid]['name']
    series[sid]['members'].append(m['id'])
for s in series.values():
    s['members'].sort(key=lambda i: next((m['year'] or 9999, m['refs']['primary']) for m in models if m['id'] == i))
    if s.get('year') is None and s['members']:
        s['year'] = min((m['year'] for m in models if m['id'] in s['members'] and m['year']), default=None)
series_list = sorted([s for s in series.values() if s['members']], key=lambda s: (s.get('year') or 9999, s.get('order', 0)))

# ---------------------------------------------------------------- colour themes & derived fields
PALETTES = curation.get('palettes', {})
def color_key(m):
    if m.get('colorKey'): return m['colorKey']
    d = ' '.join(m['dials']).lower()
    for k in ['purple', 'teal', 'green', 'blue', 'brown', 'black', 'cream', 'white', 'grey', 'gray', 'silver', 'red', 'beige', 'ivory']:
        if k in d: return {'gray': 'grey', 'ivory': 'cream', 'beige': 'cream', 'white': 'cream'}.get(k, k)
    return 'unknown'
for m in models:
    m['colorKey'] = color_key(m)
    m['decade'] = f"{(m['year'] // 10) * 10}s" if m['year'] else 'Unknown'
    d = m['cs']['dia']
    m['sizeBand'] = 'Unknown' if not d else ('< 38 mm' if d < 38 else '38–39 mm' if d < 39.5 else '39.5–40 mm' if d <= 40 else '> 40 mm')
    m['prospex'] = bool(re.search('prospex', ' '.join([m['name'], m['rawSeries'] or '', m['seriesName']]), re.I)) and m['era'] == 'prospex'
    m['historical'] = m['era'] == 'vintage'
    m['statusLabel'] = {'current': 'Current production', 'limited': 'Limited edition', 'discontinued': 'Discontinued'}[m['status']]
    m['img'] = m.get('img') or watch_image(m['refs']['primary'], [m['refs'].get('jp'), m['refs'].get('intl'), m['refs'].get('us')])
    m['theme'] = PALETTES.get(m['colorKey'], PALETTES.get('green', {}))

# ---------------------------------------------------------------- landscapes
def landscape_for(m):
    over = curation.get('landscape_by_ref', {}).get(m['refs']['primary'].upper())
    if over: return over
    story = m.get('story') or {}
    kind = (story.get('landscape_kind') or '').lower()
    for k, v in curation.get('landscape_by_kind', {}).items():
        if k in kind: return dict(v, stated=True)
    v = curation.get('landscape_by_color', {}).get(m['colorKey']) or curation.get('landscape_default')
    return dict(v, stated=False) if v else None

# ---------------------------------------------------------------- mountains
mountains = []
for mt in context.get('mountains', []):
    key = curation.get('mountain_images', {}).get(mt['name_en'])
    mountains.append({
        'name': mt['name_en'], 'short': curation.get('mountain_short', {}).get(mt['name_en'], mt['name_en'].replace('Mount ', 'Mt ')),
        'jp': mt.get('name_jp'), 'romaji': mt.get('romaji'), 'elev': clean_num(mt.get('elevation_m')),
        'lat': mt['lat'], 'lon': mt['lon'], 'pref': mt.get('prefecture'), 'range': mt.get('range'),
        'labelDx': curation.get('mountain_labels', {}).get(mt['name_en'], [8, 3])[0], 'labelDy': curation.get('mountain_labels', {}).get(mt['name_en'], [8, 3])[1],
        'facts': [{'text': f['text'], 'src': f.get('source'), 'seiko': f.get('category') == 'seiko-documented'} for f in mt.get('facts', []) if f.get('verified', True)],
        'img': (lambda r: r and {'src': r['thumb'], 'alt': r['alt'], 'credit': r['credit'], 'license': r['license'], 'source': r['source']})(img_rec(IMG.get(key))) if key else None,
    })

# ---------------------------------------------------------------- movements (chain)
mv_chain = curation.get('movement_chain', [])
mv_index = {}
for src in (vintage, sarb, prospex):
    for c in src.get('movements', []):
        mv_index[str(c.get('caliber'))] = c
for c in mv_chain:
    c['cc'] = cc_url(c['key'])
    r = mv_index.get(c['key'], {})
    c.setdefault('type', r.get('type'))
    for a, b in (('jewels', 'jewels'), ('bph', 'bph'), ('pr', 'power_reserve_h'), ('hack', 'hacking'), ('wind', 'hand_winding'), ('acc', 'accuracy')):
        if c.get(a) is None: c[a] = r.get(b)
    if not c.get('src'):
        s = r.get('sources') or []
        c['src'] = (s[0] if isinstance(s[0], str) else s[0].get('url')) if s else r.get('source')
    if c.get('img') in IMG:
        ir = img_rec(IMG[c['img']]); c['img'] = {'src': ir['src'], 'alt': ir['alt'], 'credit': ir['credit']}
    else: c.pop('img', None)

# ---------------------------------------------------------------- archive
archive = []
for a in curation.get('archive', []):
    i = IMG.get(a['img'])
    if not i: continue
    r = img_rec(i)
    archive.append({'title': a['title'], 'kind': a['kind'], 'date': a.get('date'), 'src': r['src'], 'alt': r['alt'], 'caption': a.get('caption') or r['caption'],
                    'credit': r['credit'], 'source': r['source'], 'license': r['license'], 'hotlink': r['hotlink']})

# ---------------------------------------------------------------- tree
tree = curation.get('tree', {'nodes': [], 'edges': [], 'eras': [], 'cols': 1, 'rows': 1})
for n in tree['nodes']:
    if n.get('series') and n['series'] in series and series[n['series']]['members']:
        n['href'] = f"#tl-{n['series']}"
    n.setdefault('href', '#timeline')
