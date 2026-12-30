"""Photo Bank: gold Improve, no gold square (Dec 30, 10:14, two screenshots, "Improve can be in gold"). Runs last, after guardfit.py.
usage: python3 bankgold.py in.html out.html
- Improve in the Photo Bank page is gold (it costs coins). The square "trail" behind the falling coin is gone. The "Diamond at 80 ..." line fits inside the row.
- split.py (same day): styles that came after app2.js now load before it, so the start page's Best of Category is styled while the big script downloads."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* bankgold */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
a = '<rect x="48" y="0" width="24" height="24" fill="url(#pjs)"/>'
assert s.count(a) == 1; s = s.replace(a, '')
P = "html:is(#bgA,#bgB,#bgC,#bgD,#bgE,#bgF,#bgG,#bgH,#bgQ,#bgR,#bgT,html) body:is(#bgI,#bgJ,#bgK,#bgL,#bgM,#bgN,#bgO,#bgP,#bgS,#bgU,body) .pn "
CSS = '<style>/* bankgold */\n' + P + '.pn-imp{background:linear-gradient(#FFE27A,#F5B81F 55%,#DB9310)!important;box-shadow:inset 0 2px 2px rgba(255,255,255,.6),0 4px 0 #A86A08!important;color:#4A2E00!important;text-shadow:none!important;margin-bottom:4px}\n' + P + '.pn-imp svg{stroke:#4A2E00}\n' + P + '.pn-nx{white-space:nowrap;letter-spacing:-.25px;font-size:13.5px!important}\n</style>\n'
i = s.rfind('</body>'); s = s[:i] + CSS + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('bankgold ok')
