# Skill preview: first run in 3 steps (user chose option A).
#  1. No age screen. Everyone gets the cream "Fall Fair" look (the dark 18–24 look is no longer chosen by age);
#     the interests screen is skipped too.
#  2. Landing: "Your photos could win real cash · Get your first photo scored free", one navy "📷 Choose your photo",
#     then "or try one of ours" with three sample photos (tap one to use it). No category tiles.
#  3. Name + category on one sheet: the name box and a category chip, "🐾 Looks like Pets · change" when we can guess
#     (a sample photo, or your last category), otherwise a one-tap row "What's in it?". "Score my photo".
#     The later "Pick your photo's category" screen no longer appears (the category is already set).
#  4. Sign-up has one required tick box: "I'm 18 or over" (cash games are 18+).
# Usage: python3 build-skill/onboard.py in.html out.html  (run after shortcoins.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R('<p class="err" id="suErr"></p>', '<label class="su18"><input type="checkbox" id="su18"><span>I’m 18 or over</span></label><p class="err" id="suErr"></p>')
R("if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(em)) { $('#suErr').textContent = 'Enter an email like name@example.com.'; return; }",
  "if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(em)) { $('#suErr').textContent = 'Enter an email like name@example.com.'; return; }\n    if ($('#su18') && !$('#su18').checked) { $('#suErr').textContent = 'Please confirm you’re 18 or over.'; return; }")
