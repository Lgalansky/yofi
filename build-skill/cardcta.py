# Skill preview: jackpot cards put their button under the photo, not on it (user preference).
#  Applies to every jackpot card (Compete and the ⭐ Jackpot Duels sheet), so both stay the same.
#  The photo keeps the category chip, your stars and the prize; the full-width button sits below:
#  green "From $1" (cash) when you can play, navy "Add photo" / "Needs 70" (free) when you can't.
#  Jackpot Duel screen: the ribbon holder's photo shows their stars today (at least 1 per win: taking the ribbon plus each defence) as the same gold "★ 12" chip.
#  Hierarchy (user feedback): the prize is the biggest thing on the photo; the prize sits alone at the bottom so prizes line up; your stars are a small gold "★ 3" chip top-right (user decision A).
# Usage: python3 build-skill/cardcta.py in.html out.html  (run after jpstars.py)
import sys, re
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
n0 = len(re.findall(r'<button class="c3-jp ', s))
s, a = re.subn(r'(<button class="c3-jp \$\{m \? \'on\' : \'off\'\}" data-(?:lgk|jsk)="\$\{k\}">)(<img src="\$\{\w+\}" alt="">)', r'\1<span class="c3-ph">\2', s)
s, b = re.subn(r'</b><em class="\$\{m \? \'\' : \'nav\'\}">(.*?)</em></span></button>', lambda m: '</b></span></span><em class="c3-cta ${m ? \'\' : \'nav\'}">' + m.group(1) + '</em></button>', s)
assert n0 == a == b == 3, (n0, a, b)
# Jackpot Duel screen: the ribbon holder's photo carries their stars, the same gold "★ 12" chip as the cards (user request)
def R(x, y):
    global s
    assert s.count(x) == 1, (x[:60], s.count(x)); s = s.replace(x, y)
R("const me = mine || low, theirs = lgPhoto(near.h, k);", "const me = mine || low, theirs = lgPhoto(near.h, k), hs = Math.max((R0.find(r => r.h === near.h) || {}).n || 0, iHold ? 0 : (H.def || 0) + 1);")
R("<span class=\"pj-ph\"><img src=\"${theirs}\" alt=\"\">${iHold ? '' : `<i class=\"pj-rib\">${CRW}</i>`}</span>", "<span class=\"pj-ph\"><img src=\"${theirs}\" alt=\"\">${iHold ? '' : `<i class=\"pj-rib\">${CRW}</i>`}<i class=\"pj-hs\" aria-label=\"${hs} stars today\">★ ${hs}</i></span>")
CSS = r'''
html body .c3-jp{height:auto!important;display:flex!important;flex-direction:column;gap:8px;background:none!important;box-shadow:none!important;overflow:visible!important;border-radius:0!important}
html body .c3-jp .c3-ph{position:relative;display:block;height:148px;border-radius:18px;overflow:hidden;background:#2D2521;box-shadow:0 8px 16px -10px rgba(0,0,0,.6)}
html body .c3-jp.on .c3-ph{box-shadow:0 0 0 3px #2E9A5C,0 8px 16px -10px rgba(0,0,0,.6)}
html body .c3-jp .c3-pot{bottom:10px}
html body .c3-jp::after{display:none!important}
html body .c3-jp .c3-ph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25),transparent 35%,transparent 45%,rgba(10,30,18,.88))}
html body .c3-jp .c3-ph>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
html body .c3-jp .c3-cta{display:block;width:100%;box-sizing:border-box;padding:9px 0;border-radius:12px;font:900 .9rem 'Nunito Sans',sans-serif;font-style:normal;text-align:center;color:#EBF9F3;background:#2E6B42;box-shadow:0 6px 14px -8px rgba(46,107,66,.8)}
html body .c3-jp .c3-cta.nav{background:#2D4E86;color:#fff;box-shadow:0 6px 14px -8px rgba(45,78,134,.7)}
html body .c3-jp .c3-st{top:8px!important;bottom:auto!important;right:8px!important;left:auto!important;font:900 .78rem/1.3 'Nunito Sans',sans-serif!important;padding:3px 8px!important;box-shadow:none!important;animation:none!important}
html body .c3-jp .c3-st small{display:none!important}
html body .c3-jp .c3-cat{left:7px!important;top:8px!important;padding:3px 7px!important;font-size:.72rem!important}
html body .c3-jp .c3-st{right:7px!important;padding:3px 6px!important;font-size:.74rem!important}
html body .pj-hs{position:absolute;right:6px;top:6px;font:900 .82rem/1.3 'Nunito Sans',sans-serif;font-style:normal;color:#3A2600;background:linear-gradient(180deg,#F3D27A,#E0A82E);padding:3px 8px;border-radius:99px;box-shadow:0 2px 6px rgba(0,0,0,.25)}
html body .js-jps .c3-jp{height:auto!important}
html body .js-jps .c3-jp .c3-ph{height:116px}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('cardcta ok')
