#!/usr/bin/env python3
"""Builds the site.   python3 tools/build.py

research/*.json -> data.py (normalise) -> content.py (display copy) -> index.html, models.html, archive.html, watches/*.html
"""
import json, math, re, sys, time
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
import content as C
import data as D

ROOT, E, IMG = D.ROOT, D.E, D.IMG
V = str(int(time.time()))
SITE = 'https://retrocherry.github.io/seiko-alpinist-archive/'
PHOTO = json.loads((ROOT / 'data/photos.json').read_text())
TERRAIN = json.loads((ROOT / 'data/terrain.json').read_text())
brand = lambda n: re.sub(r'<svg[^>]*?viewBox="([^"]+)"[^>]*>', r'<svg viewBox="\1" fill="currentColor" aria-hidden="true">', re.sub(r'<\?xml.*?\?>|<!--.*?-->', '', (ROOT / f'assets/img/brand/{n}.svg').read_text(), flags=re.S), count=1).strip()
ALP, SEIKO, PROSPEX = brand('alpinist-logo'), brand('seiko-logo'), brand('prospex-logo')

# ------------------------------------------------------------------ models
models = D.models
for m in models:
    i = m['id']
    dial, color, tint, land, lead = C.W[i]
    ref = re.sub(r'(?<=\d)J1$', '', m['refs']['primary'])
    m.update(ref=ref, dial=dial, color=color, tint=tint, land=land, lead=lead,
             nick=None if i in C.NICK_DROP else m['nickname'],
             yearLabel=C.YEAR.get(i) or str(m['year']), sort=C.SORT_YEAR.get(i) or m['year'],
             cut=bool(m['img'].get('hotlink') and m['img'].get('transparent', True)),
             japan=i in C.JAPAN or m['era'] in ('vintage', 'digital') or m['refs']['primary'].startswith('SARB'))
    m['marketLabel'] = C.MARKET.get(i) or ('Japan' if m['japan'] else 'Worldwide')
    m['statusText'] = 'Limited edition' if m['limited']['is'] else {'current': 'Current', 'discontinued': 'Discontinued', 'limited': 'Limited edition'}[m['status']]
    m['qty'] = f"{m['limited']['qty']:,} pieces" if m['limited']['qty'] else None
    p = m['msrpLabel']
    if p and m['era'] == 'digital': p = p.replace(' excl. tax', ', excluding tax')
    elif p and p.startswith(('¥5', '¥6')): p += ', excluding tax'
    if i == 'laurel-alpinist-14041': m['mv']['cal'] = '11 Laurel 55'; m['sources'] = [C.BOOK_SRC] + m['sources']
    m['price'] = p
    if i in C.RYUGO: m['sources'] = m['sources'] + [{'title': 'Sadao Ryugo, The History of the Seiko Alpinist + 5 Sports Speed-Timer (2022), as reviewed by Fratello', 'url': C.RYUGO_SRC, 'tier': 'press'}]
by_id = {m['id']: m for m in models}
SER = [dict(id=a, name=b, year=y, m=sorted([m for m in models if m['seriesId'] == a], key=lambda m: (m['sort'], m['ref']))) for a, b, y in C.SERIES]
ser_by = {s['id']: s for s in SER}
assert sum(len(s['m']) for s in SER) == len(models), 'a model has no series'

# ------------------------------------------------------------------ images
def sized(u, w):
    if 'Product--Image' in u: return f'{u.split("?")[0]}?mh={w}&mw={w}'
    if 'cdn.shopify.com' in u or '/cdn/shop/' in u: return f'{u}&width={w}'
    return u
def watch_img(m, sizes, base='', cls='', eager=False, name=False):
    im = m['img']; alt = f"Seiko {m['ref']}{' ' + m['nick'] if m['nick'] else ''}, {m['dial'].lower()}{' digital watch' if m['era'] == 'digital' else ' dial'}"
    u = im['src'] if im.get('hotlink') else base + im['src']
    ss = '' if sized(u, 1) == u else ' srcset="' + ', '.join(f'{E(sized(u, w))} {w}w' for w in ((420, 760, 1102) if 'Product--Image' in u else (480, 960, 1600))) + f'" sizes="{sizes}"'
    return (f'<img class="{cls}" src="{E(sized(u, 760))}"{ss} alt="{E(alt)}" width="{1102 if m["cut"] else 1200}" height="{1102 if m["cut"] else 1200}" '
            f'{"fetchpriority=high" if eager else "loading=lazy decoding=async"} referrerpolicy="no-referrer" onerror="this.closest(\'[data-ph]\')?.classList.add(\'noph\')"{" style=view-transition-name:watch" if name else ""}>')
def photo(i, sizes='100vw', base='', cls='', eager=False, alt='', pos=None):
    p = PHOTO[i]; ws = [min(w, p['w']) for w in (640, 1280, 1920)][:p['n']]
    ss = ', '.join(f'{base}assets/photo/{i}-{n}.avif {w}w' for n, w in zip((640, 1280, 1920), ws))
    pos = pos or C.POS.get(i)
    return (f'<picture><source type="image/avif" srcset="{ss}" sizes="{sizes}"><img class="{cls}" src="{base}assets/photo/{i}-1280.jpg" alt="{E(alt)}" width="{p["w"]}" height="{p["h"]}" '
            f'{"fetchpriority=high" if eager else "loading=lazy decoding=async"}{f" style=object-position:{pos.replace(chr(32), chr(95))}" if False else (f" style={chr(34)}object-position:{pos}{chr(34)}" if pos else "")}></picture>')
