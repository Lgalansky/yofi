# frcta (Dec 20, user: "Let's rather keep them on the home page as they were and lead with CTA enter daily free roll"):
#  the category tiles are back as they were (original order, no Free Roll ribbon or ring, normal add-photo taps);
#  under the headline a glossy blue "Enter the $100 Daily Free Roll" leads (starts voting, the same path as the old
#  website's "Win $100 free today"), then "Or select a category to compete in." above the grid.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* frcta */' in s: sys.exit('frcta already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
a = s.index("  const CATS = ['Pets', 'Travel', 'Nature', 'Family', 'Garden', 'Kitchen', 'Home'], c = CATS")
b = s.index("/* catpick */", a) + len("/* catpick */")
s = s[:a] + """  /* frcta */ const g = document.querySelector('#landing .ca-grid'), sub = document.querySelector('#landing .ca-sub'); if (!g || !sub) return;
  sub.dataset.frt = 1; sub.textContent = 'Or select a category to compete in.';
  const go = document.createElement('button'); go.type = 'button'; go.className = 'frc-go'; go.innerHTML = '🏆 Enter the $100 Daily Free Roll';
  go.onclick = () => { try { if (window.__frFunnel) window.__frFunnel(true); else if (window.__fvEarn) window.__fvEarn(); } catch (e) {} };
  sub.before(go);""" + s[b:]
R("#landing .ca-sub b{color:#14213D}", """#landing .ca-sub b{color:#14213D}
#landing .frc-go{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;min-height:58px;margin:14px 0 18px;padding:0 16px;border:0;border-radius:999px;cursor:pointer;background:linear-gradient(#4c86f5,#2a5fdc 55%,#1c45b5);color:#fff;font:900 20px/1.1 Fraunces,serif;text-shadow:0 2px 0 rgba(18,50,137,.55);box-shadow:inset 0 2px 0 rgba(255,255,255,.35),0 5px 0 #123289,0 12px 18px -8px rgba(18,50,137,.5);transition:transform .12s}
#landing .frc-go:active{transform:translateY(3px)}
#landing .frc-go + .ca-sub{margin-top:0}
html body #landing #fvEarn{display:none!important}""")
open(p, 'w', encoding='utf-8').write(s); print('frcta ok')
