"""The "Add your photo" pop never pushes a category (Dec 24, 21:54, user: "Remove the category push"). Runs last, after startpop.py.
usage: python3 nopush.py in.html out.html
Same words and pictures everywhere, as in the user's design. A category the player tapped is still remembered and shown on the next screen, where it can be changed."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* nopush */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def cut(a, b, new):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); i = s.index(a); j = s.index(b, i); assert j - i < 900; s = s[:i] + new + s[j:]
cut(", C = P0 ? (P0.i != null", "; pre = null; o.first = o.first || isNewP();", " /* nopush */")
cut("fan: [sd[0], mid, sd[1]].map(", ", body: `<h3 class=\"ay-h\">", "fan: ['travel', 'pets', 'food'].map(x => MWA[x])")
cut('<h3 class="ay-h">${!P0', '${ayWeek()}', '<h3 class="ay-h">Any photo counts.</h3><p class="ay-s">Earn coins every time someone votes for it.</p>')
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nopush ok')
