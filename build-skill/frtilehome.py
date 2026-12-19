# frtilehome (Dec 19, user, on the category home "Your photos could win real cash": "I don't mind it ... maybe you can
#  incorporate the free roll on one of these categories"):
#  - The category home stays the home (the app no longer swaps its grid for "Choose your photo" + samples, and the
#    headline is not rewritten while the grid is there).
#  - Today's Free Roll category tile moves to the front with a gold "$100 Free Roll" ribbon and gold ring; the
#    subline says "Today's $100 Free Roll is <Category>. Add a photo to enter." Tapping it adds a photo in that category
#    and enters it in today's Free Roll (window.__frWant = 1). Other tiles work as before.
#  - Same daily rotation as the Free Roll (Pets, Travel, Nature, Family, Garden, Kitchen, Home). Nature = the Seasons
#    tile, Kitchen = Baking. On Travel days the Seasons tile becomes Travel (key travel, the cove demo photo once loaded).
#  - Runs from a small script right after the home markup, so it works before (and without) the rest of the app.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* frtilehome */' in s: sys.exit('frtilehome already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)

R("  try { const g = document.querySelector('#landing .ca-grid'); if (g) {",
  "  try { const g = document.querySelector('#landing .ca-grid'); if (g && !window.__caKeep) {")
R("const h = l.querySelector('h1'); if (h && !h.dataset.oc) {",
  "const h = l.querySelector('h1'); if (h && !h.dataset.oc && !l.querySelector('.ca-grid')) {")

anchor = '        <p class="ca-tap">Tap a category to open your photos</p>'
JS = r"""<style>/* frtilehome */
#landing .ca-t.frt{position:relative;box-shadow:0 0 0 3px #F2B53A,0 10px 22px -10px rgba(160,100,0,.6)!important}
#landing .ca-t .frt-rb{position:absolute;left:6px;right:6px;top:6px;text-align:center;z-index:2;padding:5px 4px 4px;border-radius:10px;background:linear-gradient(#FFE38A,#FFC93C 55%,#F2A818);color:#1A2A5A;font:900 12px/1 'Nunito Sans',sans-serif;box-shadow:inset 0 0 0 1.5px #E8A21A,0 3px 8px rgba(0,0,0,.25);white-space:nowrap}
#landing .ca-sub b{color:#14213D}
</style>
<script>/* frtilehome */
window.__caKeep = 1;
(() => { try {
  const CATS = ['Pets', 'Travel', 'Nature', 'Family', 'Garden', 'Kitchen', 'Home'], c = CATS[Math.floor(Date.now() / 864e5) % CATS.length];
  const KEY = { Pets: 'pets', Travel: 'night', Nature: 'night', Family: 'selfie', Garden: 'fitness', Kitchen: 'food', Home: 'style' };
  const g = document.querySelector('#landing .ca-grid'); if (!g) return;
  const t = [...g.querySelectorAll('.ca-t')].find(b => (b.getAttribute('onclick') || '').includes("'" + KEY[c] + "'")); if (!t) return;
  const nm = c === 'Nature' ? (t.querySelector('span') || {}).textContent : c;
  if (c === 'Travel') { const sp = t.querySelector('span'); if (sp && sp.firstChild) sp.firstChild.textContent = 'Travel';
    const sw = () => { try { const z = (window.__SEED ? window.__SEED() : []).find(q => q.id === 'cove'); if (z && z.src) { t.querySelector('img').src = z.src; return; } } catch (e) {} setTimeout(sw, 500); }; setTimeout(sw, 300); }
  const k = c === 'Travel' ? 'travel' : KEY[c];
  t.setAttribute('onclick', "window.__preCat='" + k + "';window.__frWant=1;yWL()");
  t.classList.add('frt'); t.insertAdjacentHTML('afterbegin', '<span class="frt-rb">$100 Free Roll</span>'); g.prepend(t);
  const sub = document.querySelector('#landing .ca-sub'); if (sub) sub.dataset.frt = 1; if (sub) sub.innerHTML = 'Today’s <b>$100 Free Roll</b> is <b>' + String(nm || c).replace(/[›<>&]/g, '').trim() + '</b>. Add a photo to enter.';
} catch (e) {} })();
</script>
"""
R("setInterval(() => { try { const t = document.querySelector('#landing .ca-sub'); if (t &&", "setInterval(() => { try { const t = document.querySelector('#landing .ca-sub'); if (t && !t.dataset.frt &&")
R(anchor, JS + anchor)
open(p, 'w', encoding='utf-8').write(s)
print('frtilehome ok')
