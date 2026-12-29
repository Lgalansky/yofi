"""Duels: the background dims 25% while Poison is in the air (Dec 29, 20:33, "Maybe just dim the background 25 perc"). Runs last, after pairslive.py.
usage: python3 poisondim.py in.html out.html
- Photo, Judge and Best of Category duels. The bottle, the Reverse arrows, the card panel and the close button stay bright; the light comes back just after the splash so the score drop is clear.
- An overlay, not a CSS filter (nested filters go blank on iPhone Safari). Pairs Duel already has its own full stage."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* poisondim css */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("p.classList.add('fly'); e.classList.toggle('r', !L);", "dim(1); p.classList.add('fly'); e.classList.toggle('r', !L);")
R("    // the bottle: from 'me' or 'th' to the other photo, or to the middle and wait\n", "    let dimT = 0; const dim = on => { const g = $('#gb .pdu'); clearTimeout(dimT); if (!g) return; if (on) { if (!g.querySelector('.pdim')) { g.insertAdjacentHTML('afterbegin', '<i class=\"pdim\"></i>'); void g.offsetWidth; } g.classList.add('dk'); } else dimT = setTimeout(() => g.classList.remove('dk'), 450); };\n    // the bottle: from 'me' or 'th' to the other photo, or to the middle and wait\n")
R("DC.snd('smash'); try { vib(60); }", "dim(0); DC.snd('smash'); try { vib(60); }")
css = """
@ #gb .pdu>.pdim{position:absolute!important;inset:0!important;z-index:4;pointer-events:none;background:#000;box-shadow:0 0 0 120px #000;opacity:0;transition:opacity .3s}
@ #gb .pdu.dk>.pdim{opacity:.25}
@ #gb .pdu>.pbt{position:relative;z-index:5}
"""
P = 'html:is(#pmA,#pmB,#pmC,#pmD,#pmE,#pmF,html) body:is(#pmG,#pmH,#pmI,#pmJ,#pmK,body) '
i = s.rfind('</body>'); s = s[:i] + '<style>/* poisondim css */' + css.replace('@ ', P) + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('poisondim ok')
