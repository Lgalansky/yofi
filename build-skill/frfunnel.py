# frfunnel (Dec 19, user: the Daily Free Roll page "could manage all this", plus "an option under upload photo: use a
# Yofi demo photo, to just get started"):
#  - Website "Win $100 free today" (and the hero) starts the opening and opens the Daily Free Roll page on top.
#  - On that page, under "Enter photo for free" there is a link "Use a Yofi demo photo". Either one runs the photo
#    flow (score, improve, live) and enters that photo in today's Free Roll. The demo photo is a sample from today's
#    category (Food: Night market, Pets: Sunset smile, ...). ✕ goes back to voting.
#  - The five opening votes count toward today's 50. Update (user: "don't repeat the page"): after them the normal gift
#    pop shows; the Free Roll page is not opened a second time.
#  - The small Free Roll pop now only shows for links ending #freeroll.
# Runs after homesite.py, frrules.py and onboardcopy.py.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* frfunnel */' in s: sys.exit('frfunnel already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b, 1)
R("window.__frlTest = () => vfTile('frl');", "window.__frlTest = () => vfTile('frl'); window.__SEED = () => (typeof SEED !== 'undefined' ? SEED : []);")
R("window.__frFit = () => FRC[cat()] || [];", "window.__frFit = () => FRC[cat()] || []; window.__frCat = cat;")
R("  function start() { picks = [];", "  window.__fvPick = () => pickFile(); window.__fvClose = () => close(true); window.__fvRoot = () => root;\n  window.__fvDemo = async (src, cat, nm) => { const im = new Image(); im.src = src; await im.decode().catch(() => {}); fromImg(im, cat, nm); };\n  function start() { picks = [];")
R("S.photos.unshift(P); S.cur = P.id; S.lastCat", "S.photos.unshift(P); if (window.__frWant) { S.frEntry = { d: new Date().toDateString(), id: P.id }; window.__frWant = 0; setTimeout(() => { try { toast('📸 Entered in today’s $100 Free Roll'); } catch (e) {} }, 2500); } S.cur = P.id; S.lastCat")
R("b.onclick = e => { e.preventDefault(); if (window.__frWelcome) window.__frWelcome(); }; } catch (e) {} }, 300);",
  "b.onclick = e => { e.preventDefault(); if (window.__frFunnel) window.__frFunnel(true); else if (window.__frWelcome) window.__frWelcome(); }; } catch (e) {} }, 300);")
R("S.fvV = Math.min(GOAL, (S.fvV || 0) + 1); S.gems = (S.gems || 0) + PER; save();", "S.fvV = Math.min(GOAL, (S.fvV || 0) + 1); S.votes = (S.votes || 0) + 1; S.gems = (S.gems || 0) + PER; save();")  # opening votes count toward today's 50
JS = r"""<script>/* frfunnel */
(() => {
  const DEMO = { Landscapes: ['cove', 'travel'], Pets: ['goldie', 'pets'], Food: ['feast', 'food'], Travel: ['city', 'travel'], Night: ['city', 'night'], Style: ['disco', 'style'], People: ['hugs', 'portrait'] };
  let lifted = null, afterGift = false;
  const lift = () => { const sh = document.getElementById('sheet'); if (!sh || lifted) return; lifted = { home: sh.parentElement, nx: sh.nextSibling }; document.body.appendChild(sh); sh.classList.add('frf-top'); };
  const drop = () => { const sh = document.getElementById('sheet'); if (!sh || !lifted) return; sh.classList.remove('frf-top'); lifted.home.insertBefore(sh, lifted.nx && lifted.nx.parentNode === lifted.home ? lifted.nx : null); lifted = null; };
  const closeSheet = () => { const x = document.querySelector('#sheet.on [data-shclose]'); if (x) x.click(); else { const sh = document.getElementById('sheet'); if (sh) sh.classList.remove('on'); } };
  const demo = () => { const c = window.__frCat ? window.__frCat() : 'Pets', d = DEMO[c] || DEMO.Pets; let z = null; try { z = (window.__SEED ? window.__SEED() : []).find(q => q.id === d[0]); } catch (e) {} return z ? { src: z.src, cat: d[1], nm: z.title } : null; };
  const dress = () => { const sh = document.getElementById('sheet'); if (!sh || !sh.classList.contains('on') || !lifted) return;
    const go = [...sh.querySelectorAll('button')].find(b => /Enter photo for free/.test(b.textContent)); if (!go) return;
    if (!go.dataset.frf) { go.dataset.frf = 1; go.addEventListener('click', e => { e.preventDefault(); e.stopImmediatePropagation(); window.__frWant = 1; closeSheet(); setTimeout(() => { if (window.__fvPick) window.__fvPick(); }, 250); }, true); }
    const dm = demo(); if (dm && !sh.querySelector('#frfDemo')) { go.insertAdjacentHTML('afterend', '<div class="frf-lk"><button type="button" id="frfDemo">Use a Yofi demo photo</button></div>');
      sh.querySelector('#frfDemo').onclick = () => { window.__frWant = 1; closeSheet(); setTimeout(() => { if (window.__fvDemo) window.__fvDemo(dm.src, dm.cat, dm.nm); }, 250); }; }
    const fg = sh.querySelector('#frpGo'); if (fg) fg.style.display = 'none'; };
  window.__frFunnel = (fromSite) => { try { if (fromSite && window.__fvEarn) window.__fvEarn(); } catch (e) {}
    setTimeout(() => { if (!window.__frPage) return; window.__frPage(); lift(); dress(); setTimeout(dress, 300); }, fromSite ? 450 : 0); };
  // the gift pop's "Try with Milo" becomes "Use a Yofi demo photo" (today's category) and both buttons enter the Free Roll
  setInterval(() => { try { const gp = [...document.querySelectorAll('#fv .fv-pop')].find(x => x.querySelector('#fvMilo') && !x.dataset.frd); if (!gp) return; gp.dataset.frd = 1;
    const m = gp.querySelector('#fvMilo'), a = gp.querySelector('#fvAdd'), dm = demo(); if (m && dm) { m.innerHTML = 'Use a Yofi demo photo'; m.onclick = e => { e.preventDefault(); window.__frWant = 1; window.__fvDemo(dm.src, dm.cat, dm.nm); }; }
    if (a) a.addEventListener('click', () => { window.__frWant = 1; }, true); } catch (e) {} }, 250);
  setInterval(() => { try {
    if (lifted && !document.querySelector('#sheet.on')) { drop(); if (afterGift && !window.__frWant) { afterGift = false; setTimeout(() => { if (window.__fvRoot && window.__fvRoot() && window.__fvClose) window.__fvClose(); }, 200); } }
    dress();
    // after the five opening votes: let the gift show, then hand over to the Free Roll page
    const gp = [...document.querySelectorAll('#fv .fv-pop')].find(x => x.querySelector('#fvAdd') && !x.dataset.frf);
    if (false && gp) { gp.dataset.frf = 1; } /* user: don't repeat the Free Roll page after the opening votes */
  } catch (e) {} }, 250);
})();
</script>
<style>/* frfunnel */
#sheet.frf-top{position:fixed!important;inset:0!important;z-index:2147483600!important}
#sheet .frf-lk{text-align:center;margin:10px 0 2px}
#sheet .frf-lk button{background:none;border:0;padding:4px 8px;font:800 17px 'Nunito Sans',sans-serif;color:#2F6FE4;text-decoration:underline;cursor:pointer}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('frfunnel ok')
