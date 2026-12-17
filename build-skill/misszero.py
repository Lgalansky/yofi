# Skill preview (Dec 17, user: "If you don't get the popular tile you do not receive coins").
# A vote only pays when you picked the crowd's favourite (the photo with more votes): the flat 5 coins every vote
# used to pay is now paid only on a right pick. A miss pays nothing and shows no coin pill.
# (The 5 welcome votes before sign-up still pay 5 each towards the welcome gift.)
# Usage: python3 build-skill/misszero.py in.html out.html   (preview: after votefeel.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
a = "S.gems = (S.gems || 0) + 5; save(); setTimeout(() => { try { gemExplosion(5, { mid: 1, from: c }); } catch (e2) { try { paintGems(); } catch (e3) {} } }, 150);"
b = "/* misszero */ setTimeout(() => { if (!c.classList.contains('win')) return; S.gems = (S.gems || 0) + 5; save(); try { gemExplosion(5, { mid: 1, from: c }); } catch (e2) { try { paintGems(); } catch (e3) {} } }, 150);"
assert s.count(a) == 1, s.count(a)
s = s.replace(a, b)
open(p, 'w').write(s); print('misszero ok')
