# Skill preview (Dec 18, user: "Progress bar should not be to 100, rather 70 as it's the goal. It looks too small an
# improvement").
# The Improve goal bar used only the last 10 points before the goal (60-70 for Gold), so a photo at 57 showed an empty
# bar and +4 looked like a sliver. Now the bar runs from the start of the level to its goal: 40 to 70 for Gold
# (57 = 57% full, improve to 61 = 70%), 70 to 80 for Diamond, 80 to 90 for Elite. The green stripe shows the jump.
# Usage: python3 build-skill/improvebar.py in.html out.html   (preview: after raidempty.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
a = "w0 = goal ? Math.max(4, Math.min(100, (v - (goal - 10)) * 10)) : 100, w1 = goal ? Math.max(w0, Math.min(100, (to - (goal - 10)) * 10)) : 100;"
b = "lo = goal === 70 ? 40 : goal - 10, w0 = goal ? Math.max(4, Math.min(100, (v - lo) / (goal - lo) * 100)) : 100, w1 = goal ? Math.max(w0, Math.min(100, (to - lo) / (goal - lo) * 100)) : 100; /* improvebar */"
assert s.count(a) == 1, s.count(a)
s = s.replace(a, b)
open(p, 'w').write(s); print('improvebar ok')
