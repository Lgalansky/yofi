"""One button after a grab: win it back (Jan 1, 10:17, Larry: "What I don't is the 2 CTA ... We want people to try grab it back. So let's remove the duel"). Runs after wonback.py, last.
usage: python3 grabback.py in.html out.html
- "While you were away" after a grab: only "Win Lake back" (blue, free). No duel, no link; X closes it.
- No free photo to play with, or no grabs left today: only "Keep voting".
- Replaces the duel part of duelback.py and duelfirst.py. Their Poison fix and the "Lake is back!" Protect pop stay."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* grabback */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
a = s.index("if (g) { /* duelfirst, duelback */"); z = s.index("btn.dataset.f = 28;", a)
assert s.count("if (g) { /* duelfirst, duelback */") == 1 and z - a < 1800
s = s[:a] + """if (g) { /* grabback */ btn.className = 'cbk-b blue'; btn.textContent = free ? `Win ${sn(nm) || 'it'} back` : 'Keep voting'; btn.onclick = () => close(free ? () => window.__bbBuy(g.id, 0) : null); link('');
        """ + s[z:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('grabback ok')
