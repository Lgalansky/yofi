"""Paris has the same seven missions as every other city (Dec 30, 20:55, Larry: "I would make Paris the same as Santorini"). Runs last, after graborder.py.
usage: python3 parissame.py in.html out.html
- A first day already under way gets Pairs and Judge Duel added at the end, unless it is finished. The welcome votes still count towards its first 10."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* parissame */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const L = (first ? ALL.slice(0, 5) : ALL).filter(", "const L = /* parissame */ ALL.filter(")
R("d.L = (d.first ? ALL.slice(0, 5) : ALL).filter(", "d.L = ALL.filter(")
R("if (d && d.k === k) { if (d.L[2] === 'duel'", "if (d && d.k === k) { if (!d.fin && d.L.length && !d.L.includes('judge') && !d.cu) { d.L = d.L.concat(['pairs', 'judge']); save(); } if (d.L[2] === 'duel'")
R("Math.max(m.open || 0, d.first ? 1 : 3)", "Math.max(m.open || 0, 3)")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('parissame ok')
