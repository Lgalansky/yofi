# Skill preview: the shield tip is simpler and uses the Shield art (user feedback: "you win shields by voting").
#  Every place that said "Win shields from ✨ special tiles while you vote" now says "Win shields by voting", with the
#  gold Shield art as its icon instead of the plain 🛡 emoji: the come-back pop, the Shields sheet and the
#  "New shield!" / no-shields lines.
# Usage: python3 build-skill/shieldtip.py in.html out.html  (run after heldslot.py)
import sys, os, base64
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
IMG = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(A, 'shield.jpg'), 'rb').read()).decode()
def R(a, b):
    global s
    assert s.count(a) >= 1, a[:60]; s = s.replace(a, b)
R("'🛡 Win shields from ✨ special tiles while you vote to stop steals.'", "'<i class=\"sh-ti\"></i>Win shields by voting · each one stops a capture'")
R("<p class=\"shs-earn\">Win shields from ✨ special tiles while you vote.</p>", "<p class=\"shs-earn\"><i class=\"sh-ti\"></i>Win shields by voting</p>")
R("'🛡 Your photos are protected. Win more shields from ✨ special tiles.'", "'🛡 Your photos are protected. Win more shields by voting.'")
R("'No shields yet · win them from ✨ special tiles while you vote.'", "'<i class=\"sh-ti\"></i>No shields yet · win them by voting'")
CSS = "\nhtml body .sh-ti{display:inline-block;width:1.6em;height:1.6em;margin-right:6px;vertical-align:-.5em;border-radius:7px;background:url(" + IMG + ") center/cover;box-shadow:0 1px 3px rgba(0,0,0,.25)}\n"
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('shieldtip ok')
