"""Percentages only on a miss, and the Free Roll mission knows you're in (Dec 25, 12:22, user: "Only show the perc of votes per tile if you don't win coins and align both tile percentages" / "I entered daily free roll on sign up and it asked me to enter again on mission"). Runs last, after fivecount.py.
usage: python3 votepct.py in.html out.html
- A win shows the reels and coins only. A miss shows both percentages on one line, centred under each photo (they used to follow each photo's own tilt). The welcome votes always pay coins, so their photos show no percentages; the line under them still says how many agreed.
- A photo already entered in today's Free Roll completes the mission step by itself (+50 coins, no "Enter free" pop)."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* votepct */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("  { const t0 = performance.now(), els = [...document.querySelectorAll('#judge .tot-r b[data-to]')];", "  /* votepct */ { const jc = document.getElementById('jcard'); if (jc && !agree) { const o = jc.querySelector('.vpc'); if (o) o.remove(); jc.insertAdjacentHTML('beforeend', `<div class=\"vpc\"><b class=\"${pick === 0 ? 'me' : ''}\">${pct[0]}%</b><b class=\"${pick === 1 ? 'me' : ''}\">${pct[1]}%</b></div>`); } }\n  { const t0 = performance.now(), els = [...document.querySelectorAll('#judge .tot-r b[data-to]')];")
R("v: m => m.ev.fr || (m.ev.frSeen && frIn()) ? 1 : 0", "v: m => m.ev.fr || frIn() ? 1 : 0")
R("const nk = L.m[m.i]; if (nk.pop) {", "const nk = L.m[m.i]; if (nk.pop && !(nk.fr && frIn())) {")
_i = s.index("const nk = L.m[m.i]; if (nk.pop && !"); _a = "<h3>Mission done!</h3><p>+${k.rw} coins</p>"; _j = s.index(_a, _i); assert _j - _i < 700
s = s[:_j] + "<h3>${k.fr ? 'You’re in for $100!' : 'Mission done!'}</h3><p>+${k.rw} coins${k.fr ? ' · Winners at 8 PM' : ''}</p>" + s[_j + len(_a):]
_b = "w.dataset.h = ''; }, 1700); } return; }"; _j = s.index(_b, _i); s = s[:_j] + "w.dataset.h = ''; }, k.fr ? 2600 : 1700); } return; }" + s[_j + len(_b):]
R("await sleep(agree ? 380 : 300);", "await sleep(agree ? 380 : 900);") # long enough to read both numbers
P = 'html:is(#vpA,#vpB,#vpC,#vpD,html) body:is(#vpE,#vpF,#vpG,#vpH,body)'
C = """
@ #shell #jcard .tot-c .tot-r{display:none!important}
@ #shell #jcard>.vpc{position:absolute;left:0;right:0;bottom:15%;z-index:6;display:grid;grid-template-columns:1fr 1fr;margin:0;padding:0;pointer-events:none;animation:vpIn .3s ease-out both}
@ #shell #jcard>.vpc b{text-align:center;font:900 40px/1 Fraunces,serif;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.45)}
@ #fv .fv-ph .fv-pc{display:none!important}
@media (max-height:780px){ @ #shell #jcard>.vpc b{font-size:36px} }
@media (prefers-reduced-motion:reduce){ @ #shell #jcard>.vpc{animation:none} }
@keyframes vpIn{from{opacity:0;transform:translateY(8px)}}
""".replace('@media', '%m').replace('@keyframes', '%k').replace('@ ', P + ' ').replace('%m', '@media').replace('%k', '@keyframes')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* votepct css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('votepct ok')
