# Seiko Alpinist Archive

Every Seiko Alpinist since 1959: 58 references, their history, movements and mountains. An independent fan archive, not affiliated with Seiko.

Live at https://retrocherry.github.io/seiko-alpinist-archive/

## Work on it

```bash
python3 tools/build.py
```

```bash
python3 -m http.server 8791
```

| File | What it holds |
|---|---|
| `research/*.json` | Facts, sources, disputes and photo licences. The record of what is known. |
| `tools/content.py` | How it reads: dial names, lead lines, landscapes, history panels, open questions. Edit this to change copy. |
| `tools/build.py` | Turns both into `index.html`, `models.html`, `archive.html` and `watches/`. |
| `assets/css/site.css`, `assets/js/site.js` | All styling and behaviour. No framework. |
| `tools/make_images.py` | Makes the AVIF and JPEG sizes in `assets/photo/`. Needs Pillow. |
| `tools/check_links.py` | Checks that every linked photograph still loads. |
| `tools/fetch_terrain.py`, `tools/make_contours.py` | Real elevation contours for the maps. |

Official Seiko, dealer and press photographs are linked from their own sites with credit, not copied. Anything not confirmed is named under "Unconfirmed" on that watch's page.
