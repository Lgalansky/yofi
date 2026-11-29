# Skill preview: jackpot cards put their button under the photo, not on it (user preference).
#  Applies to every jackpot card (Compete and the ⭐ Jackpot Duels sheet), so both stay the same.
#  The photo keeps the category chip, your stars and the prize; the full-width button sits below:
#  green "From $1" (cash) when you can play, navy "Add photo" / "Needs 70" (free) when you can't.
#  Hierarchy (user feedback): the prize is the biggest thing on the photo; your stars sit just above it as a small gold tag, so prizes line up across cards.
# Usage: python3 build-skill/cardcta.py in.html out.html  (run after jpstars.py)
import sys, re
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
n0 = len(re.findall(r'<button class="c3-jp ', s))
s, a = re.subn(r'(<button class="c3-jp \$\{m \? \'on\' : \'off\'\}" data-(?:lgk|jsk)="\$\{k\}">)(<img src="\$\{\w+\}" alt="">)', r'\1<span class="c3-ph">\2', s)
s, b = re.subn(r'</b><em class="\$\{m \? \'\' : \'nav\'\}">(.*?)</em></span></button>', lambda m: '</b></span></span><em class="c3-cta ${m ? \'\' : \'nav\'}">' + m.group(1) + '</em></button>', s)
assert n0 == a == b == 3, (n0, a, b)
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
html body .c3-jp .c3-st{top:auto!important;bottom:44px!important;left:8px!important;right:auto!important;font:800 .72rem/1.3 'Nunito Sans',sans-serif!important;padding:2px 8px!important;box-shadow:none!important;animation:none!important}
html body .c3-jp .c3-st small{font:800 .62rem 'Nunito Sans',sans-serif!important}
html body .js-jps .c3-jp{height:auto!important}
html body .js-jps .c3-jp .c3-ph{height:116px}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('cardcta ok')
