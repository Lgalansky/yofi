"""2x moves off the reels row onto the Win chip (Dec 26, 23:19, user: "Also the 2x is too much with this card there too"). Runs last, after emptycards.py.
usage: python3 twochip.py in.html out.html
- The chip turns gold with a small "2x . 12 left" tag on its top edge. Tap it for what 2x does. The reels row is just grab, reels, Duel Cards."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* twochip */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
i = s.index("let x = document.getElementById('rlX2'); const bn = S.boostN || 0;"); j = s.index("const pm = Math.ceil(((S.x2p || 0)", i)
s = s[:i] + "/* twochip */ const bn = S.boostN || 0; if (!ok) return; dTick(); pill(); fitT(); const g2 = document.querySelector('#judge .rl-g'); if (g2) { if (bn > 0) { const v2 = `2× · ${bn} left`; if (g2.dataset.x2 !== v2) g2.dataset.x2 = v2; } else if (g2.dataset.x2) delete g2.dataset.x2; }\n    " + s[j:]
R("b.className = 'rl-g'; b.onclick = () => { const D1 = dNow();", "b.className = 'rl-g'; b.onclick = () => { if (S.boostN > 0) { toast(`Every coin you win voting is doubled for your next ${S.boostN} vote${S.boostN === 1 ? '' : 's'}.`); return; } const D1 = dNow();")
css = r'''
@ #judge .rl-g[data-x2]{position:relative!important;overflow:visible!important;background:linear-gradient(#FFEFA0,#FFCF3A)!important;box-shadow:0 0 0 2px #fff,0 0 0 3.5px #E3A01A,0 3px 8px rgba(120,80,0,.4)!important}
@ #judge .rl-g[data-x2]::before{content:attr(data-x2);position:absolute;left:50%;top:-16px;transform:translateX(-50%);padding:3px 9px 4px;border-radius:99px;background:linear-gradient(#3F7BFF,#1346CC);box-shadow:0 0 0 2px #fff,0 2px 4px rgba(20,30,70,.35);color:#fff;font:900 12.5px/1 "Nunito Sans",sans-serif;white-space:nowrap}
'''.replace('@ #', 'html:is(#tcA,#tcB,#tcC,#tcD,#tcI,#tcJ,#tcM,html) body:is(#tcE,#tcF,#tcG,#tcH,#tcK,#tcL,#tcN,body) #')
i = s.rfind('</body>'); s = s[:i] + '<style>/* twochip css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('twochip ok')
