# Skill preview: a photo can't go into the wrong category (user request).
#  On "Score my photo" the photo is checked by Claude (the artifact's `sample` capability with images: the page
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
  async function judge(src, names) {
    if (window.__catTest) return window.__catTest(src, names);
    if (!SMP) return null;
    const caps = await SMP.limits().catch(() => null); if (!caps || !caps.images) return null;
    const list = names.map(n => `- ${n}: ${DESC[n] || n}`).join('\n');
    return SMP.json(`A player is entering this photo in a photo contest. The categories are:\n${list}\n\nWhich categories does the photo clearly fit? A photo may fit more than one (a dog in a garden fits Pets and Garden). Reply with only JSON like {"fits": ["Pets"], "best": "Pets", "what": "a dog on a beach"} where "what" is 3 to 6 plain words describing the photo.`,
      { images: [await toBlob(src)], modelTier: 'quick' });
  }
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
    go.style.display = 'none'; const ob = sh.querySelector('#ocBox'); if (ob) ob.style.display = 'none';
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
html body .cc-fix{background:#2D4E86!important;color:#fff!important;font-family:'Nunito Sans',sans-serif!important}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('catcheck ok')