AUTHOR = {'ginza-wako-clock': 'Supanut Arunoprayote', 'weston-playground-1': 'from Walter Weston’s book', 'arashiyama-bamboo-cc0': 'Erol Ahmed', 'kintaro-hattori': 'unknown, 1916', 'milkyway-chogatake': 'Daisuke Tashiro', 'milkyway-tsubakuro': 'Daisuke Tashiro'}
def credit(i, place=True, note=''):
    r = IMG[i]; a = AUTHOR.get(i) or re.sub(r'\s*\(photographer\).*| from [A-Z].*|\s*\(http.*', '', r.get('author') or 'Unknown'); lic = r.get('license') or ''
    lic = 'public domain' if 'public domain' in lic.lower() else lic
    crop = ', cropped' if i == 'tsurugi-glacier' else ''
    return f'{E(C.PLACE[i]) + ". " if place else ""}{note}Photograph: <a href="{E(r["source_url"])}">{E(a)}</a>, {E(lic)}{crop}'
def img_credit(m):
    c = m['img']['credit'].replace('Photo: ', '').replace('Seiko catalogue image via TheSeikoGuy', 'Seiko catalogue, via TheSeikoGuy')
    return f'Watch: <a href="{E(m["img"].get("source"))}">{E(c)}</a>' + (f', {E(m["img"]["license"])}' if not m['img'].get('hotlink') else '')

# ------------------------------------------------------------------ shell
def head(title, desc, base='', path='', extra=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta name="theme-color" content="#000000">
<link rel="canonical" href="{SITE}{path}"><meta property="og:type" content="website"><meta property="og:site_name" content="Seiko Alpinist Archive">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}assets/img/brand/og-card.jpg?v=2"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Built for the Mountains. Seiko Alpinist Archive.">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{base}favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="{base}assets/img/brand/favicon-32.png"><link rel="apple-touch-icon" href="{base}assets/img/brand/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preconnect" href="https://www.seikowatches.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500&family=Noto+Sans+JP:wght@400;500;700&display=swap">
<link rel="stylesheet" href="{base}assets/css/site.css?v={V}">{extra}
</head>'''
NAV = [('index.html#history', 'History'), ('models.html', 'Models'), ('index.html#movement', 'Movement'), ('index.html#compass', 'Compass'), ('index.html#mountains', 'Mountains'), ('archive.html', 'Archive')]
SEARCH_I = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg>'
def header(base='', here='', clear=False):
    lk = ''.join(f'<li><a href="{base}{h}"{" aria-current=page" if h == here else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hd{' clear' if clear else ''}"><a class="hd-logo" href="{base}index.html" aria-label="Alpinist, home">{ALP}</a><span class="hd-ind">Independent archive</span>
<nav class="hd-nav" aria-label="Main"><ul>{lk}</ul></nav>
<button class="hd-btn" type="button" data-search>{SEARCH_I}<span>Search</span></button>
<button class="hd-btn hd-menu" type="button" popovertarget="menu" aria-label="Menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8h18"/><path d="M3 16h18"/></svg></button></header>
<nav id="menu" popover aria-label="Menu"><ul>{lk}</ul></nav>'''
def footer(base=''):
    return f'''<footer class="ft"><div class="w">
<div class="ft-logos"><span style="width:120px">{SEIKO}</span><span style="width:134px">{PROSPEX}</span><span style="width:180px">{ALP}</span></div>
<p class="ft-dis"><strong>An independent fan archive. Not affiliated with, endorsed by or connected to Seiko.</strong> SEIKO, PROSPEX and ALPINIST are trademarks of Seiko Group Corporation and are used here to identify its watches. Official photographs are © Seiko Watch Corporation and load from Seiko’s own website. Other photographs belong to the people and publications credited beside them. Nothing here is for sale.</p>
<div class="ft-end"><p>Website by <a href="https://gabesilverstein.com">Gabe Silverstein</a></p><a class="btn inv" href="https://ko-fi.com/gabesilverstein">Support on Ko-fi</a></div>
</div></footer>
<script src="{base}assets/js/search-index.js?v={V}" defer></script><script src="{base}assets/js/site.js?v={V}" defer></script>
</body></html>'''

def tile_cls(m): return '' if m['cut'] else ' wt' if m['img'].get('white') else ' ph'
def card(m, base='', compare=False):
    cmp_ = f'<label class="cmp"><input type="checkbox" value="{m["id"]}"><span>Compare</span></label>' if compare else ''
    d = f' data-dec="{m["sort"] // 10 * 10}s" data-col="{E(m["color"])}" data-cal="{E(cal(m))}" data-size="{size_band(m)}" data-mkt="{"Japan only" if m["japan"] else "Regional" if m["id"] in C.MARKET and not m["marketLabel"].startswith("Worldwide") else "Worldwide"}" data-st="{m["statusText"]}" data-gmt="{int(m["gmt"])}" data-cmp="{int(bool(m["compass"].get("has")))}" data-ser="{m["seriesId"]}"' if compare else ''
    return f'''<li class="card" data-id="{m['id']}"{d}>{cmp_}<a href="{base}watches/{m['id']}.html"><span class="tile{tile_cls(m)}" data-ph>{watch_img(m, '(max-width:700px) 46vw, 300px', base)}</span>
<span class="c-ref">{E(m['ref'])}</span>{f'<span class="c-nick">{E(m["nick"])}</span>' if m['nick'] else ''}<span class="c-line">{E(m['dial'])}</span><span class="c-line">{E(cal(m, True))}, {E(m['yearLabel'])}</span>{f'<span class="c-line">{m["statusText"]}{", " + m["qty"] if m["qty"] else ""}</span>' if m['statusText'] != 'Discontinued' else ''}</a></li>'''
def cal(m, long=False):
    c = m['mv']['cal']
    c = re.sub(r'\s*\(.*', '', c) if c else None
    if long: return f'Calibre {c}' if c else ('Hand-wound' if m['era'] == 'vintage' else 'Movement unconfirmed')
    return c or 'Unnumbered'
