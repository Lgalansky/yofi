# Skill preview: the medal next to "Goal 90" on the Improve screen is bigger (user feedback: icon too small).
# Usage: python3 build-skill/goalicon.py in.html out.html  (run after tileart.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("${nb ? `Goal <b>${nb}</b> ${({ 70: '🥇', 80: '💎', 90: '🏆' })[nb]}` : '🏆 Platinum'}",
  "${nb ? `Goal <b>${nb}</b> <span class=\"im2-gic\">${({ 70: '🥇', 80: '💎', 90: '🏆' })[nb]}</span>` : '<span class=\"im2-gic\">🏆</span> Platinum'}")
i = s.rfind('</style>'); s = s[:i] + "html body .im2-goal .im2-gic{display:inline-block;font-size:1.75em;line-height:1;vertical-align:-.22em;margin-left:2px}\n" + s[i:]
open(p, 'w').write(s); print('goalicon ok')
