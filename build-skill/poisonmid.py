"""Poison waits on the middle of the photo it is aimed at (Dec 30, 19:27, Larry: "The poison needs to land on the middle of the next photo"). Runs last, after quizday2.py.
usage: python3 poisonmid.py in.html out.html
- Photo, Judge and Best of Category duels: the bottle used to stop between the two photos while a Reverse was decided. Now it flies to the exact middle of the photo it is aimed at and hangs there; Reverse spins it there, then it flies to the middle of the other one."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* poisonmid */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const A = e ? e._at : at[from], L = at[to][0] < A[0]; let Z = at[to]; if (!e) {", "/* poisonmid */ const AIM = to === 'mid' ? (from === 'me' ? 'th' : 'me') : to, A = e ? e._at : at[from], L = e && e._on === AIM ? !e.classList.contains('r') : AIM === 'me'; let Z = at[to]; if (!e) {")
R("if (to !== 'mid') { const pic = p.querySelector('.' + to + ' img')", "e._on = AIM; { const pic = p.querySelector('.' + AIM)")
R("const o = p.getBoundingClientRect(), x = e._at; DC.snd('rev');", "const o = p.getBoundingClientRect(), x = e._c || e._at, q = e.classList.contains('r') ? -1 : 1; DC.snd('rev');")
R("animate([{ transform: 'rotate(42deg) scale(1)' }, { transform: 'rotate(42deg) scale(.82)', offset: .4 }, { transform: 'rotate(-318deg) scale(1.1)' }]", "animate([{ transform: `rotate(${42 * q}deg) scale(1)` }, { transform: `rotate(${42 * q}deg) scale(.82)`, offset: .4 }, { transform: `rotate(${-318 * q}deg) scale(1.1)` }]")
# the middle of the whole card (frame and name included), for the bottle, the splat and the -3 (19:35, Larry: "center of the card you throw it into")
P = 'html:is(#pqA,#pqB,#pqC,#pqD,#pqE,#pqF,#pqL,html) body:is(#pqG,#pqH,#pqI,#pqJ,#pqK,#pqM,body) '
i = s.rfind('</body>'); s = s[:i] + '<style>/* poisonmid css */' + P + '#gb .phit>svg{top:50%} ' + P + '#gb .phit>b{top:0}</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('poisonmid ok')
