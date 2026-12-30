"""Games fits every phone (Dec 31, 2026). Runs after rollany.py. usage: python3 gamesfit.py in.html out.html
"Pick a category" stays inside its card, "All 7 categories" inside the page edge; on phones 380px wide or less, Coin Play and the Daily Free Roll row no longer have their titles covered."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* gamesfit css */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
P = 'html:is(#gfA,#gfB,#gfC,#gfD,#gfE,#gfF,#gfG,#gfH,#gfI,#gfJ,#gfK,#gfL,#gfM,html) body:is(#gfN,#gfO,#gfP,#gfQ,#gfR,#gfS,#gfT,#gfU,#gfV,#gfW,#gfX,body) #gallery '
J = lambda L: ''.join(P + a + '{' + b + '}' for a, b in L)
css = J([('.gx-hero.jh .jh-f', 'padding:8px 12px!important;font-size:15.500px!important;white-space:nowrap'), ('.gx-sec>.gx-lk', 'font-size:14px!important;white-space:nowrap')])
css += '@media(max-width:380px){' + J([('.gx-cp .gx-cpt>b', 'font-size:25px!important'), ('.gx-cp .gx-cpt', 'padding-left:14px!important;box-sizing:border-box'), ('.gx-cp .gx-cpt>small', 'font-size:13px!important'),
 ('.gx-tn .tn-r .tn-m>b', 'font-size:15px!important'), ('.gx-tn .tn-r .tn-b.s', 'padding:9px 6px!important;font-size:12.500px!important;min-width:0!important;width:74px!important;justify-self:end'),
 ('.gx-q3>button>b', 'font-size:14.500px!important'), ('.gx-q3>button>em', 'font-size:12.500px!important;padding-left:8px!important;padding-right:8px!important;max-width:calc(100% - 8px)!important;box-sizing:border-box!important;white-space:nowrap'),
 ('.gx-hero.jh .jh-f', 'padding:8px 9px!important;font-size:13px!important'), ('.gx-sec>.gx-lk', 'font-size:13px!important'), ('.gx-sec>:first-child', 'font-size:20px!important')]) + '}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* gamesfit css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('gamesfit ok')