def size_band(m):
    d = m['cs']['dia']
    return 'Not documented' if not d else 'Under 38 mm' if d < 38 else '38 mm' if d < 39 else '39.5 mm' if d < 41 else 'Over 44 mm'

# ------------------------------------------------------------------ watch pages
def rows(pairs): return ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in pairs if b)
def book_sec(i):
    if i != 'laurel-alpinist-14041': return ''
    return '<section class="sec gr"><div class="w two"><h2>From the book</h2><div><ul class="ctx wide">' + ''.join(f'<li><b>{a}</b><p>{E(t)} <span class="src">{"Page" if p.isdigit() else "Pages"} {p}</span></p></li>' for a, t, p in C.LAUREL_BOOK) + f'</ul><p class="src">Paraphrased from Sadao Ryugo, <a href="{C.BOOK["url"]}">The History of the Seiko Alpinist</a>, 2024. The <a href="../archive.html#export">export relatives</a> are in the Archive.</p></div></div></section>'
def watch_page(m, prev, nxt):
    i, mv, cs = m['id'], m['mv'], m['cs']; b = '../'; ser = ser_by[m['seriesId']]
    mm = lambda v: f'{v:g} mm' if v else None
    yn = lambda v: 'Yes' if v else 'No' if v is False else None
    s_by = 'seiko' if i in C.STATED['seiko'] else 'press' if i in C.STATED['press'] else None
    story_src = (m.get('story') or {}).get('source_url') or (m.get('story') or {}).get('url')
    attrib = ''
    if s_by == 'seiko' and i != 'laurel-alpinist-14041': attrib = f'<p class="src">As described by {f"<a href={chr(34)}{E(story_src)}{chr(34)}>Seiko</a>" if story_src else "Seiko"}.</p>'
    if s_by == 'press': attrib = f'<p class="src">As described by {f"<a href={chr(34)}{E(story_src)}{chr(34)}>the press and retailers</a>" if story_src else "the press"}, not by Seiko.</p>'
    note = '' if i in C.NAMED_PLACE else ('A scene chosen to match. ' if s_by and i != 'laurel-alpinist-14041' else 'Scene chosen for this page. ')
    r = m['refs']; alt = [(k, r[x]) for k, x in (('Japan', 'jp'),) if r.get(x) and r[x].upper() != r['primary'].upper()]
    alt = [(k, re.sub(r'\s*\(.*', '', v)) for k, v in alt]
    title = m['nick'] or m['ref']
    sub = [f'<span class="ref">{E(m["ref"])}</span>'] if m['nick'] else []
    ttl = f'''<div class="wh-t"><h1{'' if m['nick'] else ' class="ref"'}>{E(title)}</h1>
{''.join(sub)}<p><a href="../models.html#s-{ser['id']}">{E(ser['name'])}</a>, {E(m['yearLabel'])}</p>
<p>{m['statusText'] if not m['limited']['is'] else 'Limited edition' + (', 1 of ' + f"{m['limited']['qty']:,}" if m['limited']['qty'] else '')}</p></div>'''
    cred = f'<p class="wh-c">{credit(m["land"], note=note)}. {img_credit(m)}.</p>'
    land = photo(m['land'], base=b, eager=True, alt=C.PLACE[m['land']]) if m['cut'] else photo(m['land'], '(max-width:900px) 100vw, 50vw', b, alt=C.PLACE[m['land']]).replace('loading=lazy decoding=async', '')
    if m['cut']:
        hero = f'<section class="wh cut" style="--t:{m["tint"]}"><div class="wh-bg">{land}</div><div class="wh-w" data-ph>{watch_img(m, "(max-width:900px) 90vw, 700px", b, eager=True, name=True)}</div>{ttl}{cred}</section>'
        dial = f'<section class="dial" style="--t:{m["tint"]}"><div class="dial-t"><h2>Dial</h2><p class="lead">{E(m["lead"])}</p>{attrib}</div><div class="dial-w" aria-hidden="true">{re.sub(r"alt=.*?(?= width)", "alt=" + chr(34) * 2, watch_img(m, "1102px", b))}</div></section>'
    else:
        hero = f'<section class="wh split{" white" if m["img"].get("white") else ""}" style="--t:{m["tint"]}"><div class="wh-w" data-ph>{watch_img(m, "(max-width:900px) 100vw, 50vw", b, eager=True, name=True)}</div><div class="wh-bg">{land}{ttl}{cred}</div></section>'
        dial = f'<section class="say" style="--t:{m["tint"]}"><p class="lead">{E(m["lead"])}</p>{attrib}</section>'
    cc = next((x[8] for x in C.MOVEMENTS if x[0] == (cal(m))), C.CC + 'list-of-seiko-watch-movements')
    move = [('Calibre', f'<a href="{cc}">{E(cal(m))}</a>' if mv['cal'] else None), ('Type', 'Quartz, perpetual calendar' if mv['cal'] == '8F56' else ('Hand-wound or automatic (disputed)' if i == 'champion-850-alpinist-j13079' else 'Solar digital' if m['era'] == 'digital' else mv['typeLabel'])), ('Precision', C.accuracy(m)),
            ('Power reserve', f"{mv['pr']} hours" if mv['pr'] else C.SOLAR.get(mv['cal'])), ('Beat', f"{mv['bph']:,} per hour" if mv['bph'] else None), ('Jewels', mv['jewels']),
            ('Functions', C.functions(m) if m['era'] == 'digital' else ', '.join(x for x, t in (('stop seconds', mv['hack']), ('hand winding', mv['wind'] and mv['type'] == 'automatic'), ('second time zone', m['gmt'])) if t).capitalize() or None)]
    size = '<br>'.join(f'{k}: {v}' for k, v in (('Length', mm(cs['len'])), ('Width' if cs['len'] else 'Diameter', mm(cs['dia'])), ('Thickness', mm(cs['thick'])), ('Lug to lug', mm(cs['l2l'])), ('Lug width', mm(cs['lug']))) if v)
    case = [('Colour' if m['era'] == 'digital' else 'Dial', E(m['dial'])), ('Material', C.material(m)), ('Size', size), ('Crystal', C.crystal(m)), ('Water resistance', C.water(m)), ('Caseback', C.back(m)), ('Crown', C.crown(m)), ('Compass', C.compass(m)), ('Band', C.STRAP.get(i))]
    ed = [('Reference', E(r['primary']))] + [(f'{k} reference', E(v)) for k, v in alt] + [('Released', E(C.PERIOD.get(i) or m['yearLabel'])), ('Market', E(m['marketLabel'])), ('Launch price', E(m['price']) if m['price'] else None), ('Quantity', m['qty'])]
    miss = [n for n, v in (('movement', mv['cal'] or m['era'] == 'vintage'), ('case size', size), ('crystal', C.crystal(m)), ('water resistance', C.water(m)), ('band', C.STRAP.get(i)), ('launch price', m['price'])) if not v]
    openq = (C.OPEN.get(i, '') + (' ' if i in C.OPEN and miss else '') + (f"Not documented: {', '.join(miss)}." if miss else '')).strip()
    buy = f'<a class="btn" href="{E(m["url"])}">View on Seiko</a>' if m['status'] == 'current' and m.get('url') and 'web.archive' not in m['url'] or i == 'hbc006' else ''
    if buy: buy = buy.replace('None', '')
    sib = [x for x in ser['m'] if x is not m]
    srcs = ''.join(f'<li><a href="{E(x["url"])}">{E(re.sub(r"^https?://(www.)?", "", x["title"]) if x.get("title") else x["url"])}</a></li>' for x in m['sources'] if isinstance(x, dict) and x.get('url'))
    desc = f"{m['ref']}{' ' + m['nick'] if m['nick'] else ''}, {m['yearLabel']}. {m['lead']}"
    page = head(f"{m['ref']}{' ' + m['nick'] if m['nick'] else ''} | Seiko Alpinist Archive", desc, b, f'watches/{i}.html')
    page += f'''<body data-base="../">{header(b, clear=True)}<main id="main">
{hero}
{dial}
<section class="spec"><div class="w"><h2>Specifications</h2><div class="spec-g"><div>{f'<h3>Movement</h3><dl>{rows(move)}</dl>' if mv['cal'] or mv['typeLabel'] else ''}<h3>Edition</h3><dl>{rows(ed)}</dl></div><div><h3>Case and band</h3><dl>{rows(case)}</dl></div></div>
{f'<p class="open"><strong>Unconfirmed.</strong> {E(openq)}</p>' if openq else ''}{f'<p class="spec-b">{buy}</p>' if buy else ''}
<details class="srcs"><summary>Sources</summary><ul>{srcs}</ul></details></div></section>
{book_sec(i)}{f'<section class="sec"><div class="w"><h2>{E(ser["name"])}</h2><ul class="grid">{"".join(card(x, b) for x in sib)}</ul></div></section>' if sib else ''}
<nav class="pn" aria-label="More watches"><a href="{prev['id']}.html"><span>Previous</span><b class="ref">{E(prev['ref'])}</b></a><a href="../models.html">All models</a><a href="{nxt['id']}.html"><span>Next</span><b class="ref">{E(nxt['ref'])}</b></a></nav>
</main>{footer(b)}'''
    (ROOT / 'watches' / f'{i}.html').write_text(page)
