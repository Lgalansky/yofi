"""Category page in the Gallery, in the user's own design (Dec 25, 21:14, sent as a picture: "On. A category"). Runs last, after galcard.py.
usage: python3 galcat.py in.html out.html
Tapping a category tile (or the category tag on the big photo) opens its page: back link, category name and count, + Add photo for that category, a big photo with
arrows, "1 of 3" and swipe, the same Improve card, then every photo in the category, three across with names."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* galcat */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("window.__gxShow = id => { const p = phOf(id); if (p && p.s) { GX.c = themeOf(p); GX.id = p.id; } };", "/* galcat */ window.__gxShow = id => { const p = phOf(id); if (p && p.s) { GX.c = themeOf(p); GX.id = p.id; if (GX.v === GX.c) GX.vi = p.id; else GX.v = null; } };")
R("const gcTag = c => `<span class=\"gc-tag\"><svg viewBox=\"0 0 40 40\" aria-hidden=\"true\">${GCI[c] || GCI.Other}</svg>${c}</span>`;",
  "const GCV = '<svg class=\"cv\" viewBox=\"0 0 24 40\" aria-hidden=\"true\"><path d=\"M5 5l14 15L5 35\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"6.500\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>', gcTag = (c, n) => `<button type=\"button\" class=\"gc-tag\" data-gcv=\"${c}\" aria-label=\"Open ${c}, ${n} photo${n === 1 ? '' : 's'}\"><svg viewBox=\"0 0 40 40\" aria-hidden=\"true\">${GCI[c] || GCI.Other}</svg>${c}${GCV}</button>`;")
R("    if (!by[GX.c]) { GX.c = has[0]; GX.id = null; } const L = by[GX.c], p = L.find(x => x.id === GX.id) || L[0],", "    if (GX.v && !by[GX.v]) GX.v = null; const V = GX.v; if (!by[GX.c]) { GX.c = has[0]; GX.id = null; } const L = by[V || GX.c], p = L.find(x => x.id === (V ? GX.vi : GX.id)) || L[0],")
a = s.index("    return `<div class=\"gx-h gc-h\">"); b = s.index("      <div class=\"gx-n\">", a); c = s.index("      ${L.length > 1 ? `<div class=\"gx-t\">", b); d = s.index("      ${rest.length ? `<div class=\"gc-g\">", c)
core = s[b:c]
s = s[:a] + r"""    const info = `""" + core.strip('\n') + r"""`, hero = `<button type="button" class="gx-big" data-gximp="${p.id}" aria-label="${held ? 'Win back' : 'Improve'} ${esc(nm)}"><img src="${p.src}" alt="">${gxMed(v)}</button>`;
    if (V) { const k = L.indexOf(p), n = L.length, one = V !== 'Other', ad = one ? `data-gxno="${WKT.indexOf(V)}"` : 'data-gxadd';
      return `<button type="button" class="gv-bk" data-gcb>${GCV}My gallery</button><div class="gx-h gc-h"><div><h2>${V}</h2><span>${n} photo${n === 1 ? '' : 's'}</span></div><button type="button" class="gc-add" ${ad}><i>+</i>Add photo</button></div>
      <div class="gc-card gv"><div class="gv-ph">${hero}${n > 1 ? `<span class="gv-n">${k + 1} of ${n}</span><button type="button" class="gv-a l" data-gcs="${L[(k + n - 1) % n].id}" aria-label="Previous photo">${GCV}</button><button type="button" class="gv-a r" data-gcs="${L[(k + 1) % n].id}" aria-label="Next photo">${GCV}</button>` : ''}</div>
      ${info}</div><div class="gv-t">${L.map(x => { const m = alName(x); return `<button type="button" class="${x === p ? 'on' : ''}" data-gcs="${x.id}" aria-label="${esc(m)}, ${x.s.total}"${x === p ? ' aria-current="true"' : ''}><span><img src="${x.src}" alt="">${gxMed(x.s.total)}${x === p ? '<i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.500l4.500 4.500L19 7.500" fill="none" stroke="#fff" stroke-width="3.600" stroke-linecap="round" stroke-linejoin="round"/></svg></i>' : ''}</span><b style="--k:${Math.min(1, 11.5 / Math.max(1, Math.max(...m.split(' ').map(w => w.length), Math.min(m.length, 12)))).toFixed(2)}">${esc(m)}</b></button>`; }).join('')}${n < 3 ? `<button type="button" class="ad" ${ad}><span><em>+</em></span><b>Add another</b></button>` : ''}</div>`; }
    return `<div class="gx-h gc-h"><div><h2>My gallery</h2><span>${N} photo${N === 1 ? '' : 's'}</span></div><button type="button" class="gc-add" data-gxadd><i>+</i>Add photo</button></div>
      <div class="gc-card"><div class="gv-ph">${hero}${gcTag(GX.c, L.length)}</div>
      ${info}</div>
""" + s[d:]
R('class="gc-t" data-gxc="${c}" data-up="1"', 'class="gc-t" data-gcv="${c}"')
R("    g.querySelectorAll('[data-gximp]').forEach(b => { b.onclick = () => { const p = phOf(b.dataset.gximp); if (!p) return; GX.id = p.id;", """    g.querySelectorAll('[data-gcv]').forEach(b => { b.onclick = () => { GX.v = b.dataset.gcv; GX.vi = GX.v === GX.c ? GX.id : null; GX.y = st.scrollTop; re(true); }; });
    g.querySelectorAll('[data-gcb]').forEach(b => { b.onclick = () => { GX.v = null; re(true); st.scrollTop = GX.y || 0; }; });
    g.querySelectorAll('[data-gcs]').forEach(b => { b.onclick = () => { GX.vi = b.dataset.gcs; re(false); }; });
    g.querySelectorAll('.rv-tabs [data-rvt="week"]').forEach(b => b.addEventListener('click', () => { GX.v = null; GX.y = 0; }, true));
    const gp = g.querySelector('.gv .gv-ph'), nxA = g.querySelector('.gv-a.r'); if (gp && nxA) { let x0 = null, y0 = 0; gp.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; e.stopPropagation(); }, { passive: true }); gp.addEventListener('touchmove', e => e.stopPropagation(), { passive: true });
      gp.addEventListener('touchend', e => { e.stopPropagation(); if (x0 == null) return; const dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; x0 = null; if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.5) { e.preventDefault(); (dx < 0 ? nxA : g.querySelector('.gv-a.l')).click(); } }); }
    g.querySelectorAll('[data-gximp]').forEach(b => { b.onclick = () => { const p = phOf(b.dataset.gximp); if (!p) return; if (!GX.v) GX.id = p.id;""")
Z = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #studio .mw.gx.gx.gx'
u = lambda n: f'calc(var(--g)*{n})'; SER = "Fraunces,Georgia,serif;font-variation-settings:'opsz' 9"; SAN = '"Nunito Sans",sans-serif'; BLU = 'linear-gradient(#1B5BFF,#0B46EC 50%,#0A35CC)'; N = '#07123F'
rules = [(' .gv-ph', 'position:relative'), (' .gc-tag', 'z-index:2;margin:0'), (' .gc-tag .cv', f'width:{u(13)};height:{u(22)};fill:none;margin-left:{u(2)}'),
 (' .gv-bk', f'display:flex;align-items:center;gap:{u(18)};margin:{u(-2)} 0 {u(12)} {u(14)};padding:{u(12)} {u(20)} {u(12)} 0;border:0;background:none;font:900 {u(37)}/1 {SER};color:#1B2F6B'), (' .gv-bk .cv', f'width:{u(21)};height:{u(34)};transform:scaleX(-1)'),
 (' .gv .gx-big', f'height:{u(554)}'), (' .gv .gx-big img', 'object-position:50% 42%'), (' .gv .gx-big .shb', f'left:{u(16)}!important;right:auto!important;top:{u(14)}!important'),
 (' .gv-n', f'position:absolute;right:{u(16)};top:{u(22)};padding:{u(11)} {u(28)} {u(12)};border-radius:99px;background:rgba(9,22,66,.9);font:900 {u(33)}/1 {SAN};color:#fff;pointer-events:none'),
 (' .gv-a', f'position:absolute;top:50%;width:{u(72)};height:{u(72)};margin-top:{u(-36)};padding:0;display:grid;place-items:center;border:{u(5)} solid #F0B92E;border-radius:50%;background:linear-gradient(#17397F,#0B1F55);box-shadow:0 {u(4)} {u(8)} rgba(20,20,40,.35);color:#fff'), (' .gv-a::after', "content:'';position:absolute;inset:-9px"), (' .gv-a.l', f'left:{u(6)}'), (' .gv-a.r', f'right:{u(6)}'), (' .gv-a .cv', f'width:{u(19)};height:{u(32)};margin-left:{u(5)}'), (' .gv-a.l .cv', f'transform:scaleX(-1);margin:0 {u(5)} 0 0'),
 (' .gv-t', f'display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:{u(26)} {u(20)};margin:{u(40)} 0 {u(40)}'), (' .gv-t button', f'min-width:0;padding:0;border:0;background:none;color:{N};text-align:center'), (' .gv-t button>span', f'position:relative;display:block;height:{u(306)};border:{u(7)} solid #fff;border-radius:{u(34)};background:#fff;box-shadow:0 {u(5)} {u(11)} rgba(90,60,20,.26);box-sizing:border-box'), (' .gv-t .on>span', f'box-shadow:0 0 0 {u(8)} #0F4BF0,0 {u(8)} {u(14)} rgba(20,50,140,.35)'),
 (' .gv-t img', f'display:block;width:100%;height:100%;object-fit:cover;object-position:50% 40%;border-radius:{u(27)}'), (' .gv-t .gx-m', f'right:{u(6)};bottom:{u(4)};width:{u(80)};font-size:{u(35)}'), (' .gv-t .shb', 'display:none!important'),
 (' .gv-t button>span>i', f'position:absolute;left:{u(4)};top:{u(4)};display:grid;place-items:center;width:{u(58)};height:{u(58)};border:{u(5)} solid #fff;border-radius:50%;background:{BLU};box-sizing:border-box'), (' .gv-t button>span>i svg', f'width:{u(38)};height:{u(38)}'),
 (' .gv-t button>b', f'display:block;margin-top:{u(20)};font:900 calc(var(--g)*36*var(--k,1))/1.12 {SER};color:{N};overflow-wrap:anywhere'), (' .gv-t .ad>span', f'display:grid;place-items:center;border:{u(4)} dashed #8FACE8;background:#EDF3FF;box-shadow:none'), (' .gv-t .ad em', f'display:grid;place-items:center;width:{u(84)};height:{u(84)};border-radius:50%;background:{BLU};font:900 {u(64)}/.9 {SAN};font-style:normal;color:#fff'), (' .gv-t .ad b', 'color:#0B46E0;--k:.9')]
css = ''.join(Z + a + '{' + b + '}' for a, b in rules)
i = s.rindex('</body>'); s = s[:i] + '<style>/* galcat css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('galcat ok')
