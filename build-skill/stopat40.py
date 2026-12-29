"""No voting coins at 40% (Dec 29, 11:35, "At 40 perc you should not earn coins"). Runs last, after freshcount.py.
usage: python3 stopat40.py in.html out.html
- Coins pause at 40% or lower (was: below 40), and from the 5th counted vote, when the meter first shows (was: only after 20 votes). So whenever the meter reads 40% or less, voting pays nothing.
- A right pick that lifts the player above 40% pays at once. Missions still pay.
- The pop says how many right picks in a row bring coins back."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* stopat40 */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("off = h => h.length >= WIN && pct(h) < STOP;", "/* stopat40 */ off = h => h.length >= SHOW && pct(h) <= STOP, back = h => { let k = 0, x = h.slice(); while (k < WIN && off(x)) { x = x.concat(1).slice(-WIN); k++; } return k; };")
R("<b>Coins unlock at ${STOP}%</b><small>Match the crowd on ${need} of your last ${WIN} votes.</small>", "<b>Coins unlock above ${STOP}%</b><small>${(k => k === 1 ? 'Your next right pick turns them on.' : `${k} right picks in a row turn them on.`)(back(h))}</small>")
i = s.index(": h.length < WIN && v < STOP ? `<div class=\"mk d\">"); j = s.index(": pPanel(ok)}<button", i); s = s[:i] + s[j:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('stopat40 ok')
