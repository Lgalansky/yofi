"""The day pop shows after every day (Dec 31, 11:30, Larry: "I would do that 3 days are done after every day"). Runs after oneask.py.
usage: python3 everyday.py in.html out.html
- "1 day done!", "2 days done!" ... after each day's photo. It used to show only on days 3, 5 and 7, the ones with a prize.
- A day with no prize says how many more days to the next one that can still be reached this week, or that a new week starts on Monday. The photo that fills the day gets this pop only, not "is live!" as well (pops never follow pops). Prizes are unchanged (200 on day 3, 500 on day 5, free $5 entry on day 7)."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* everyday */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
R("if (c || n === 7) w.q.push({ i, id, n, c }); save(); }", "/* everyday */ w.q.push({ i, id, n, c }); if (Array.isArray(S.liveShown) && !S.liveShown.includes(id)) S.liveShown.push(id); { const p = phOf(id); if (p) p.live = 1; } save(); }")
# one pop per photo: the day pop stands in for "is live!" on the photo that fills the day, and carries its coins per vote
R("  window.__wkNow = () => {", "  window.__wkTick = () => { try { tick(); } catch (e) {} };\n  window.__wkNow = () => {")
R("if (root || !Array.isArray(S.liveShown)) return; const p = ", "if (root || !Array.isArray(S.liveShown)) return; if (window.__wkTick) window.__wkTick(); const p = ")
R("body: `<h3 class=\"tp-h\">${nm} is in!</h3>${strip()}", "body: `<h3 class=\"tp-h\">${nm} is in!</h3>${p && window.__perVote ? `<p class=\"ed-c\">Earns you <b>${window.__perVote(p.s.total)} coins</b> every vote</p>` : ''}${strip()}")
R("return pop({ title: `${q.n} days done!`,", """const lft = 6 - dI(), gx = [3, 5, 7].find(x => x > q.n), gm = gx - q.n, gl = gm <= lft ? `${gm} more day${gm > 1 ? 's' : ''} for ${{ 3: '200 coins', 5: '500 coins', 7: 'a free $5 entry' }[gx]}` : lft ? 'Come back tomorrow' : 'A new week starts on Monday';
    return pop({ title: `${q.n} day${q.n === 1 ? '' : 's'} done!`,""")
R("line: q.c ? `+${q.c} coins` : `${7 - q.n} more for a free $5 spot`,", "line: q.c ? `+${q.c} coins` : gl,")
R("${/^7 days/.test(wkGoal()) ? ''", "${!q.c || innerHeight < 690 || /^7 days/.test(wkGoal()) ? ''")
R("small: 'Complete the week', big: `${q.n} of 7`,", "small: 'This week', big: `${q.n} of 7`,")
P = 'html:is(#edA,#edB,#edC,#edD,#edE,#edF,html) body:is(#edG,#edH,#edI,#edJ,#edK,#edL,body) #dp '
css = P + '.ed-c{margin:-6px 0 12px!important;text-align:center;font:800 16px/1.25 "Nunito Sans",sans-serif!important;color:#14213D!important}' + P + '.wk-s+.oa-t{margin-top:12px}@media(max-width:380px){' + P + '.oa-t{gap:7px;padding:7px 6px}' + P + '.oa-t img{height:30px!important}' + P + '.oa-t b{font-size:14px;white-space:nowrap}}'
css += '@media(max-height:690px){' + P + '.oa-t{margin-bottom:10px;padding-top:5px;padding-bottom:5px}' + P + '.ed-c{margin-bottom:8px!important}}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* everyday css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('everyday ok')
