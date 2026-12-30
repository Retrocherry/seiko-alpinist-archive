(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const base = document.body.dataset.base || '', calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

/* header turns solid once the hero moves */
const hd = $('.hd.clear');
if (hd) { const f = () => hd.classList.toggle('on', scrollY > 40); addEventListener('scroll', f, { passive: true }); f(); }
$$('#menu a').forEach(a => a.addEventListener('click', () => $('#menu').hidePopover?.()));

/* carry the watch from its card into its page */
document.addEventListener('click', e => { const im = e.target.closest('.card a')?.querySelector('img'); if (im && !e.metaKey && !e.ctrlKey) { $$('img').forEach(i => i.style.viewTransitionName = ''); im.style.viewTransitionName = 'watch'; } });

/* history scrubber */
const hist = $('#history');
if (hist) {
  const r = $('.scrub input', hist), t = $$('.ticks a', hist), last = t.length - 1, top = () => hist.getBoundingClientRect().top + scrollY;
  let held = false;
  const paint = i => { r.style.setProperty('--p', i / last * 100 + '%'); r.setAttribute('aria-valuetext', t[i].textContent); t.forEach((a, k) => a.classList.toggle('on', k === i)); };
  const go = (i, b) => scrollTo({ top: top() + i * innerHeight, behavior: b });
  r.addEventListener('input', () => { held = true; paint(+r.value); go(+r.value, 'instant'); });
  r.addEventListener('change', () => { held = false; });
  addEventListener('scroll', () => { if (held) return; const i = Math.max(0, Math.min(last, Math.round((scrollY - top()) / innerHeight))); r.value = i; paint(i); }, { passive: true });
  if (getComputedStyle($('.panel', hist)).position === 'sticky') t.forEach((a, i) => a.addEventListener('click', e => { e.preventDefault(); go(i, calm ? 'instant' : 'smooth'); }));
  paint(0);
}

/* movement: number and description light together */
$$('.mv-i button').forEach((b, i) => { const li = $$('.mv li')[i], on = v => () => { b.classList.toggle('on', v); li.classList.toggle('on', v); }; [b, li].forEach(x => { x.addEventListener('pointerenter', on(true)); x.addEventListener('pointerleave', on(false)); }); b.addEventListener('focus', on(true)); b.addEventListener('blur', on(false)); });

/* mountains */
const mt = $('.mt');
if (mt) {
  const pick = k => { $$('[data-mt]', mt).forEach(b => { b.classList.toggle('on', b.dataset.mt === k); b.setAttribute('aria-pressed', b.dataset.mt === k); }); $$('[data-mp]', mt).forEach(f => f.hidden = f.dataset.mp !== k); };
  mt.addEventListener('click', e => {
    const p = e.target.closest('[data-mt]'), s = e.target.closest('[data-map]');
    if (p) pick(p.dataset.mt);
    if (s) { $$('[data-map]', mt).forEach(b => b.setAttribute('aria-pressed', b === s)); $$('.map', mt).forEach(m => m.hidden = m.dataset.m !== s.dataset.map); if (s.dataset.map === 'japan') pick($('[data-m=japan] [data-mt]:last-of-type', mt).dataset.mt); else pick('0'); }
  });
  pick('0');
}

/* compass: point the watch, halve the angle, turn the ring */
const cx = $('#cx');
if (cx) {
  const R = Math.PI / 180, P = (r, a) => [r * Math.sin(a * R), -r * Math.cos(a * R)].map(v => +v.toFixed(2)), mod = a => ((a % 360) + 360) % 360, dif = (a, b) => mod(a - b + 180) - 180;
  const st = cx.st = { w: 0, r: 0, o: 48 }, h = $('#cx-h'), hemi = $('#cx-hemi'), dst = $('#cx-dst');
  let ringTicks = '', dial = '';
  for (let a = 0; a < 360; a += 10) { const [x1, y1] = P(150, a), [x2, y2] = P(a % 30 ? 145 : 141, a); if (a % 90) ringTicks += `<path d="M${x1} ${y1}L${x2} ${y2}"/>`; }
  ['N', 'E', 'S', 'W'].forEach((c, i) => { const a = i * 90, [x, y] = P(138, a); ringTicks += `<path d="M0-151l12 22h-24z" transform="rotate(${a})" fill="${i ? '#000' : '#c8102e'}" stroke="none"/><text x="${x}" y="${y}" transform="rotate(${a} ${x} ${y})" dy="4" fill="#fff" stroke="none" font-size="11" text-anchor="middle">${c}</text>`; });
  for (let m = 0; m < 60; m++) { const [x1, y1] = P(118, m * 6), [x2, y2] = P(m % 5 ? 114 : 110, m * 6); dial += `<path d="M${x1} ${y1}L${x2} ${y2}"/>`; }
  for (let n = 1; n < 13; n++) { const a = n * 30, [x, y] = P(94, a); dial += n % 2 ? `<path d="M0-106l6 24h-12z" transform="rotate(${a})"/>` : `<text x="${x}" y="${y}" dy="8" fill="#000" stroke="none" font-size="23" text-anchor="middle">${n}</text>`; }
  cx.innerHTML = `<g font-family="Jost,sans-serif" font-weight="500" stroke="#000" fill="none" stroke-width="1.2">
    <circle r="250" stroke="#bbb"/><g class="gd" id="cx-gd" opacity="0"></g>
    <path id="cx-ray" stroke="#000" stroke-dasharray="2 5"/>
    <g id="cx-w" role="slider" tabindex="0" aria-label="Turn the watch" aria-valuemin="0" aria-valuemax="359"><path fill="#fff" d="M-96-140l-6-50h34l6 34zM96-140l6-50h-34l-6 34zM-96 140l-6 50h34l6-34zM96 140l6 50h-34l-6-34z"/><path fill="#fff" d="M166-13h26v26h-26z"/><path fill="#fff" d="M166-11h22v22h-22z" transform="rotate(32)"/><circle class="fo" r="172" fill="#fff" stroke-width="1.6"/><circle r="160"/>
      <g id="cx-r" role="slider" tabindex="0" aria-label="Turn the compass ring" aria-valuemin="0" aria-valuemax="359"><circle class="fo" r="154" fill="#fff"/>${ringTicks}</g>
      <circle r="122" fill="#fff" pointer-events="all"/><g pointer-events="none">${dial}</g>
      <g id="cx-b" pointer-events="none" opacity="0"><path id="cx-arc" stroke="#c8102e" stroke-width="1.6"/><path id="cx-bl" stroke="#c8102e" stroke-width="1.6"/></g>
      <g id="cx-m" pointer-events="none"><path fill="#fff" d="M-3 16l0-90 3-24 3 24v90z"/></g>
      <g id="cx-hh" pointer-events="none"><path fill="#fff" d="M-3 14v-32c-11-9-11-24 3-46 14 22 14 37 3 46v32z"/><path d="M0-26v-34M-7-34h14"/></g><circle r="5" fill="#000" pointer-events="none"/></g>
    <g id="cx-s" role="slider" tabindex="0" aria-label="Sun, drag to change the time" aria-valuemin="6" aria-valuemax="18"><circle r="26" fill="transparent" stroke="none"/><circle class="fo" r="13" fill="#fff" stroke-width="1.6"/>${[0, 45, 90, 135, 180, 225, 270, 315].map(a => `<path d="M0-18v-7" transform="rotate(${a})"/>`).join('')}</g></g>`;
  const calc = () => { const t = +h.value, d = dst.checked ? 1 : 0, N = hemi.value === 'N', sol = t - d - 12, hand = mod(t * 30), ref = d * 30; return { t, d, N, hand, ref, sun: mod((N ? 180 + sol * 15 : -sol * 15) + st.o), bis: mod(ref + sol * 15), sol }; };
  let was = '';
  const draw = () => {
    const c = calc(), aim = c.N ? c.hand : c.ref, e1 = Math.abs(dif(st.w + aim, c.sun)), want = mod(c.bis - (c.N ? 180 : 0)), ok1 = e1 < 4, e2 = Math.abs(dif(st.r, want)), ok2 = ok1 && e2 < 4;
    $('#cx-w').setAttribute('transform', `rotate(${st.w})`); $('#cx-r').setAttribute('transform', `rotate(${st.r})`); $('#cx-hh').setAttribute('transform', `rotate(${c.hand})`); $('#cx-m').setAttribute('transform', `rotate(${c.t % 1 * 360})`);
    const [sx, sy] = P(228, c.sun); $('#cx-s').setAttribute('transform', `translate(${sx} ${sy})`); $('#cx-ray').setAttribute('d', `M0 0L${P(206, c.sun)}`);
    $('#cx-b').setAttribute('opacity', ok1 ? 1 : 0); const [a1, a2] = [P(70, c.ref), P(70, c.hand)]; $('#cx-arc').setAttribute('d', Math.abs(c.sol) < .1 ? '' : `M${a1}A70 70 0 0 ${c.sol > 0 ? 1 : 0} ${a2}`); $('#cx-bl').setAttribute('d', `M0 0L${P(122, c.bis)}`);
    const g = $('#cx-gd'); g.innerHTML = ['N', 'E', 'S', 'W'].map((k, i) => { const [x, y] = P(266, i * 90 + st.o), [x1, y1] = P(244, i * 90 + st.o), [x2, y2] = P(256, i * 90 + st.o); return `<path d="M${x1} ${y1}L${x2} ${y2}"/><text x="${x}" y="${y}" dy="6" font-size="17" fill="${i ? '#000' : '#c8102e'}" stroke="none" text-anchor="middle">${k}</text>`; }).join(''); g.setAttribute('opacity', ok2 ? 1 : 0);
    const noon = c.d ? '1' : '12', S = $$('.cx-steps li');
    const txt = [c.N ? 'Lay the watch flat and turn it until the hour hand points at the sun.' : `Lay the watch flat and turn it until ${noon} o’clock points at the sun.`,
      c.N ? `Halfway between the hour hand and ${noon} is south. The red line marks it.` : `Halfway between ${noon} and the hour hand is north. The red line marks it.`,
      ok2 ? 'The ring now shows every direction. North is where the red marker points.' : `Turn the ring with the crown at four until ${c.N ? 'S' : 'N'} meets the red line.`], cls = ok2 ? ['done', 'done', 'done'] : ok1 ? ['done', 'done', 'now'] : ['now', '', ''];
    const key = txt + cls; if (key !== was) { S.forEach((li, i) => { li.textContent = txt[i]; li.className = cls[i]; }); was = key; }
    $('#cx-time').textContent = `${Math.floor(c.t)}:${String(Math.round(c.t % 1 * 60)).padStart(2, '0')}`;
    $('#cx-w').setAttribute('aria-valuenow', Math.round(mod(st.w))); $('#cx-r').setAttribute('aria-valuenow', Math.round(mod(st.r))); $('#cx-s').setAttribute('aria-valuenow', c.t);
  };
  const ang = e => { const b = cx.getBoundingClientRect(); return Math.atan2(e.clientX - b.left - b.width / 2, -(e.clientY - b.top - b.height / 2)) / R; };
  const setSun = a => { const c = calc(), az = dif(a - st.o, c.N ? 180 : 0); h.value = Math.max(6 + c.d, Math.min(18 + c.d, 12 + c.d + (c.N ? az : -az) / 15)); };
  let anim = 0;
  const grab = (el, get, set, step) => {
    let a0 = null, v0;
    el.addEventListener('pointerdown', e => { e.stopPropagation(); e.preventDefault(); cancelAnimationFrame(anim); el.setPointerCapture(e.pointerId); el.focus({ focusVisible: false }); a0 = ang(e); v0 = get(); });
    el.addEventListener('pointermove', e => { if (a0 === null) return; set(mod(v0 + ang(e) - a0), ang(e)); draw(); });
    ['pointerup', 'pointercancel'].forEach(n => el.addEventListener(n, () => a0 = null));
    el.addEventListener('keydown', e => { const k = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key]; if (!k) return; e.preventDefault(); e.stopPropagation(); cancelAnimationFrame(anim); step(k); draw(); });
  };
  grab($('#cx-w'), () => st.w, v => st.w = v, k => st.w = mod(st.w + k * 3)); grab($('#cx-r'), () => st.r, v => st.r = v, k => st.r = mod(st.r + k * 3)); grab($('#cx-s'), () => 0, (v, a) => setSun(a), k => h.value = +h.value + k * .25);
  const to = (k, v, ms) => new Promise(res => { const a = st[k], d = dif(v, a), t0 = performance.now(); if (calm) { st[k] = v; draw(); return res(); } const f = t => { const p = Math.min(1, (t - t0) / ms), q = p < .5 ? 4 * p ** 3 : 1 - (-2 * p + 2) ** 3 / 2; st[k] = a + d * q; draw(); p < 1 ? anim = requestAnimationFrame(f) : res(); }; anim = requestAnimationFrame(f); });
  $('#cx-go').addEventListener('click', async () => { cancelAnimationFrame(anim); let c = calc(); await to('w', c.sun - (c.N ? c.hand : c.ref), 1500); await new Promise(r => setTimeout(r, calm ? 0 : 900)); c = calc(); await to('r', c.bis - (c.N ? 180 : 0), 1500); });
  $('#cx-re').addEventListener('click', () => { cancelAnimationFrame(anim); st.o = Math.random() * 360; st.w = 0; st.r = 0; draw(); });
  [h, hemi, dst].forEach(i => i.addEventListener('input', () => { cancelAnimationFrame(anim); if (i === dst) { h.min = dst.checked ? 7 : 6; h.max = dst.checked ? 19 : 18; } draw(); })); draw();
}

