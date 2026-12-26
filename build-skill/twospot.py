"""2x badge no longer hides the Duel Cards icon (Dec 26, 22:51, user: "2x is covering the weapons"). Runs last, after cardanim.py.
usage: python3 twospot.py in.html out.html
- The badge is slimmer and sits between the reels and the card icon; both show at once."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* twospot */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("w.classList.toggle('x2', (S.boostN || 0) > 0);", "/* twospot */ document.body.classList.toggle('wp2', (S.boostN || 0) > 0);")
R("{ let w = document.getElementById('vWpn'); const on = ok && S.user && S.dcF; if (!on) { if (w) w.remove(); }", "{ let w = document.getElementById('vWpn'); const on = ok && S.user && S.dcF; if (!on) { if (w) w.remove(); document.body.classList.remove('wp2'); }")
css = '''
@.wp2 #rlX2{left:auto!important;right:72px!important;width:46px!important;padding:5px 0 5px!important;border-width:2px!important;border-radius:14px!important;transform:rotate(-4deg)!important} @.wp2 #rlX2 b{font-size:20px!important;line-height:1!important} @.wp2 #rlX2 span{font-size:11px!important;letter-spacing:-.02em}
@media (max-height:760px),(max-width:400px){ @.wp2 #rlX2{right:63px!important;width:43px!important} }
'''.replace('@.wp2', 'html:is(#tsA,#tsB,#tsC,#tsD,#tsI,html) body.wp2:is(#tsE,#tsF,#tsG,#tsH,#tsK,body)')
i = s.rfind('</body>'); s = s[:i] + '<style>/* twospot css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('twospot ok')
