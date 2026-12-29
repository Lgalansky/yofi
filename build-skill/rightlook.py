"""A right pick looks right while coins are paused (Dec 29, 12:15, "My accuracy score was going up as I was getting more wrong"). Runs last, after stopat40.py.
usage: python3 rightlook.py in.html out.html
- The score was correct. But with coins paused a right pick had losing reels, a grey label and no coins, so it looked like a miss while accuracy rose. Now the reels land on three green ticks and the label is green. It still pays nothing."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* rightlook */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("window.__spin = (hit, wait) => new Promise(done => {", "/* rightlook */ SY.ok = '<svg class=\"rc\" viewBox=\"0 0 48 48\" aria-hidden=\"true\"><circle cx=\"24\" cy=\"24\" r=\"20\" fill=\"#17A06A\" stroke=\"#0C6E47\" stroke-width=\"2.5\"/><path d=\"M14.500 24.800l6.600 6.700L34 18\" fill=\"none\" stroke=\"#fff\" stroke-width=\"5.500\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>'; window.__spin = (hit, wait, dry) => new Promise(done => {")
R("(sp ? [sp, sp, sp] : ['c', 'c', 'c']) : ['h',", "(sp ? [sp, sp, sp] : ['c', 'c', 'c']) : dry ? ['ok', 'ok', 'ok'] : ['h',")
R("await window.__spin(agree && !noPay, wait);", "await window.__spin(agree && !noPay, wait, agree && noPay);")
R("b.className = 'rl-t' + (hit ? '' : ' no');", "b.className = 'rl-t' + (hit ? '' : dry ? ' rlokp' : ' no');")
i = s.rfind('</body>')
s = s[:i] + "<style>/* rightlook css */html:is(#rlA,#rlB,#rlC,#rlD,html) body:is(#rlE,#rlF,#rlG,#rlH,body) .rl-t.rlokp{background:#17935F}</style>\n" + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('rightlook ok')