/* models: filter and compare */
const flt = $('#flt');
if (flt) {
  const cards = $$('.card[data-id]'), sels = $$('[data-f]', flt), chk = $$('[data-c]', flt), q = new URLSearchParams(location.search);
  sels.forEach(s => { const v = q.get(s.dataset.f); if (v && [...s.options].some(o => o.value === v)) s.value = v; }); chk.forEach(c => c.checked = q.has(c.dataset.c));
  const run = () => {
    let n = 0; const u = new URLSearchParams();
    sels.forEach(s => s.value && u.set(s.dataset.f, s.value)); chk.forEach(c => c.checked && u.set(c.dataset.c, 1));
    cards.forEach(c => { const ok = sels.every(s => !s.value || c.dataset[s.dataset.f] === s.value) && chk.every(x => !x.checked || c.dataset[x.dataset.c] === '1'); c.hidden = !ok; n += ok; });
    $('#res').classList.toggle('flat', u.size > 0 && !u.has('ser')); $$('.grp').forEach(g => g.hidden = !$('.card:not([hidden])', g));
    $('#cnt').textContent = n === 1 ? '1 model' : n + ' models'; $('#none').hidden = n > 0; $('#rst').hidden = !u.size;
    history.replaceState(null, '', (u.size ? '?' + u : location.pathname) + (u.size ? '' : location.hash));
  };
  flt.addEventListener('change', run); $('#rst').addEventListener('click', () => { flt.reset(); sels.forEach(s => s.value = ''); chk.forEach(c => c.checked = false); run(); }); if (location.search) run();

  const L = ['Released', 'Series', 'Colour', 'Movement', 'Power reserve', 'Precision', 'Diameter', 'Thickness', 'Lug to lug', 'Crystal', 'Water resistance', 'Compass', 'GMT', 'Band', 'Market', 'Status', 'Quantity', 'Launch price'], pickd = new Set, tray = $('#tray'), dlg = $('#cmpd');
  const upd = () => { tray.hidden = !pickd.size; $('#tray-n').textContent = pickd.size === 1 ? '1 selected. Choose one more.' : `${pickd.size} selected`; $('#tray-go').disabled = pickd.size < 2; $('#tray-go').hidden = pickd.size < 2; $$('.cmp input').forEach(i => { i.checked = pickd.has(i.value); i.disabled = pickd.size >= 4 && !i.checked; }); };
  document.addEventListener('change', e => { if (!e.target.closest('.cmp')) return; e.target.checked ? pickd.add(e.target.value) : pickd.delete(e.target.value); upd(); });
  const table = () => { const m = [...pickd].map(i => [i, CMP[i]]), only = $('#cmp-diff').checked;
    $('#cmpd-b').innerHTML = `<table><thead><tr><td></td>${m.map(([i, x]) => `<th scope="col"><a href="watches/${i}.html"><span class="tile ${x.cut ? '' : x.wt ? 'wt' : 'ph'}"><img src="${esc(x.img)}" alt="" referrerpolicy="no-referrer"></span><span class="ref">${esc(x.ref)}</span></a>${x.nick ? `<br><small>${esc(x.nick)}</small>` : ''}</th>`).join('')}</tr></thead><tbody>${L.map((l, k) => { const v = m.map(([, x]) => x.v[k]), same = new Set(v).size === 1; return same && only || v.every(x => !x) ? '' : `<tr class="${same ? 'same' : ''}"><th scope="row">${l}</th>${v.map(x => `<td>${x || (l === 'Quantity' ? 'Not limited' : 'Unconfirmed')}</td>`).join('')}</tr>`; }).join('')}</tbody></table>`; };
  $('#tray-go').addEventListener('click', () => { table(); dlg.showModal(); }); $('#cmp-diff').addEventListener('change', table); $('#tray-x').addEventListener('click', () => { pickd.clear(); upd(); });
  dlg.addEventListener('click', e => e.target === dlg && dlg.close()); upd();
}

