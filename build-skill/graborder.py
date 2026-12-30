"""Photo Grab comes before the first duel (Dec 30, 20:41, Larry: "Move photo grab before first duel"). Runs last, after dayresult.py.
usage: python3 graborder.py in.html out.html
- Every day: Daily Quiz, Daily Free Roll, Photo Grab, Photo Duel, Shield, Pairs, Judge Duel. Still never two duels in a row.
- The first day (Paris) gets the grab too and still ends on the shield: 5 missions.
- A day already under way moves over if it has not reached the duel or the grab yet."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* graborder */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const ALL = ['quiz', 'roll', 'duel', 'shield', 'grab', 'pairs', 'judge'];", "/* graborder */ const ALL = ['quiz', 'roll', 'grab', 'duel', 'shield', 'pairs', 'judge'];")
R("(first ? ALL.slice(0, 4) : ALL)", "(first ? ALL.slice(0, 5) : ALL)")
R("if (d && d.k === k) return d;", "if (d && d.k === k) { if (d.L[2] === 'duel' && !d.fin && !d.cu && (d.i < 2 || (d.i === 2 && d.gap))) { d.L = (d.first ? ALL.slice(0, 5) : ALL).filter(x => x !== 'quiz' || d.L.includes('quiz')); save(); } return d; }")
# the shield mission always shows its prize at once (pops normally wait for 3 votes between them)
R("if (window.__popWait('shield')) return; const id = WON.pop();", "if (!window.__shNow && window.__popWait('shield')) return; window.__shNow = 0; const id = WON.pop();")
R("let r = ''; try { r = window.__shWonTest(); }", "let r = ''; window.__shNow = 1; try { r = window.__shWonTest(); }")
R("if (/^no/.test(r)) { pay(100);", "if (/^no/.test(r)) { window.__shNow = 0; pay(100);")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('graborder ok')
