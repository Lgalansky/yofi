# Skill preview: Improve button says what this touch-up gets you (Dec 16).
#  - "Improve my score | 🪙 90" becomes "Improve to 66 | 🪙 90" (the projected score after the selected touch-up),
#    with the number in its level colour circle. Honest: it never promises Gold unless this tap reaches 70.
# Usage: python3 build-skill/improvecta.py in.html out.html   (preview: after levels.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* improvecta */' in s: sys.exit('improvecta already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
R("<span>Improve my score</span><em><i class=\"im3-coin\"></i>${price}</em>",
  "<span>Improve to <i class=\"im3-tgt ${im3Tc(to)}\">${to}</i></span><em><i class=\"im3-coin\"></i>${price}</em>")
i = s.rfind('</style>'); s = s[:i] + r'''
/* improvecta */
html body .im3 .im3-go span{display:inline-flex;align-items:center;gap:8px}
html body .im3 .im3-tgt{display:inline-grid;place-items:center;width:40px;height:40px;border-radius:50%;font:900 1.05rem 'Nunito Sans',sans-serif;font-style:normal;color:#14213D;box-shadow:0 0 0 2.5px #fff,0 2px 5px rgba(0,0,0,.25);background:radial-gradient(circle at 35% 30%,#fff,#D9DEE8 55%,#AEB6C6)}
html body .im3 .im3-tgt.gold{background:radial-gradient(circle at 35% 30%,#FFE27A,#F2C14E 60%,#E0A82E)}
html body .im3 .im3-tgt.dia{background:radial-gradient(circle at 35% 30%,#E8F4FF,#9FD0FF 60%,#5BA6F0)}
html body .im3 .im3-tgt.plat{background:radial-gradient(circle at 35% 30%,#fff,#E6E0F5 55%,#B9AEDB)}
''' + s[i:]
open(p, 'w').write(s); print('improvecta ok')
