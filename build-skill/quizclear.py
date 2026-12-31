"""The Daily Quiz clears its mission (Dec 31, 12:46, Larry: "Daily free quizz is not clearing in mission"). Runs after stumpfirst.py.
usage: python3 quizclear.py in.html out.html
- The quiz stores its day as 2026-12-31 and the mission compared it with "Thu Dec 31 2026", so it never matched. Both the mission and the quiz coins on "Day complete!" now use the quiz's own day.
- "Mission done!" waits until the quiz has closed, so it is seen."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* quizclear */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("qzDone = () => !!(S.d10 && S.d10.d === new Date().toDateString() && (S.d10.p || []).length >= 10);", "/* quizclear */ qzDay = () => { const d = new Date(); return `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`; }, qzDone = () => !!(S.d10 && S.d10.d === qzDay() && (S.d10.p || []).length >= 10);")
R("S.d10 && S.d10.d === new Date().toDateString() ? S.d10.got || 0 : 0", "S.d10 && S.d10.d === qzDay() && S.d10.got ? (window.__d10Paid ? window.__d10Paid() : 0) : 0")
R("  window.__qzHead = HEAD; window.__d10 = {", "  window.__d10Paid = () => wins() * COIN; window.__qzHead = HEAD; window.__d10 = {")
R("b: 'Play free', v: qzDone,", "b: 'Play free', v: () => qzDone() && !document.getElementById('d10'),")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('quizclear ok')
