"""One simple pay rule for votes (Dec 29, 12:29, "1-3 - 10, 4 upwards 20"). Runs last, after rightlook.py.
usage: python3 tentwenty.py in.html out.html
- Right picks 1 to 3 in a row pay 10 coins; from the 4th in a row, 20. A wrong pick starts again at 10. 2x coins doubles it.
- Gone: the 35 and 55 steps, the extra 5 on every third vote with a 70+ photo, and the +1/+2 for high accuracy.
- The reels' label says why: "4 in a row! +20"."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* tentwenty */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const streakX = c => c >= 10 ? 10 : c >= 6 ? 6 : c >= 3 ? 3 : 1;", "/* tentwenty */ const streakX = () => 1, ROW_N = 4, rowPay = c => c >= ROW_N ? 20 : 10; // c = right picks in a row, this one included")
R("let earn = !agree || noPay ? 0 : base + 5 + (live ? 5 : 0);", "let earn = !agree || noPay ? 0 : rowPay(prevCombo + 1);")
R("const next = () => { const m = energy() >= 1 ? CFG.VOTE * streakX((S.combo || 0) + 1) : 1; return (m + 5 + (isLive() ? 5 : 0)) * (S.boostN > 0 ? 2 : 1); };", "const next = () => rowPay((S.combo || 0) + 1) * (S.boostN > 0 ? 2 : 1);")
R("at: 75, ic: '🏅', bonus: 1 }", "at: 75, ic: '🏅' }"); R("at: 85, ic: '👑', bonus: 2 }", "at: 85, ic: '👑' }")
R("if (!agree && prevCombo >= 2) tr.insert", "if (false) tr.insert")
R("Three right in a row pays more.", "Four right in a row pays 20.")
R(": hit ? `+${earn} coins` : dry ?", ": hit ? ((S.combo || 0) >= ROW_N ? `${S.combo} in a row! +${earn}` : `+${earn} coins`) : dry ?")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('tentwenty ok')
