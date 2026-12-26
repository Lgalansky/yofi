"""Fixes from Larry's phone (Dec 26, 23:15): the Duel Card pictures were blank with no cards left (Safari drops a filter inside a filter), and "12 votes" spilled out of the 2x badge. Runs last, after mystery.py.
usage: python3 emptycards.py in.html out.html
- No nested filters: cards you don't have are simply faded. Same care taken in the mystery card pop.
- The badge says "12 left"."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* emptycards */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("const h = `<b>2×</b><span>${bn} vote${bn === 1 ? '' : 's'}</span>`;", "/* emptycards */ const h = `<b>2×</b><span>${bn} left</span>`;")
css = r'''
@ #wpn .mc.no .dcc,@ .dct.no .dcc{filter:none!important;opacity:1!important} @ #wpn .mc.no .dcc img,@ .dct.no .dcc img{filter:none!important;-webkit-filter:none!important;opacity:.5!important}
@ #wpn .mc .dcc,@ #wpn .mc .dcc img{filter:none!important;-webkit-filter:none!important} @ #wpn .mc>span::before{content:"";position:absolute;left:8%;right:8%;bottom:-3%;height:9%;border-radius:50%;background:radial-gradient(closest-side,rgba(70,40,10,.42),transparent)} @ #wpn .mc .dcc{position:relative}
@ #wpn .mc.no u{background:linear-gradient(#F3EBDD,#DDD0BA)!important;box-shadow:inset 0 -3px 0 #C6B697,0 3px 6px rgba(60,30,0,.25)!important}
@ .pcl.no{filter:none!important;-webkit-filter:none!important;opacity:.5!important} @ .mkcd{filter:none!important} @ .mkcd::before{content:"";position:absolute;left:6%;right:8%;bottom:-3%;height:9%;border-radius:50%;background:radial-gradient(closest-side,rgba(70,40,10,.42),transparent)} @ #mkp .mks{filter:none!important}
'''
P = 'html:is(#ecA,#ecB,#ecC,#ecD,#ecI,#ecJ,#ecM,#ecO,html) body:is(#ecE,#ecF,#ecG,#ecH,#ecK,#ecL,#ecN,#ecP,body) '
css = css.replace('@ #', P + '#').replace('@ .', P + '.')
i = s.rfind('</body>'); s = s[:i] + '<style>/* emptycards css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('emptycards ok')
