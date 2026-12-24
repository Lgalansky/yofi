# Skill preview (Dec 24, the user sent a finished card for every theme but Pets): each day's Free Roll card on the start page uses his own picture,
#  edge to edge with its own colours (pink for Love, mint for Nature, cream for Festive ...). The words, trophy and button are live on top, so they
#  stay sharp and can say "Tomorrow's". Pictures: home-assets/<theme>-hero.webp, his cards with the words and button taken out.
# Usage: python3 build-skill/dayheroes.py in.html out.html   (preview: after homespace.py)
import sys, os, base64, json
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* dayheroes css */' in s: sys.exit('dayheroes already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'home-assets')
H = {k: 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(D, k + '-hero.webp'), 'rb').read()).decode() for k in ('travel', 'festive', 'love', 'nature', 'food', 'scenery')}
R('window.__hhDay = {', 'window.__hhBig = ' + json.dumps(H) + '; window.__hhDay = {')
R('<div class="hh" data-t="${T[n]}">', '<div class="hh${window.__hhBig[k] ? \' full\' : \'\'}" data-t="${T[n]}">')
R("k === 'pets' ? window.__hhPet : window.__hhDay[T[n]]", "window.__hhBig[k] || window.__hhPet")
L = 'html:is(#phA,#phB,#phC,html) body #landing '
i = s.index('</head>')
s = s[:i] + '<style>/* dayheroes css */\n' + L + '.hh.full .hh-p{left:0;right:0;top:0;bottom:0;width:100%;height:100%;object-fit:cover;object-position:50% 50%;-webkit-mask-image:none;mask-image:none}' + L + '.hh.full .hh-t{font-size:calc(var(--u)*86);top:calc(var(--u)*114)}' + L + '.hh.full em{font-size:calc(var(--u)*29)}' + L + '.hh.full .hh-z b{font-size:calc(var(--u)*68)}' + L + '.hh.full .hh-s{display:none}\n</style>\n' + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('dayheroes ok')
