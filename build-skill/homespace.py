# Skill preview (Dec 24, user: "The start page pls keep the spacing you don't need to cramp things in"): the start page takes its sizes and spacing
#  from the user's picture (measured at 852 wide = 100vw), at every phone width. Nothing is squeezed to fit the screen; the jackpots are reached by scrolling.
# Usage: python3 build-skill/homespace.py in.html out.html   (preview: after homehero.py)
import sys, os, base64, json
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* homespace css */' in s: sys.exit('homespace already applied')
# the day pictures are the user's own too (home-assets/<theme>.webp, cut from the same design)
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'home-assets')
DAY = {k: 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(D, k.lower() + '.webp'), 'rb').read()).decode() for k in ('Travel', 'Festive', 'Love', 'Nature', 'Food', 'Scenery', 'Pets')}
def Q(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
Q("window.__hhPet = '", 'window.__hhDay = ' + json.dumps(DAY) + "; window.__hhPet = '")
Q("k === 'pets' ? window.__hhPet : A[PIC[T[n]]]", "k === 'pets' ? window.__hhPet : window.__hhDay[T[n]]")
Q('<button class="ca-t" data-t="${T[q]}"><img src="${A[PIC[T[q]]]}" alt="">', '<button class="ca-t" data-t="${T[q]}"><img src="${window.__hhDay[T[q]]}" alt="">')
L = 'html:is(#phA,#phB,html) body #landing '
R = lambda sel, css: L + sel + '{' + css + '}'
u = lambda n: f'calc(var(--u)*{n})'   # n = pixels in the user's picture
css = R('.hxp', f'--u:min(.11737vw,.52px);margin-top:0') + R('.ca-hero', f'padding-left:{u(24)};padding-right:{u(24)};padding-top:{u(40)}') + \
 R('.ca-top', f'padding:0 {u(18)};margin:0 0 {u(34)}') + R('.ca-top .wm', f'font-size:{u(92)};line-height:.9') + R('.ca-log', f'min-height:44px;padding:0 {u(38)};font-size:{u(35)}') + \
 R('.ca-hero h1', f'margin:0;font-size:{u(86)}!important;line-height:.97!important;white-space:nowrap') + R('.hh-c svg', f'bottom:{u(-14)};height:{u(16)}') + R('.ca-sub', f'margin:{u(38)} 0 {u(42)}!important;font-size:{u(40)}!important;line-height:1.2!important;color:#14213D!important') + \
 R('.hh', f'height:{u(504)};border-radius:{u(52)}') + R('.hh em', f'left:{u(28)};top:{u(43)};padding:{u(13)} {u(20)};font-size:{u(31)}') + R('.hh-t', f'left:{u(32)};top:{u(108)};font-size:{u(108)};line-height:1') + \
 R('.hh-z', f'left:{u(26)};top:{u(226)};gap:{u(14)}') + R('.hh-z svg', f'width:{u(92)};height:{u(98)}') + R('.hh-z b', f'font-size:{u(74)}') + R('.hh-z small', f'font-size:{u(33)};margin-top:{u(2)}') + \
 R('.hh-p:not(.pets)', f'height:{u(362)};-webkit-mask-image:linear-gradient(90deg,transparent 12%,#000 48%);mask-image:linear-gradient(90deg,transparent 12%,#000 48%)') + R('.hh-p.pets', f'right:{u(8)};top:auto;bottom:{u(130)};width:{u(488)};height:auto') + R('.hh-s.a', f'display:block;left:{u(386)};right:auto;top:{u(28)};font-size:{u(40)};z-index:5') + R('.hh-s.b', f'right:{u(44)};top:{u(30)};font-size:{u(50)};z-index:5') + \
 R('.hh-go', f'left:{u(22)};right:{u(22)};bottom:{u(30)};height:{u(112)};gap:{u(24)};font-size:{u(47)}') + R('.hh-go svg', f'width:{u(66)};height:{u(58)}') + \
 R('h2.hh-u', f'margin:{u(40)} 0 {u(24)} {u(12)}!important;font-size:{u(60)}!important;line-height:1.1!important') + \
 R('.ca-grid .fw-row', f'gap:{u(20)}') + R('.ca-grid .fw-row .ca-t', f'border-radius:{u(32)}') + R('.ca-grid .fw-row .ca-t>img', f'height:{u(194)}') + R('.ca-grid .fw-row .ca-t>span:not(.fw-pp):not(.fw-tt)', f'padding:{u(9)} 4px {u(15)};font-size:{u(39)};line-height:1.05') + R('.fw-row .ca-t>u', f'left:{u(14)};top:{u(12)};padding:{u(7)} {u(20)};border-radius:99px;font-size:{u(29)}') + \
 R('.ca-grid .fw-row .ca-t>img', 'object-position:50% 50%;background:none') + R('.ca-grid .fw-row .ca-t>span:not(.fw-pp):not(.fw-tt)', 'color:#14213D') + R('.ca-win', f'margin-top:{u(38)};padding-top:{u(36)}') + R('.ca-win h2', f'font-size:{u(68)};gap:{u(16)}') + R('.ca-win h2 svg', f'width:{u(76)};height:{u(76)}') + R('.ca-win>p', f'margin:{u(8)} 0 0!important;font-size:{u(35)}!important;color:#14213D!important') + \
 R('.ca-win .ljp-row', f'margin-top:{u(20)};padding-bottom:20px') + R('.ca-win .ljp.ljp', 'width:68%') + R('.ca-win .ljp-ph', 'height:130px') + R('.ca-win .ljp-bd', 'padding:11px 15px 15px') + R('.ca-win .ljp-big b', 'font-size:2rem') + R('.ca-win .ljp-sub', 'display:block;margin:3px 0 0')
i = s.index('</head>')
s = s[:i] + '<style>/* homespace css */\n' + css + '\n</style>\n' + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('homespace ok')