chron = sorted(models, key=lambda m: (m['sort'], [s['id'] for s in SER].index(m['seriesId']), m['ref']))
(ROOT / 'watches').mkdir(exist_ok=True)
for k, m in enumerate(chron): watch_page(m, chron[k - 1], chron[(k + 1) % len(chron)])

# ------------------------------------------------------------------ home
def hist_panel(k, h):
    kind, src, x = (*h['img'], '')[:3]
    if kind == 'cut':
        im = watch_img(by_id[src], '(max-width:900px) 90vw, 60vw', cls='p-cut') if src in by_id else f'<img class="p-cut {x}" src="{src}" alt="Seiko {h["title"]}" loading="lazy" decoding="async" referrerpolicy="no-referrer">'
        cr = '© <a href="' + C.A.replace('asset/img/', '') + '">Seiko Watch Corporation</a>'
    elif kind == 'white': im = watch_img(by_id[src], '60vw', cls='p-wt'); cr = f'Shown: {by_id[src]["ref"]}, {by_id[src]["yearLabel"]}. ' + img_credit(by_id[src])
    else:
        im = watch_img(by_id[src], '(max-width:900px) 100vw, 60vw', cls='p-ph').replace('class="p-ph"', f'class="p-ph" style="object-position:{x}"'); cr = img_credit(by_id[src])
    n = len(h['refs']); one = by_id[h['refs'][0]]
    go = f'<a class="btn inv" href="watches/{one["id"]}.html">{E(one["ref"])}</a>' if n == 1 else f'<a class="btn inv" href="models.html#s-{one["seriesId"]}">See the models</a>'
    return f'''<i class="anc" id="{h['id']}"></i><article class="panel {kind}" style="--t:{h['tint']}"><div class="p-w" data-ph>{im}</div><div class="p-t"><h3><span class="ref">{h['year']}</span>{E(h['title'])}</h3><p>{E(h['text'])}</p><dl>{rows([(a, E(b)) for a, b in h['facts']])}</dl>{go}</div><p class="p-c">{cr}</p></article>'''
