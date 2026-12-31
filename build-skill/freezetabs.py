"""The Gallery / Missions / Cards / History bar stays put (Jan 1, 00:30, Larry, screenshot of My gallery: "Freeze the menu panel with scrolling"). Runs after noglimpse.py.
usage: python3 freezetabs.py in.html out.html
- The bar sticks under the top bar on all four pages while the page scrolls beneath it. A soft backing in the page's own colour keeps text from showing around it; on Missions the picture runs behind it.
- Once scrolling it sits snug under the top bar (2px), so nothing peeks out above it.
- The bar sits at the same height on all four pages, so it no longer jumps when you switch."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* freezetabs */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
A = 'html:is(#ftA,#ftB,#ftC,#ftD,#ftE,html) body:is(#ftF,#ftG,#ftH,#ftI,#ftJ,body) #studio#studio '
T = '.rv-tabs:has([data-rvt])'
SH = '0 0 0 2px #F2C94C,0 5px 0 1px #C89A36,0 8px 14px rgba(20,34,74,.25)'
css = A + T + '{position:sticky!important;top:-19px!important;z-index:30!important}' + A + '.al-bg>' + T + '{top:-5px!important;margin-bottom:8px!important}'  # the page's own padding is 22px, 8px on Cards
css += A + '.gm.rv.rv-fun{overflow:clip!important}' + A + '.gm.rv.rv-fun:not(.al-bg)>' + T + '{margin-top:-17px!important}' + A + '.gm.rv.rv-fun.al-bg:has(>' + T + '){padding-top:21px!important}'  # a hidden overflow stops sticking; same height on every page
css += A + '.mw.gx>' + T + '{box-shadow:' + SH + ',0 -9px 0 12px #FEF6E8!important}'  # My gallery: no text showing around the bar
i = s.rindex('</body>'); s = s[:i] + '<style>/* freezetabs */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('freezetabs ok')
