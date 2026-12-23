# Skill preview (Dec 24, user: "I am not sure about these 2. Why do we need them", then "Yes" to the three changes):
#  1. the "Catch up 50 votes" pop-up is gone: tapping a missed day in Your week picks the photo right there, and the tile counts the votes
#  2. the week's prize reads "Free spot in a $5 championship" everywhere
#  3. players keep 12 photos (was 6; a full week needs 7). Saved photos take less space, and a full phone never deletes photos.
# Usage: python3 build-skill/weekcatch.py in.html out.html   (preview: after frontweek.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* weekcatch */' in s: sys.exit('weekcatch already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)

# ---------- 1. missed day, inside Your week ----------
i = s.index("  // a missed day: its photo, then 50 votes\n  function missPop(i)"); j = s.index("  // a day has been filled\n", i)
s = s[:i] + '''  /* weekcatch */ // a missed day: pick its photo inside Your week, then 50 votes fill it
  let CP = null;
  const fitsAll = c => (S.photos || []).filter(p => p.src && p.s && !p.heldBy && !p.card && window.__frcOf(c).includes(p.cat) && !tnUsed('fr', p)).sort((a, b) => b.s.total - a.s.total);
  function catchUp(i) { const w = WK(); if (w.f[i] || w.m[i]) { weekPage(); return; }
    const c = WKT[i], one = ONE[c], L = fitsAll(c), p = L.find(x => x.id === CP) || L[0], add = () => { window.__wkAdd = { i, t: Date.now() }; window.__preCat = window.__frcOf(c)[0]; try { pickPhoto(false); } catch (e) { go('studio'); } };
    const ph = p ? `<div class="wk-pk">${L.map(x => `<button type="button" data-wkp="${x.id}" class="${x === p ? 'on' : ''}" aria-pressed="${x === p}" aria-label="${esc(alName(x))}"><img src="${x.src}" alt=""></button>`).join('')}<button type="button" class="add" data-wkadd aria-label="Add a new photo">+</button></div>` : '';
    weekPage({ i, body: `${ph}<h3 class="tp-h">${p ? `Use <i class="dp-pn">${esc(alName(p))}</i>?` : `Got a ${one} photo?`}</h3><p class="tp-p">${p ? 'Cast' : 'Add it, cast'} ${CATCH} votes and ${WKD[i]} is filled.</p>`,
      cta: p ? 'Use this photo' : `Add a ${one} photo`, go: p ? () => { CP = null; WK().m[i] = { id: p.id, v0: S.votes || 0 }; tnUse('fr', p.id); save(); goVote(); toast(`Cast ${CATCH} votes to fill ${WKD[i]}`); } : add, link: p ? '' : 'Back to my week', onLink: () => weekPage() });
    const d = document.getElementById('dp'); if (!d) return; const ad = d.querySelector('[data-wkadd]'); if (ad) ad.onclick = () => { shut(); setTimeout(add, 280); }; if (p) { const im = d.querySelector('.wk-c.sel .im'); if (im) im.innerHTML = `<img src="${p.src}" alt="">`; } d.querySelectorAll('[data-wkp]').forEach(b => { b.onclick = () => { const x = d.querySelector('.wk-pk').scrollLeft; CP = b.dataset.wkp; catchUp(i); const n = document.querySelector('#dp .wk-pk'); if (n) n.scrollLeft = x; }; }); }
''' + s[j:]
R("else if (k.startsWith('miss:')) missPop(+k.slice(5));", "else if (k.startsWith('miss:')) catchUp(+k.slice(5));")
R("if (inP) { shut(); setTimeout(() => act(k), 280); } else act(k); }, true);",
  "if (inP && k.startsWith('miss:') && document.querySelector('#dp .wk-g')) { const on = b.classList.contains('sel'); if (on) weekPage(); else act(k); const d = document.getElementById('dp'); if (d) d.classList.add('still'); return; } if (inP) { shut(); setTimeout(() => act(k), 280); } else act(k); }, true);")
R("function weekPage() { const w = WK(),", "function weekPage(o) { const w = WK(),")
R("onLink: weekPage }", "onLink: () => weekPage() }", s.count("onLink: weekPage }"))
R("onLink: inn ? weekPage : goVote", "onLink: inn ? () => weekPage() : goVote")
R("const grid = () => { const w = WK(),", "const grid = sel => { const w = WK(),")
R("miss ? 'ms' : 'e'}\" ${!ok && i === t", "miss ? 'ms' + (sel === i ? ' sel' : '') : 'e'}\" ${!ok && i === t")