ticks = ''.join(f'<a href="#{h["id"]}">{h["year"]}</a>' for h in C.HISTORY)
history = f'<section class="hist" id="history" aria-label="History"><h2 class="vh">History</h2><div class="rail"><div class="scrub"><input type="range" min="0" max="{len(C.HISTORY) - 1}" value="0" step="1" aria-label="Year" aria-valuetext="1959"><div class="ticks">{ticks}</div></div></div>{"".join(hist_panel(k, h) for k, h in enumerate(C.HISTORY))}</section>'

ev = C.EVOLUTION
evo = '<div class="scr" tabindex="0" role="region" aria-label="Evolution table, scrollable"><table class="evo"><thead><tr><th scope="col"><span class="vh">Feature</span></th>' + ''.join(f'<th scope="col"><a href="watches/{i}.html"><span class="tile{tile_cls(by_id[i])}" data-ph>{watch_img(by_id[i], "150px")}</span><b class="ref">{y}</b>{E(n)}</a></th>' for i, y, n in ev['cols']) + '</tr></thead><tbody>' + ''.join(
    f'<tr><th scope="row">{E(n)}</th>' + ''.join(f'<td{"" if k == 0 or v != vals[k - 1] else " class=same"}>{E(v)}</td>' for k, v in enumerate(vals)) + '</tr>' for n, vals in ev['rows']) + '</tbody></table></div>'

# lineage: 11 columns, 4 lanes
LN = [('laurel', 1, 2, 'laurel-alpinist-14041', '1959', 'Laurel'), ('champion', 2, 2, 'champion-alpinist-j13033', '1961', 'Champion'), ('champion850', 3, 2, 'champion-850-alpinist-j13079', '1963', 'Champion 850'), ('revival95', 4, 2, 'alpinist-scvf009', '1995', 'Revival'),
      ('gmt8f56', 5, 1, 'alpinist-8f56-sbcj019', '2003', 'GMT Perpetual'), ('sarb', 6, 2, 'sarb017', '2006', 'SARB'), ('sarbtrek', 7, 3, 'sarb059', '2009', 'Trekking'), ('solar14', 7, 1, 'sbeb001', '2014', 'Digital'), ('prospex39', 8, 2, 'spb121', '2020', 'Prospex'), ('alp38', 9, 3, 'spb155', '2020', '38 mm'),
      ('reinterp', 9, 4, 'spb249', '2021', 'Modern 1959'), ('recreation', 8, 4, 'sje085', '2021', 'Re-creation'), ('gmt', 10, 1, 'spb377', '2023', 'Mechanical GMT'), ('mech6r55', 11, 2, 'spb507', '2025', 'Mechanical')]
LX = {a: ((c - .5) * 100, (r - .5) * 100) for a, c, r, *_ in LN}
def edge(a, b, dash=False):
    (x1, y1), (x2, y2) = LX[a], LX[b]
    d = f'M{x1} {y1}' + (f'H{x2}' if y1 == y2 else (f'V{y2}H{x2}' if a == 'laurel' else f'H{x2 - 50 if x2 - x1 > 100 else (x1 + x2) / 2}V{y2}H{x2}'))
    return f'<path d="{d}"{" stroke-dasharray=" + chr(34) + "4 5" + chr(34) if dash else ""}/>'
lin = '<div class="scr" tabindex="0" role="region" aria-label="Lineage diagram, scrollable"><div class="lin"><svg viewBox="0 0 1100 400" preserveAspectRatio="none" aria-hidden="true">' + ''.join([edge('laurel', 'champion'), edge('champion', 'champion850'), edge('champion850', 'revival95', True), edge('revival95', 'gmt8f56'), edge('revival95', 'sarb'), edge('sarb', 'sarbtrek'), edge('sarb', 'prospex39'), edge('prospex39', 'alp38'), edge('prospex39', 'mech6r55'), edge('prospex39', 'gmt'), edge('laurel', 'recreation', True), edge('recreation', 'reinterp')]) + '</svg>' + ''.join(
    f'<a href="models.html#s-{a}" style="grid-area:{r}/{c}"><span class="tile{tile_cls(by_id[i])}" data-ph>{watch_img(by_id[i], "80px")}</span><b class="ref">{y}</b><span class="ln">{E(n)}</span></a>' for a, c, r, i, y, n in LN) + '</div></div>'

mvt = ''.join(f'<tr><th scope="row"><a class="ref" href="{l}">{c}</a></th><td>{y}</td><td>{t}</td><td class="res">{f"<i style={chr(34)}--h:{r}{chr(34)}></i>{r} hours" if isinstance(r, int) else f"<span>{r}</span>" if r else "<span>Not stated</span>" if t != "Quartz" else "<span>Battery, about 10 years</span>"}</td><td>{b + " per hour" if b else ""}</td><td>{j or ""}</td><td>{a or ""}</td><td>{E(n)}</td></tr>' for c, y, t, j, b, r, a, n, l in C.MOVEMENTS)
cal_img = IMG['official-cal-6r35']['url']
HOT = [(50, 78, 'Rotor', 'A weight that swings with your wrist and winds the mainspring.'), (18, 47, 'Balance', 'Beats 21,600 times an hour. Its regularity sets the accuracy.'), (37, 26, 'Gear train', 'Carries power from the mainspring to the hands.'), (88, 47, 'Crown', 'Pull it out and the seconds hand stops, so the time can be set to the second.')]
mvh = ''.join(f'<button type="button" style="left:{x}%;top:{y}%" aria-describedby="mv{k}">{k + 1}</button>' for k, (x, y, *_r) in enumerate(HOT))
mvl = ''.join(f'<li id="mv{k}"><b>{t}</b>{d}</li>' for k, (_x, _y, t, d) in enumerate(HOT))

