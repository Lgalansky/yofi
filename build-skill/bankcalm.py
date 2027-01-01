# bankcalm (Jan 2 2027, 08:20, Larry, screenshot of "Legs grabbed / back in 4h / Win back": "Why is bottom banner saying win back. We have the duel and the grab icon now to highlight these"). Runs after grabyou.py.
#  The Photo Bank bar on Vote only talks about earning. A grabbed photo is told by the red 1 on the raccoon icon and the "While you were away" pop. Nothing left to earn: "Add a photo / It fills your jar".
#  The Photo Bank panel says "At 80: 15 coins per vote" next to the 80 medal, not "Diamond earns 15".
#  usage: python3 bankcalm.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
a = s.index("const RD = S.raided; if (RD") if "const RD = S.raided; if (RD" in s else s.index("const RD = S.raided;"); z = s.index("/* jarnudge */", a); assert z - a < 2600 and "k: 'cap'" in s[a:z] and "k: 'raid'" in s[a:z]
s = s[:a] + "/* bankcalm */ if (held && !n) return { k: 'add', cls: 'rose', fan: [{ add: 1 }], t: 'Add a photo', s: 'It fills your jar', go: 'Add', gc: 'navy', act: () => { if (window.__addAny) window.__addAny(); } };\n      " + s[z:]
b = "fan = earners.slice(0, held ? 3 : 4)"; assert s.count(b) == 1; s = s.replace(b, "fan = earners.slice(0, 4)")
b = "${esc(bn)} earns ${GAL.BASE * galMult(nx)} coins per vote</small>"; assert s.count(b) == 1; s = s.replace(b, "At ${nx}: ${GAL.BASE * galMult(nx)} coins per vote</small>")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('bankcalm ok')
