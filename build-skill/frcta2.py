# frcta2 (Dec 20, user: "You left off the jackpot duels per category that were there before. The CTA needs to be below the photos"):
#  home order: headline → "Select a category to compete in." → category photos → "Enter the $100 Daily Free Roll"
#  → Today's jackpots (a Jackpot Duel card per category) → How Yofi pays you → the rest.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* frcta2 */' in s: sys.exit('frcta2 already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("sub.dataset.frt = 1; sub.textContent = 'Or select a category to compete in.';",
  "sub.dataset.frt = 1; sub.textContent = 'Select a category to compete in.'; /* frcta2 */")
R("  sub.before(go);",
  "  g.after(go);\n  const keep = () => { try { const w = document.querySelector('#landing .ca-win'); if (w && go.nextElementSibling !== w) go.after(w); } catch (e) {} }; keep(); document.addEventListener('DOMContentLoaded', keep); setInterval(keep, 500);")
R("#landing .frc-go + .ca-sub{margin-top:0}", "#landing .frc-go{margin:18px 0 22px}")
open(p, 'w', encoding='utf-8').write(s); print('frcta2 ok')