JS = r'''
// ---- first run in 3 steps ----
(() => {
  // 1. no age or interests screens
  if (!S.ageBr) S.ageBr = '25 to 34'; if (!S.likes) S.likes = []; if (!S.obDone) { S.obDone = 1; S.age18 = 1; S.adult = 1; } save(); try { setLook(); } catch (e) {}
  window.yWL = function () { const f = document.getElementById('file'); if (f) f.click(); };
  // 2. landing: one button and three sample photos
  try { const g = document.querySelector('#landing .ca-grid'); if (g) { const tiles = [...g.querySelectorAll('.ca-t')].map(t => ({ k: ((t.getAttribute('onclick') || '').match(/__preCat='(\w+)'/) || [])[1], src: (t.querySelector('img') || {}).src, nm: ((t.querySelector('span') || {}).textContent || '').replace('›', '').trim() })).filter(t => t.k && t.src);
      const pick = ['Pets', 'Baking', 'Family'].map(n => tiles.find(t => t.nm === n)).filter(Boolean), smp = (pick.length >= 3 ? pick : tiles).slice(0, 3);
      // use the app's upright sample photos (the tiles are wide crops, which would open the crop step)
      try { smp.forEach(t => { const pool = BATTLE_POOL[t.k], x = SEED.find(z => z.src && z.cat === pool && !smp.some(o => o.src === z.src)); if (x) t.src = x.src; }); } catch (e) {}
      const sub = document.querySelector('#landing .ca-sub'); if (sub) sub.textContent = 'Get your first photo scored free.';
      g.outerHTML = `<button class="btn block ob-go" id="obPick">📷 Choose your photo</button><p class="ob-or">or try one of ours</p><div class="ob-smp">${smp.map(t => `<button class="ob-s" data-k="${t.k}" aria-label="Try our ${t.nm.toLowerCase()} photo"><img src="${t.src}" alt=""><span>${t.nm}</span></button>`).join('')}</div>`;
      document.querySelectorAll('#landing .ca-tap, #landing .ca-any, #landing .ca-free').forEach(x => x.remove());
      $('#obPick').onclick = () => { window.__preCat = null; yWL(); };
      document.querySelectorAll('#landing .ob-s').forEach(b => b.onclick = async () => { try { const im = b.querySelector('img'), blob = await (await fetch(im.src)).blob(), file = new File([blob], 'sample.jpg', { type: blob.type || 'image/jpeg' });
        window.__preCat = b.dataset.k; window.__obSample = 1; const dt = new DataTransfer(); dt.items.add(file); const f = document.getElementById('file'); f.files = dt.files; f.dispatchEvent(new Event('change', { bubbles: true })); } catch (e) { yWL(); } }); } } catch (e) {}
  // Before and after: the status line in plain words ("Milo becomes 🥇 Gold · earns 4 coins a vote")
  const _rv = renderVariants; renderVariants = function () { const r = _rv.apply(this, arguments);
    try { const p = EN.p, vs = EN.variants || []; if (!p || !vs.length) return r; const top = vs.reduce((a, b) => b.s.total > a.s.total ? b : a), TI = { Gold: '🥇', Diamond: '💎', Platinum: '🏆' };
      const t0 = galTier(p.s.total), t1 = galTier(top.s.total), nm = esc(alName(p)), rate = v => GAL.BASE * galMult(v);
      const line = t1 && t1 !== t0 ? `This makes ${nm} ${TI[t1]} <b>${t1}</b> · ${rate(top.s.total)} coins a vote` : t0 ? `${nm} is ${TI[t0]} <b>${t0}</b> · ${rate(p.s.total)} coins a vote` : `${nm} isn’t ranked yet · <b>70</b> for 🥇 Gold`;
      const el = [...document.querySelectorAll('#flowBody *')].find(x => x.children.length < 6 && /photos earn you|earns you \d/.test(x.textContent || '') && x.getBoundingClientRect().height < 80); if (el) el.innerHTML = line; } catch (e) {}
    return r; };
  // 3. name + category on one sheet
  const CK = () => GAL.PATH.filter(k => k !== 'any'), cn = k => galNm(k), ic = k => (typeof LG_IC === 'object' && LG_IC[k]) || '📷';
  window.upAskName = src => new Promise(done => { let cat = window.__preCat || S.lastCat || null, typed = false;
    const sug = k => ((AL_NAMES[k] || AL_NAMES.pets || ['Photo'])[S.photos.length % 6] || 'Photo');
    const chips = () => `<div class="oc-row" role="group" aria-label="Category">${CK().map(k => `<button class="oc ${k === cat ? 'on' : ''}" data-oc="${k}">${ic(k)} ${cn(k)}</button>`).join('')}</div>`;
    const catUI = open => cat && !open ? `<button class="oc-g" id="ocChg">${ic(cat)} Looks like <b>${cn(cat)}</b> · <u>change</u></button>` : `<p class="oc-q">What’s in it?</p>${chips()}`;
    openSheet(`<div class="nm-ask ob-nm"><h2>Name your photo</h2><p class="sub">It shows on its card and when voters pick it.</p><img class="nm-ph" src="${src}" alt=""><input id="upNm" maxlength="16" value="${esc(sug(cat || 'pets'))}" aria-label="Photo name"><div id="ocBox">${catUI(false)}</div><button class="btn block" id="upNmGo" ${cat ? '' : 'disabled'}>Score my photo</button></div>`);
    const wire = () => { const c = $('#ocChg'); if (c) c.onclick = () => { $('#ocBox').innerHTML = catUI(true); wire(); };
      document.querySelectorAll('#sheetBody [data-oc]').forEach(b => b.onclick = () => { cat = b.dataset.oc; if (!typed) $('#upNm').value = sug(cat); $('#ocBox').innerHTML = catUI(false); $('#upNmGo').disabled = false; wire(); }); };
    wire(); $('#upNm').oninput = () => { typed = true; };
    const fin = () => { if (!cat) return; const v = ($('#upNm').value || '').trim(); window.__preCat = cat; S.lastCat = cat; save(); closeSheet(); setTimeout(() => done(v || sug(cat)), 250); };
    $('#upNmGo').onclick = fin; $('#upNm').onkeydown = e => { if (e.key === 'Enter') fin(); }; });
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]
CSS = r'''
html body #ageGate{display:none!important}
html body #landing .ob-go{display:flex;align-items:center;justify-content:center;gap:8px;margin:14px 0 6px;min-height:56px;border-radius:999px!important;background:#2D4E86!important;color:#fff!important;font:800 1.1rem "Nunito Sans",sans-serif!important;box-shadow:0 8px 18px -8px rgba(45,78,134,.6)}
html body #landing .ob-or{margin:10px 0 8px;text-align:center;font:700 .9rem "Nunito Sans",sans-serif;color:#6B5B4B}
html body #landing .ob-smp{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:0 0 18px}
html body #landing .ob-s{position:relative;padding:0;border:0;border-radius:16px;overflow:hidden;aspect-ratio:3/4;background:#EFE6D6;box-shadow:0 0 0 2px #E0B860,0 6px 14px -8px rgba(0,0,0,.4);cursor:pointer}
html body #landing .ob-s img{width:100%;height:100%;object-fit:cover;display:block}html body #landing .ob-s span{position:absolute;left:6px;bottom:6px;padding:2px 9px;border-radius:999px;background:rgba(255,255,255,.92);font:800 .74rem "Nunito Sans",sans-serif;color:#2D2521}
html body #sheetBody .ob-nm .oc-g{display:block;margin:10px auto 12px;padding:8px 14px;border:0;border-radius:999px;background:#EEF2FA;box-shadow:inset 0 0 0 1.5px #8FB6EE;font:700 .92rem "Nunito Sans",sans-serif;color:#24406F;cursor:pointer}html body #sheetBody .ob-nm .oc-g u{color:#2D4E86}
html body #sheetBody .ob-nm .oc-q{margin:12px 0 6px;text-align:center;font:800 .8rem "Nunito Sans",sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#6B5B4B}
html body #sheetBody .ob-nm .oc-row{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;margin:0 0 12px}html body #sheetBody .ob-nm .oc{padding:7px 12px;border:0;border-radius:999px;background:#FFFDF9;box-shadow:inset 0 0 0 1.5px #E2D5BE;font:800 .86rem "Nunito Sans",sans-serif;color:#2D2521;cursor:pointer}
html body #sheetBody .ob-nm .oc.on{background:#EEF2FA;box-shadow:inset 0 0 0 2px #2D4E86;color:#24406F}html body #sheetBody .ob-nm #upNmGo[disabled]{opacity:.45}
html body #sheetBody .su18{display:flex;align-items:center;gap:10px;margin:10px 2px 4px;font:700 .95rem "Nunito Sans",sans-serif;color:#2D2521;cursor:pointer}html body #sheetBody .su18 input{width:22px;height:22px;accent-color:#2D4E86}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('onboard ok')
