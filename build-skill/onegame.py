"""One game on screen at a time (Dec 29, 13:12, "We opened duel from new icon and we had pairs open"). Runs last, after pairsclear.py.
usage: python3 onegame.py in.html out.html
- While a Pairs board is being played the bottom menu is gone. It used to light up Games, Gallery or Vote while the board stayed on top of them. It comes back with the result.
- "Your result is in!" from another duel waits until the board is finished.
- The My games icon shows only the two photos and VS: it said PHOTO DUEL, but the challenge inside can be Pairs."""
import sys, os, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* onegame css */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
ico = 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'home-assets/icons/mygames.webp'), 'rb').read()).decode()
R('<img class="d" src="${window.__chlImg || window.__DC.IM.psn}" alt="">', '<img class="d" src="' + ico + '" alt="">')
# a finished duel's pop waits until the board is done
R("const e = Q().find(x => state(x) === 'ready' && !x.ask), pn =", "const e = !document.querySelector('#pp .pp-grid') && Q().find(x => state(x) === 'ready' && !x.ask), pn =")
css = """
@ #shell:has(#pp .pp-grid) nav.seg{visibility:hidden!important;pointer-events:none!important}
@ #shell:has(#pp .pp-grid) nav.seg *{visibility:hidden!important}
@ #shell #pp#pp:has(.pp-grid){height:auto!important;bottom:0!important}
@media (max-height:760px){ @ #shell #pp#pp .pp-grid.c4 .pp-c{padding-bottom:106%!important} @ #shell #pp#pp .pp-grid.c4{margin:6px auto 12px!important} }
"""
P = 'html:is(#ogA1,#ogB1,#ogC1,#ogD1,#ogI1,#ogJ1,#ogM1,#ogO1,#ogQ1,#ogS1,#ogU1,#ogW1,#ogY1,html) body:is(#ogE1,#ogF1,#ogG1,#ogH1,#ogK1,#ogL1,#ogN1,#ogR1,#ogT1,#ogV1,#ogX1,body) '
i = s.rfind('</body>'); s = s[:i] + '<style>/* onegame css */' + css.replace('@ ', P) + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('onegame ok')
