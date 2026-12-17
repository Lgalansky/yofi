# Skill preview (Dec 17, user screenshot: "I got pairs tile and this popped over it").
# A combo box (Lucky Box / bigger box / chest, from right picks in a row) could open on the same vote that dealt a
# special tile (Pairs, Joker, Steal, Shield, Photo Duel...), covering it. Now the box waits until the special tile
# and the game it opened (Pairs, raid, duel) have been played or closed and nothing else is open, then opens (same prize, nothing lost).
# Test hook: window.__boxTest(3) opens the 3-in-a-row box now (or once the special tile is gone).
# Usage: python3 build-skill/boxwait.py in.html out.html   (preview: after votetidy.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* boxwait */' in s: sys.exit('boxwait already applied')
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
JS = r'''
/* boxwait: combo boxes wait for a special tile on the Vote screen */
(() => {
  const special = () => !!(document.getElementById('ppTile') || document.getElementById('vfTile') || document.body.classList.contains('pp-tiling'));
  const shown = id => { const e = document.getElementById(id); return !!(e && e.offsetParent !== null && getComputedStyle(e).display !== 'none' && getComputedStyle(e).visibility !== 'hidden'); };
  // also wait while the game the tile opened (Pairs, raid, duel) or any pop is on screen
  const open = () => $('#coach').classList.contains('on') || $('#sheet').classList.contains('on') || shown('pp') || shown('fv') || ($('#raid') && $('#raid').classList.contains('on')) || ($('#flow') && $('#flow').classList.contains('on'));
  const later = f => { const t0 = Date.now(); const iv = setInterval(() => { if (special() || open()) { if (Date.now() - t0 > 10 * 60e3) clearInterval(iv); return; } clearInterval(iv); setTimeout(f, 450); }, 400); };
  const wrap = fn => function () { const args = arguments, self = this; if (!special()) return fn.apply(self, args); later(() => fn.apply(self, args)); };
  miniDrop = wrap(miniDrop); luckyDrop = wrap(luckyDrop);
  window.__boxTest = k => miniDrop(k); // test hook: open a combo box (3, 4, 6 or 10) as if earned now
})();
'''
s = s.replace(a, JS + a)
open(p, 'w').write(s); print('boxwait ok')