def tile_xy(lon, lat, t):
    n = 2 ** t['z']; x = ((lon + 180) / 360 * n - t['x0']) * 256; y = ((1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n - t['y0']) * 256
    s = t['w'] / ({7: 1792, 10: 2048}[t['z']]); return x * s / t['w'] * 100, y * s / t['h'] * 100
MT = {x['name_en']: x for x in D.context['mountains']}
pins = {'alps': '', 'japan': ''}; mtl = mtp = ''
for k, (n, short, ph, line, left) in enumerate(C.MOUNTAINS):
    x = MT[n]
    for t in pins:
        px, py = tile_xy(x['lon'], x['lat'], TERRAIN[t])
        if 0 < px < 100 and 0 < py < 100 and (t == 'alps' or short in ('Fuji', 'Asahi')): pins[t] += f'<button type="button" data-mt="{k}" class="{"l" if left and t == "alps" else ""}" style="left:{px:.2f}%;top:{py:.2f}%"><span>{short}</span></button>'
    mtp += f'<figure data-mp="{k}"{"" if k == 0 else " hidden"}>{photo(ph, "(max-width:900px) 100vw, 50vw", alt=C.PLACE.get(ph, short))}<figcaption><h3>Mount {short}<span lang="ja">{E(x["name_jp"].split(" / ")[-1])}</span></h3><p class="ref el">{x["elevation_m"]:,} m</p><p>{E(line)}</p><p class="src">{E(x["prefecture"].replace(" / ", " and "))}. <a href="{E(x["facts"][0]["source"])}">Source</a>. {credit(ph, place=False)}.</p></figcaption></figure>'
bx = [tile_xy(137.0, 37.1, TERRAIN['japan']), tile_xy(139.3, 35.1, TERRAIN['japan'])]
pins['japan'] += f'<i class="box" style="left:{bx[0][0]:.2f}%;top:{bx[0][1]:.2f}%;width:{bx[1][0] - bx[0][0]:.2f}%;height:{bx[1][1] - bx[0][1]:.2f}%"></i>'
C.PLACE.setdefault('tanigawa-panorama', 'Mount Tanigawa')

home = head('Seiko Alpinist Archive: Built for the Mountains', f'Every Seiko Alpinist since 1959. An independent archive of {len(models)} references, their history, movements and mountains.', extra=f'<link rel="preload" as="image" type="image/avif" imagesrcset="assets/photo/mikurigaike-tate-640.avif 640w, assets/photo/mikurigaike-tate-1280.avif 1280w, assets/photo/mikurigaike-tate-1920.avif 1920w" imagesizes="100vw">')
home += f'''<body data-base="">{header(clear=True)}<main id="main">
<section class="hero"><div class="hero-bg">{photo('mikurigaike-tate', eager=True, alt='Mikurigaike, a crater lake below Mount Tate in the Northern Alps', pos='50% 62%')}</div>
<div class="hero-w" data-ph>{watch_img(by_id['spb507'], '(max-width:900px) 100vw, 760px', eager=True)}</div>
<div class="hero-t"><h1>Built for the Mountains</h1><p>Every Seiko Alpinist since 1959</p></div></section>
<section class="say" style="--t:#22301a"><p class="lead">In 1959, as more of Japan took to the mountains, Seiko made a watch for the climb. It was the company’s first sports watch. {len(models)} references later, it is still climbing.</p></section>
{history}
<section class="sec" id="evolution"><div class="w"><h2>Evolution</h2><p class="intro">What changed from one generation to the next, and what stayed.</p></div>{evo}</section>
<section class="sec gr" id="lineage"><div class="w"><h2>Lineage</h2><p class="intro">Solid lines are direct descent. Dashed lines reach back across a gap. The digital models share the name and nothing else, so they stand alone. Seiko has never published a family tree, so this one is ours.</p></div>{lin}</section>
<section class="sec" id="models"><div class="w"><h2>Models</h2><ul class="grid four">{''.join(card(by_id[i]) for i in ('spb507', 'spb249', 'hbc007', 'sarb017'))}</ul><p class="center"><a class="btn" href="models.html">All {len(models)} models</a></p></div></section>
<section class="sec gr" id="movement"><div class="w"><h2>Movement</h2><p class="intro">From a hand-wound calibre with 17 jewels to one that runs for three days.</p>
<div class="mv"><div class="mv-i"><img src="{E(cal_img)}" alt="Seiko calibre 6R35, seen from the back" width="566" height="409" loading="lazy" decoding="async" referrerpolicy="no-referrer">{mvh}</div><div><h3>Calibre 6R35</h3><ol>{mvl}</ol><p class="src">Photograph © <a href="{E(IMG['official-cal-6r35'].get('source_page') or '')}">Seiko Watch Corporation</a></p></div></div></div>
<div class="scr" tabindex="0" role="region" aria-label="Movement table, scrollable"><table class="mvt"><thead><tr><th scope="col">Calibre</th><th scope="col">From</th><th scope="col">Type</th><th scope="col">Power reserve</th><th scope="col">Beat</th><th scope="col">Jewels</th><th scope="col">Precision</th><th scope="col">Note</th></tr></thead><tbody>{mvt}</tbody></table></div></section>
<section class="sec" id="compass"><div class="w cx"><div class="cx-t"><h2>Compass</h2><p class="intro">The ring inside the Alpinist is not magnetic. With the sun and the hour hand, it finds north in three steps.</p>
<div class="cx-set"><label>Time <output id="cx-time">10:00</output><input type="range" id="cx-h" min="6" max="18" step="0.25" value="10"></label>
<label>Hemisphere<select id="cx-hemi"><option value="N">Northern</option><option value="S">Southern</option></select></label><label class="ck"><input type="checkbox" id="cx-dst"> Daylight saving time</label></div>
<ol class="cx-steps" aria-live="polite"><li data-s="1"></li><li data-s="2"></li><li data-s="3"></li></ol>
<p><button class="btn" type="button" id="cx-go">Show me</button> <button class="btn out" type="button" id="cx-re">Start again</button></p>
<details><summary>When it does not work</summary><p>Seiko calls the result a rough indication. The method assumes the sun is due south at noon, which is only true on your time zone’s own meridian. Near the tropics in summer the sun is too high to use. Carry a magnetic compass and a map.</p><p class="src">From Seiko’s <a href="https://www.seikowatches.com/instructions/html/SEIKO_6R31_6R35_6R38_EN/BONDSYakzlcfey">6R35 instructions</a> and the <a href="https://museum.seiko.co.jp/en/knowledge/trivia11/">Seiko Museum</a>.</p></details></div>
<div class="cx-d"><svg id="cx" viewBox="-282 -282 564 564" role="group" aria-label="Watch seen from above, with the sun and the ground around it"></svg></div></div></section>
<section class="sec gr" id="mountains"><div class="w"><h2>Mountains</h2><p class="intro">About 70% of Japan is mountainous. Seiko has never tied the Alpinist to one peak, so here are the ones its climbers know best.</p>
<div class="mt"><div class="mt-m"><div class="seg" role="group" aria-label="Map"><button type="button" aria-pressed="true" data-map="alps">Central Honshu</button><button type="button" aria-pressed="false" data-map="japan">Japan</button></div>
<div class="map" data-m="alps"><img src="assets/map/alps.svg" alt="Contour map of central Honshu, from Toyama Bay to Mount Fuji" width="1000" height="1000" loading="lazy">{pins['alps']}</div><div class="map" data-m="japan" hidden><img src="assets/map/japan.svg" alt="Contour map of Japan" width="1000" height="{TERRAIN['japan']['h']}" loading="lazy">{pins['japan']}</div>
<p class="src">Contours every 500 m, drawn from <a href="https://github.com/tilezen/joerd/blob/master/docs/attribution.md">Terrain Tiles</a> elevation data. Heights from the Geospatial Information Authority of Japan.</p></div><div class="mt-p" aria-live="polite">{mtp}</div></div></div></section>
</main>{footer()}'''
(ROOT / 'index.html').write_text(home)

# ------------------------------------------------------------------ models
def opts(vals): return ''.join(f'<option>{E(v)}</option>' for v in vals)
cals = [c[0] for c in C.MOVEMENTS if any(cal(m) == c[0] for m in models)]
cals += sorted({cal(m) for m in models} - set(cals) - {'Unnumbered'})
sel = lambda k, l, vals: f'<label>{l}<select data-f="{k}"><option value="">All</option>{opts(vals)}</select></label>'
uniq = lambda f: sorted({f(m) for m in models})
CMP = {m['id']: dict(ref=m['ref'], nick=m['nick'], img=sized(m['img']['src'], 420), cut=m['cut'], wt=bool(m['img'].get('white')), v=[m['yearLabel'], ser_by[m['seriesId']]['name'], E(m['dial']), cal(m, True), f"{m['mv']['pr']} hours" if m['mv']['pr'] else C.SOLAR.get(m['mv']['cal']), C.accuracy(m), f"{m['cs']['dia']:g} mm" if m['cs']['dia'] else None, f"{m['cs']['thick']:g} mm" if m['cs']['thick'] else None, f"{m['cs']['l2l']:g} mm" if m['cs']['l2l'] else None, C.crystal(m), C.water(m), C.compass(m), 'Yes' if m['gmt'] else 'No', C.STRAP.get(m['id']), m['marketLabel'], m['statusText'], m['qty'], m['price']]) for m in models}
mp = head('Models | Seiko Alpinist Archive', f'All {len(models)} Seiko Alpinist references, 1959 to today. Filter by dial, movement, size and market, and compare up to four.', path='models.html')
mp += f'''<body data-base="">{header(here='models.html')}<main id="main"><div class="w pg"><h1>Models</h1>
<form class="flt" id="flt" onsubmit="return false">{sel('ser', 'Series', [])}{sel('col', 'Colour', uniq(lambda m: m['color']))}{sel('cal', 'Movement', cals + ['Unnumbered'])}{sel('size', 'Size', ['Under 38 mm', '38 mm', '39.5 mm', 'Over 44 mm', 'Not documented'])}{sel('dec', 'Decade', sorted({f"{m['sort'] // 10 * 10}s" for m in models}))}{sel('mkt', 'Market', ['Japan only', 'Regional', 'Worldwide'])}{sel('st', 'Status', ['Current', 'Limited edition', 'Discontinued'])}
<div class="cks"><label><input type="checkbox" data-c="cmp"> Compass</label><label><input type="checkbox" data-c="gmt"> GMT</label></div></form>
<p class="cnt"><span id="cnt" aria-live="polite">{len(models)} models</span><button type="button" id="rst" hidden>Clear filters</button></p>
<div id="res">{''.join(f'<section class="grp" id="s-{s["id"]}" data-name="{E(s["name"])}"><h2>{E(s["name"])}</h2>{f'<p class="g-n">{E(C.SERIES_NOTE[s["id"]])}</p>' if s["id"] in C.SERIES_NOTE else ''}<ul class="grid">{"".join(card(m, compare=True) for m in s["m"])}</ul></section>' for s in reversed(SER))}</div>
<p class="none" id="none" hidden>No Alpinist matches those filters.</p></div>
<div class="tray" id="tray" hidden><span id="tray-n"></span><button type="button" class="btn inv" id="tray-go">Compare</button><button type="button" id="tray-x">Clear</button></div>
<dialog class="cmpd" id="cmpd" aria-labelledby="cmpd-t"><div class="cmpd-h"><h2 id="cmpd-t">Compare</h2><label><input type="checkbox" id="cmp-diff"> Differences only</label><form method="dialog"><button class="btn out">Close</button></form></div><div class="scr" id="cmpd-b"></div></dialog>
</main><script>window.CMP={json.dumps(CMP, ensure_ascii=False, separators=(',', ':'))};</script>{footer()}'''
mp = mp.replace('<select data-f="ser"><option value="">All</option></select>', '<select data-f="ser"><option value="">All</option>' + ''.join(f'<option value="{s["id"]}">{E(s["name"])}</option>' for s in reversed(SER)) + '</select>')
(ROOT / 'models.html').write_text(mp)

# ------------------------------------------------------------------ archive
def arch(k, a):
    i, y, t, txt = a; r = IMG[i]
    if r.get('url') and not r.get('file'): im = f'<img src="{E(r["url"])}" alt="{E(r.get("alt") or t)}" loading="lazy" decoding="async" referrerpolicy="no-referrer">'; cr = f'© <a href="{E(r.get("source_page") or r.get("source_url") or "")}">Seiko Watch Corporation</a>'
    else: im = photo(i, '(max-width:700px) 100vw, 45vw', alt=r.get('alt') or t); cr = credit(i, place=False)
    return f'<figure class="ar"><div data-ph>{im}</div><figcaption><span class="ref">{y}</span><h3>{E(t)}</h3><p>{E(txt)}</p><p class="src">{cr}</p></figcaption></figure>'
cf = {f['id']: f for f in D.context['context_facts']}
ctx = ''.join(f'<li><b class="ref">{y}</b><p>{E(t)} {f"<a href={chr(34)}{E(cf[i]['sources'][0])}{chr(34)}>Source</a>" if isinstance(i, str) else f"<span class=src>Ryugo, page {i}</span>"}</p></li>' for y, t, i in C.CONTEXT)
seen, S = set(), {'official': [], 'press': [], 'other': []}
for f in D.context['further_reading']: S['other'].append((f['title'], f['url'])); seen.add(f['url'])
for m in models:
    for x in m['sources']:
        if isinstance(x, dict) and x.get('url') and x['url'] not in seen:
            seen.add(x['url']); S['official' if (x.get('tier') or '').startswith('official') else 'press' if x.get('tier') == 'press' else 'other'].append((x.get('title') or x['url'], x['url']))
srcs = ''.join(f'<details class="srcs"><summary>{n} ({len(S[k])})</summary><ul>{"".join(f"<li><a href={chr(34)}{E(u)}{chr(34)}>{E(t)}</a></li>" for t, u in S[k])}</ul></details>' for k, n in (('official', 'Seiko'), ('press', 'Watch press'), ('other', 'References, dealers and institutions')))
bk = C.BOOK
ap = head('Archive | Seiko Alpinist Archive', 'The first Alpinist, the company behind it and the climbers it was made for. Photographs, dates and sources.', path='archive.html')
ap += f'''<body data-base="">{header(here='archive.html')}<main id="main"><div class="w pg"><h1>Archive</h1><p class="intro">The first Alpinist, the company behind it, and the climbers who came before.</p><div class="ars">{''.join(arch(k, a) for k, a in enumerate(C.ARCHIVE))}</div></div>
<section class="sec gr"><div class="w two"><h2>Seiko and the mountains</h2><ul class="ctx">{ctx}</ul></div></section>
<section class="sec" id="export"><div class="w two"><h2>Export relatives</h2><div><p>Three watches that share the first Alpinist’s case, hands or movement without carrying its name. Sadao Ryugo documents them in his book. When he asked Seiko Watch about the Safir, it had no information.</p><ul class="ctx wide">{''.join(f'<li><b>{E(a)}</b><p><strong>{E(r)}.</strong> {E(t)} <span class="src">Pages {p}</span></p></li>' for a, r, t, p in C.EXPORT)}</ul></div></div></section>
<section class="sec gr"><div class="w two"><h2>The book</h2><div class="bk"><h3>{bk['title']}</h3><p>{bk['author']} <span lang="ja">流郷貞夫</span></p><p>{bk['text']}</p><p class="src">{bk['note']}</p><p><a class="btn" href="{bk['url']}">Find the book</a></p></div></div></section>
<section class="sec" id="sources"><div class="w two"><h2>Sources</h2><div><p>Seiko’s own pages, archived catalogues and manuals come first, then the watch press, then dealers and collectors. Where they disagree, the page for that watch says so.</p>{srcs}</div></div></section>
</main>{footer()}'''
(ROOT / 'archive.html').write_text(ap)

idx = [dict(id=m['id'], ref=m['ref'], nick=m['nick'], series=ser_by[m['seriesId']]['name'], year=m['yearLabel'], cal=cal(m, True), img=sized(m['img']['src'], 160) if m['img'].get('hotlink') else m['img']['src'], cut=m['cut'], wt=bool(m['img'].get('white')),
            hay=' '.join(str(x) for x in (m['refs']['primary'], m['refs'].get('jp') or '', m['nickname'] or '', ser_by[m['seriesId']]['name'], m['yearLabel'], m['mv']['cal'] or '', m['color'], m['dial'], m['marketLabel'], m['statusText'], 'gmt' if m['gmt'] else '', 'compass' if m['compass'].get('has') else '')).lower()) for m in reversed(chron)]
(ROOT / 'assets/js/search-index.js').write_text('window.IDX=' + json.dumps(idx, ensure_ascii=False, separators=(',', ':')))
print(len(models), 'watches,', len(SER), 'series')
