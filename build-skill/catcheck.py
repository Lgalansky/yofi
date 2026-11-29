# Skill preview: a photo can't go into the wrong category (user request).
#  The check starts as soon as the photo is uploaded (the name sheet opens, "🔍 Checking your photo…"): with no category
#  chosen yet, the best match is picked ("Looks like Pets · change"); with a wrong one, a suggestion shows under the
#  category: "This looks like 🧁 Kitchen · not 🐾 Pets" + navy "Switch to Kitchen" (user request).
#  As a backstop, on "Score my photo" the photo is checked by Claude (the artifact's `sample` capability with images: the page
#  must be published with capabilities {sample: {images: true}}). Claude lists every category the photo fits
#  (a dog in a garden can fit Pets and Garden). If the chosen category isn't one of them, the upload is blocked:
#  "This looks like 🧁 Kitchen" · "Grilled food on a platter · not 🐾 Pets", navy "Put it in Kitchen", link
#  "Choose another photo". While it checks, the button reads "Checking your photo…".
#  If the check can't run (Claude not allowed by the viewer, unavailable, an error), the photo goes through:
#  a broken check never blocks a player. The first check asks the viewer to allow Claude for this page.
#  While the warning shows, the category chip is hidden; the chip now reads "🐾 Pets · change" (it said "Looks like Pets"
#  but never looked at the photo).
#  Test hook: window.__catTest(name) can stand in for Claude.
# Usage: python3 build-skill/catcheck.py in.html out.html  (run after catfix.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
JS = r'''
// ---- category check: Claude looks at the photo before it goes into a category ----
(() => {
  const DESC = { Pets: 'pets and animals people keep (dogs, cats, etc.)', Family: 'people: family, kids, friends, portraits', Travel: 'trips and places: beaches, cities, landmarks, holidays, sports outdoors',
    Nature: 'landscapes, sky, sunsets, forests, wild animals, seasons', Garden: 'gardens, flowers, plants, orchards, lawns', Kitchen: 'food and drink, baking, cooking, table settings', Home: 'homes: rooms, interiors, decor, houses, pools' };
  let SMP = null, OK = new Set();
  try { if (window.claude && claude.use) claude.use('sample').then(f => { SMP = f; }).catch(() => {}); } catch (e) {}
  const toBlob = async src => (await fetch(src)).blob();
  const MEMO = new Map(), judge = (src, names) => { if (!MEMO.has(src)) MEMO.set(src, judge0(src, names).catch(() => null)); return MEMO.get(src); };
  async function judge0(src, names) {
    if (window.__catTest) return window.__catTest(src, names);
    if (!SMP) return null;
    const caps = await SMP.limits().catch(() => null); if (!caps || !caps.images) return null;
    const list = names.map(n => `- ${n}: ${DESC[n] || n}`).join('\n');
    return SMP.json(`A player is entering this photo in a photo contest. The categories are:\n${list}\n\nWhich categories does the photo clearly fit? A photo may fit more than one (a dog in a garden fits Pets and Garden). Reply with only JSON like {"fits": ["Pets"], "best": "Pets", "what": "a dog on a beach"} where "what" is 3 to 6 plain words describing the photo.`,
      { images: [await toBlob(src)], modelTier: 'quick' });
  }
  // scan as soon as the photo is uploaded (the name sheet opens) and suggest the right category there
  const kOf0 = n => GAL.PATH.find(k => galNm(k) === n), ic0 = n => (typeof LG_IC === 'object' && LG_IC[kOf0(n)]) || '📷';
  const curName = sh => { const on = sh.querySelector('.oc.on'), chg = sh.querySelector('#ocChg b'); return on ? galNm(on.dataset.oc) : chg ? chg.textContent.trim() : null; };
  const pickCat = (sh, n) => { const k = kOf0(n); if (!k) return; const c = sh.querySelector('#ocChg'); if (c && !sh.querySelector(`.oc[data-oc="${k}"]`)) c.click();
    setTimeout(() => { const b = sh.querySelector(`.oc[data-oc="${k}"]`); if (b) b.click(); setTimeout(() => { const g = sh.querySelector('#ocChg'); if (g && !g.dataset.ll) { g.dataset.ll = 1; g.innerHTML = g.innerHTML.replace('<b>', 'Looks like <b>'); } }, 40); }, 40); };
  const suggest = (sh, r) => { const names = GAL.PATH.filter(k => k !== 'any').map(k => galNm(k)), fits = r && Array.isArray(r.fits) ? r.fits.map(String).filter(n => names.includes(n)) : [];
    const best = r && names.includes(String(r.best)) ? String(r.best) : fits[0]; sh.querySelector('.cc-scan')?.remove(); sh.querySelector('.cc-sug')?.remove(); if (!best) return;
    const name = curName(sh); if (!name) { pickCat(sh, best); return; } if (fits.includes(name)) return;
    const what = String(r.what || '').slice(0, 60), box = document.createElement('div'); box.className = 'cc-box cc-sug';
    box.innerHTML = `<b class="cc-h">This looks like ${ic0(best)} ${esc(best)}</b><p class="cc-p">${what ? esc(what.charAt(0).toUpperCase() + what.slice(1)) + ' · ' : ''}not ${ic0(name)} ${esc(name)}</p><button class="btn cc-sw" id="ccSw">Switch to ${esc(best)}</button>`;
    const ob = sh.querySelector('#ocBox'); (ob || sh.querySelector('#upNmGo')).insertAdjacentElement(ob ? 'afterend' : 'beforebegin', box);
    box.querySelector('#ccSw').onclick = () => { box.remove(); pickCat(sh, best); }; };
  setInterval(() => { const sh = document.querySelector('#sheet.on .nm-ask'), img = sh && sh.querySelector('.nm-ph'); if (!img || sh.dataset.scan === img.src.slice(-80)) return;
    sh.dataset.scan = img.src.slice(-80); const names = GAL.PATH.filter(k => k !== 'any').map(k => galNm(k));
    if (window.__catTest || SMP) { const ob = sh.querySelector('#ocBox'); if (ob) ob.insertAdjacentHTML('afterend', '<p class="cc-scan">🔍 Checking your photo…</p>'); }
    judge(img.src, names).then(r => { if (document.querySelector('#sheet.on .nm-ask') !== sh) return; if (!r) { sh.querySelector('.cc-scan')?.remove(); return; } suggest(sh, r);
      // re-check whenever the player changes the category by hand
      if (!sh.dataset.watch) { sh.dataset.watch = 1; sh.addEventListener('click', ev => { if (ev.target.closest('.oc')) setTimeout(() => { if (!sh.querySelector('#ccFix')) suggest(sh, r); }, 80); }); } }); }, 400);
  document.addEventListener('click', async e => {
    const go = e.target.closest && e.target.closest('#upNmGo'); if (!go || go.disabled) return;
    const sh = document.querySelector('#sheet.on .nm-ask'); if (!sh) return;
    const img = sh.querySelector('.nm-ph'), on = sh.querySelector('.oc.on'), chg = sh.querySelector('#ocChg b');
    const key = on ? on.dataset.oc : null, name = on ? galNm(key) : chg ? chg.textContent.trim() : null; if (!img || !name) return;
    const tag = img.src.length + ':' + img.src.slice(-60) + ':' + name; if (OK.has(tag)) return;   // already passed: let the click through
    e.preventDefault(); e.stopImmediatePropagation();
    const names = GAL.PATH.filter(k => k !== 'any').map(k => galNm(k)), label = go.textContent;
    go.disabled = true; go.textContent = 'Checking your photo…';
    let r = null; try { r = await judge(img.src, names); } catch (err) { r = null; }
    go.disabled = false; go.textContent = label;
    const fits = r && Array.isArray(r.fits) ? r.fits.map(String) : null;
    if (!fits || !fits.length || fits.includes(name)) { OK.add(tag); go.click(); return; }
    const best = names.includes(String(r.best)) ? String(r.best) : fits.find(f => names.includes(f)); if (!best) { OK.add(tag); go.click(); return; }
    const kOf = n => GAL.PATH.find(k => galNm(k) === n), ic = n => (typeof LG_IC === 'object' && LG_IC[kOf(n)]) || '📷';
    const what = String(r.what || '').slice(0, 60);
    let box = sh.querySelector('.cc-box'); if (!box) { box = document.createElement('div'); box.className = 'cc-box'; go.before(box); }
    box.innerHTML = `<b class="cc-h">This looks like ${ic(best)} ${esc(best)}</b><p class="cc-p">${what ? esc(what.charAt(0).toUpperCase() + what.slice(1)) + ' · ' : ''}not ${ic(name)} ${esc(name)}</p>`;
    sh.querySelector('.cc-sug')?.remove(); go.style.display = 'none'; const ob = sh.querySelector('#ocBox'); if (ob) ob.style.display = 'none';
    let fix = sh.querySelector('#ccFix'); if (!fix) { box.insertAdjacentHTML('afterend', `<button class="btn block cc-fix" id="ccFix">Put it in ${esc(best)}</button><div style="text-align:center"><button class="link" id="ccNew">Choose another photo</button></div>`); fix = sh.querySelector('#ccFix'); }
    fix.onclick = () => { const k = kOf(best); const ob2 = sh.querySelector('#ocBox'); if (ob2) ob2.style.display = ''; const chip = sh.querySelector(`.oc[data-oc="${k}"]`);
      if (!chip) { const c = sh.querySelector('#ocChg'); if (c) c.click(); }
      setTimeout(() => { const c2 = sh.querySelector(`.oc[data-oc="${k}"]`); if (c2) c2.click();
        OK.add(img.src.length + ':' + img.src.slice(-60) + ':' + best);
        box.remove(); sh.querySelector('#ccFix')?.remove(); sh.querySelector('#ccNew')?.parentElement.remove(); const g = sh.querySelector('#upNmGo'); if (g) { g.style.display = ''; g.click(); } }, 60); };
    sh.querySelector('#ccNew').onclick = () => { try { closeSheet(); } catch (err) {} setTimeout(() => { try { yWL(); } catch (err) {} }, 250); };
  }, true);
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
s = s.replace(a, JS + a)
# the chip only repeats the chosen category (it never looked at the photo), so it no longer says "Looks like"
b = "${ic(cat)} Looks like <b>${cn(cat)}</b> · <u>change</u>"
assert s.count(b) == 1
s = s.replace(b, "${ic(cat)} <b>${cn(cat)}</b> · <u>change</u>")
CSS = r'''
html body .cc-box{margin:12px 0 10px;padding:12px 14px;border-radius:14px;background:#FFF3E6;box-shadow:inset 0 0 0 1.5px #E8B98A;text-align:center}
html body .cc-h{display:block;font:800 1.15rem Fraunces,serif;color:#1F2A44}
html body .cc-p{margin:4px 0 0;font:700 .92rem 'Nunito Sans',sans-serif;color:#5A4B3D}
html body .cc-scan{margin:8px 0 0;text-align:center;font:700 .85rem 'Nunito Sans',sans-serif;color:#7A6650;animation:ccBlink 1.2s ease-in-out infinite}
@keyframes ccBlink{50%{opacity:.45}}
html body .cc-sug{margin:10px 0 12px}
html body .cc-sw{margin-top:10px;padding:8px 18px!important;min-height:0!important;border-radius:12px!important;background:#2D4E86!important;color:#fff!important;font:800 .92rem 'Nunito Sans',sans-serif!important}
html body .cc-fix{background:#2D4E86!important;color:#fff!important;font-family:'Nunito Sans',sans-serif!important}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('catcheck ok')