/* search */
const D = document.createElement('dialog'); D.className = 'sr'; D.setAttribute('aria-label', 'Search');
D.innerHTML = '<form role="search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg><input type="search" aria-label="Search watches" placeholder="Reference, name, colour or year" autocomplete="off" spellcheck="false" role="combobox" aria-expanded="true" aria-controls="sr-l"><button type="button">Close</button></form><ul id="sr-l" role="listbox" aria-label="Watches"></ul>';
document.body.append(D);
const qi = $('input', D), ql = $('ul', D); let hit = [], at = 0;
const list = () => {
  const t = qi.value.toLowerCase().split(/\s+/).filter(Boolean), I = window.IDX || [];
  hit = (t.length ? I.map(m => [t.reduce((s, w) => s < 0 ? s : m.ref.toLowerCase().startsWith(w) ? s + 9 : (m.nick || '').toLowerCase().includes(w) ? s + 6 : m.hay.includes(w) ? s + 1 : -1, 0), m]).filter(x => x[0] >= 0).sort((a, b) => b[0] - a[0]).map(x => x[1]) : I.slice(0, 8));
  at = Math.min(at, Math.max(0, hit.length - 1));
  ql.innerHTML = hit.length ? hit.map((m, i) => `<li role="option" id="sr${i}" aria-selected="${i === at}"><a tabindex="-1" href="${base}watches/${m.id}.html"><span class="tile ${m.cut ? '' : m.wt ? 'wt' : 'ph'}"><img src="${m.img.startsWith('http') ? '' : base}${esc(m.img)}" alt="" loading="lazy" referrerpolicy="no-referrer"></span><span><b class="ref">${esc(m.ref)}</b>${m.nick ? ' ' + esc(m.nick) : ''}<small>${esc(m.series)}, ${esc(m.year)}</small></span></a></li>`).join('') : '<li class="no">Nothing found. Try a reference such as SPB249, or a colour.</li>';
  qi.setAttribute('aria-activedescendant', hit.length ? 'sr' + at : '');
};
const open = () => { if (D.open) return; qi.value = ''; at = 0; list(); D.showModal(); qi.focus(); };
qi.addEventListener('input', () => { at = 0; list(); });
qi.addEventListener('keydown', e => { const k = { ArrowDown: 1, ArrowUp: -1 }[e.key]; if (k && hit.length) { e.preventDefault(); at = (at + k + hit.length) % hit.length; list(); $('#sr' + at)?.scrollIntoView({ block: 'nearest' }); } });
$('form', D).addEventListener('submit', e => { e.preventDefault(); if (hit[at]) location.href = `${base}watches/${hit[at].id}.html`; });
$('button', D).addEventListener('click', () => D.close()); D.addEventListener('click', e => e.target === D && D.close());
$$('[data-search]').forEach(b => b.addEventListener('click', open));
addEventListener('keydown', e => { if (e.key === '/' && !/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); open(); } });
})();
