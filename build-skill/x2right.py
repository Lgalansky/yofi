"""2x coins from a full jar (Dec 29, 10:32 "The next 20 correct votes pay double. No carry over"; 10:33 "So if you only get 10 of the 20 right only 10 double"). Runs last, after stop40.py.
usage: python3 x2right.py in.html out.html
- A full jar sets the counter to the next 20 votes; anything left from before is dropped, not added on. Saved counters above 20 come down to 20.
- Every vote uses one up; only right ones pay, and they pay double. The words say so."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* x2right */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("S.boostN = (S.boostN > 0 ? S.boostN : 0) + 20;", "/* x2right */ S.boostN = 20;")
R("  { const _jb = jarCollect;", "  if (S.boostN > 20) S.boostN = 20;\n  { const _jb = jarCollect;")
R("text: `Your next <b>${S.boostN} votes</b> pay double.`", "text: `Right votes pay double for <b>${S.boostN} votes</b>.`")
R("Every coin you win voting is doubled for your next ${S.boostN} vote${S.boostN === 1 ? '' : 's'}.", "Right votes pay double for your next ${S.boostN} vote${S.boostN === 1 ? '' : 's'}.", 2)
R("<b>2× coins</b> on your next ${S.boostN} votes</p>", "<b>2× coins</b> on right votes for your next ${S.boostN}</p>")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('x2right ok')
