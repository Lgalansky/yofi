"""Fair voting (Dec 28, Larry: "If you get it wrong, we shouldn't be rewarding you", "Yeah, that's fine" to pausing coins below 50% and showing the meter at 60%). Runs last, after rollwide.py.
usage: python3 fairvote.py in.html out.html
- Wrong picks pay nothing at all. The wallet never paid for them, but the Photo Bank still dropped coins in on any vote. Now it only does on a right pick, and not while the accuracy meter has coins paused. The Photo Bank still fills by itself with time.
- Accuracy meter: STOP 50 (was 30), because guessing between two photos is right half the time. LOW 60 (was 45), so the needle is seen before coins stop. Dial colours and the flag moved to match.
- Very close calls (the crowd splits 54/46 or closer) don't move the meter or the judge rank. A right pick still pays, a wrong one still doesn't."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* fairvote */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
# the vote
R("const noPay = window.__mt ? window.__mt.next(agree) : 0;",
  "/* fairvote */ const close = Math.abs(pct[0] - 50) < 5, noPay = window.__mt ? window.__mt.next(agree, close) : 0; window.__fvR = { ok: agree && !noPay, close };")
R("next: ok => off(hist().concat(ok ? 1 : 0).slice(-WIN)) ? 1 : 0", "next: (ok, close) => off(close ? hist() : hist().concat(ok ? 1 : 0).slice(-WIN)) ? 1 : 0")
R("function jgVote(ok) {\n", "function jgVote(ok) {\n  if (window.__fvR && window.__fvR.close) return;\n")
# the Photo Bank: only right picks
R("try { galPick = function () { const st = state(),", "try { galPick = function () { if (window.__fvR && !window.__fvR.ok) return; const st = state(),")
# the meter
R("WIN = 20, LOW = 45, STOP = 30,", "WIN = 20, LOW = 60, STOP = 50,")
R("arc(130, 0, 30, `url(#${id}r)`, 58)", "arc(130, 0, STOP, `url(#${id}r)`, 58)")
R("arc(130, 30, 62, `url(#${id}y)`, 58)", "arc(130, STOP, LOW, `url(#${id}y)`, 58)")
R("arc(130, 62, 100, `url(#${id}g)`, 58)", "arc(130, LOW, 100, `url(#${id}g)`, 58)")
R("M${P(101, 62)}L${P(159, 62)}", "M${P(101, LOW)}L${P(159, LOW)}")
R("M${P(97, 30)}L${P(163, 30)}", "M${P(97, STOP)}L${P(163, STOP)}")
R('<g transform="rotate(-36 170 176)">', '<g>')
R('<g transform="translate(52 2)">', '<g transform="translate(170 -22)">')
R("big ? '0 -22 340 224'", "big ? '0 -42 340 244'")
R("votes matched the crowd.</p>", "votes matched the crowd.<br>Very close calls don’t count.</p>")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('fairvote ok')
