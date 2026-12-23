# Skill preview (Dec 23, user: "Pairs duel is not free, it costs coins"): the Coin Play tiles opened old screens (Pairs: a free solo
#  round; Photo: "25" then "Free"; Judge: straight into the game). Each now shows its real price and opens the same entry page as Games.
# Usage: python3 build-skill/coinplayfix.py in.html out.html   (preview: after duelalign.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* coinplayfix */' in s: sys.exit('coinplayfix already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
R("<b>Photo Duel</b><em class=\"gold\">${C}${CP_COIN}</em>", "<b>Photo Duel</b><em class=\"gold\">${C}${CC_COIN}</em>", 2)
R("${ppDone ? `${C}${CP_COIN}` : 'Free today'}", "${C}${CP_COIN}", 2)
R("${window.__ppDone && window.__ppDone() ? `${C}${CP_COIN}` : 'Free today'}", "${C}${CP_COIN}")
i = s.index("    cph: () => { const cp = fighters()[0]"); j = s.index("    coins: () => { S.gxMode = 'coin'", i)
s = s[:i] + """    /* coinplayfix */ cph: () => { window.__dxCur = 'gems'; ACT.h2h(); }, cpp: () => { window.__dxCur = 'gems'; window.__ppDuel(); }, cqs: () => { window.__dxCur = 'gems'; ACT.qs(); },
""" + s[j:]
i = s.index("    cqs: () => { const g = Math.floor"); j = s.index("sprPractice(); } };", i); s = s[:i] + "    };" + s[j + len("sprPractice(); } };"):]
R("<b>Pairs Duel · daily</b>", "<b>Pairs · daily</b>")
open(p, 'w', encoding='utf-8').write(s)