# ---------- 2. prize wording ----------
R("[7, 'Free $5']", "[7, 'Free spot']")
R("<b>Free $5</b><small>All 7</small>", "<b>Free spot</b><small>All 7</small>")
R("more for a free $5 game`", "more for a free $5 spot`")
a = "big: 'Free $5', line: 'spot in a championship', body: `${grid()}<div class=\"wk-m\">"
R(a, "big: 'Free spot', line: 'in a $5 championship', body: o ? grid(o.i) + o.body : `${grid()}<div class=\"wk-m\">")
R("miss ? 'Missed a day? Tap it to catch up.'", "miss ? 'Missed a day? Tap it, add a photo<br>and cast 50 votes.' : Object.keys(w.m).some(i => !w.f[i]) ? `Keep voting to fill ${WKD[Object.keys(w.m).find(i => !w.f[i])]}.`")
R("cta: w.f[t] ? 'Keep voting' : `Add ${new Date().getHours() < 20 ? 'today’s' : 'tomorrow’s'} photo`, go: w.f[t] ? goVote : () => window.__frPage() }); }",
  "cta: o ? o.cta : w.f[t] ? 'Keep voting' : `Add ${new Date().getHours() < 20 ? 'today’s' : 'tomorrow’s'} photo`, go: o ? o.go : w.f[t] ? goVote : () => window.__frPage(), link: o && o.link, onLink: o && o.onLink }); if (o) { const d = document.getElementById('dp'); if (d) d.classList.add('still'); } }")

# ---------- 3. twelve photos, kept safely ----------
R("MAX_PHOTOS: 6,", "MAX_PHOTOS: 12,")
i = s.index("  try { localStorage.setItem(KEY, JSON.stringify(S)); }\n  catch (e) {\n    try { // trim stored originals"); j = s.index("const cur = () =>", i)
s = s[:i] + '''  try { localStorage.setItem(KEY, svPack(false)); }
  catch (e) { svShrink();
    try { localStorage.setItem(KEY, svPack(true)); }
    catch (e2) { if (!warnedStorage) { warnedStorage = true; toast('Storage is full here, so progress lasts until you close the page.'); } }
  }
}
// a photo that hasn't been improved is stored once, not twice; when the phone is full the "before" pictures are left out, then older photos get smaller. No photo is ever deleted.
function svPack(lean) { return JSON.stringify(Object.assign({}, S, { photos: (S.photos || []).map(p => p.orig && (lean || p.orig === p.src) ? Object.assign({}, p, { orig: undefined }) : p) })); }
let svBusy = false;
async function svShrink() { if (svBusy) return; svBusy = true; let n = 0;
  try { for (const p of S.photos.slice()) { if (p.sm || !p.src || p.src.length < 9e4) continue; const a = p.src, b = p.orig, small = async u => { const r = toURL(toID(await loadImg(u), 640), .8); return r.length < u.length ? r : u; };
    const x = await small(a), y = b && b !== a ? await small(b) : x; if (p.src === a && p.orig === b) { p.src = x; p.orig = y; p.sm = 1; n++; } } } catch (e) {}
  svBusy = false; if (n) save(); }
''' + s[j:]
R("if (raw) S = Object.assign(fresh(), JSON.parse(raw)); }", "if (raw) { S = Object.assign(fresh(), JSON.parse(raw)); (S.photos || []).forEach(p => { if (p.src && !p.orig) p.orig = p.src; }); } }")

# ---------- styles (sizes and colours from the design system) ----------
k = s.index('</head>')
s = s[:k] + '''<style>/* weekcatch */
html body #dp .wk-g{grid-template-columns:repeat(4,minmax(0,1fr))}html body #dp .wk-c.pz b{white-space:nowrap}html body #sheetBody .rmpick+#rmGo{position:sticky;bottom:10px;z-index:3;opacity:1}
#dp.still,#dp.still *{animation:none!important}
html body #dp .wk-c.ms.sel{border:2.5px solid #F4B51E!important;box-shadow:0 0 0 2px #FFF0B8!important}html body #dp .wk-c.ms.sel .im{opacity:1!important}
html body #dp .wk-pk{display:flex;gap:9px;margin:12px -4px 0;padding:4px;overflow-x:auto;scrollbar-width:none}html body #dp .wk-pk::before,html body #dp .wk-pk::after{content:"";margin:auto}
html body #dp .wk-pk button{flex:none;width:62px;height:62px;padding:0;border:3px solid #fff;border-radius:12px;overflow:hidden;background:#fff;box-shadow:0 2px 6px rgba(20,30,70,.25)}html body #dp .wk-pk button.on{border-color:#2A5FDC}html body #dp .wk-pk img{width:100%;height:100%;object-fit:cover;display:block}
html body #dp .wk-pk .add{border:2px dashed #2A5FDC;background:#EAF1FE;box-shadow:none;font:900 28px/1 'Nunito Sans',sans-serif;color:#1C45B5}html body #dp .wk-pk+.tp-h{margin-top:8px!important}
</style>
''' + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('weekcatch ok')
