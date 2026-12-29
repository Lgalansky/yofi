"""Best of Category: How to play in plain steps (Dec 30, 08:50, "How does it work show me the text doesn't make sense"). Runs last, after goldstars.py.
usage: python3 howstars.py in.html out.html
- Four numbered steps that follow what happens, and the gold strip counts wins ("5 more wins for the top 10"). Rules are unchanged.
- The rival's badge counts their stars across all categories, like yours, from the same leaderboard as the top 10."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* howstars css */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("${sr.need} ${sr.y ? 'more for' : 'to reach'} the top 10`;", "${sr.need}${sr.y ? ' more' : ''} win${sr.need === 1 ? '' : 's'} for the top 10`;")
R("['Your photo vs the trophy holder’s. Voters pick the winner', 'Win and you get 1 ⭐. Lose and you keep your stars', 'At midnight the top 10 for stars share the jackpot. 1st takes 30%']",
  "['<strong>Play for $1.</strong> Your photo goes up against the photo that holds the trophy.', '<strong>15 people vote</strong> for the better photo.', '<strong>Win and you get 1 star</strong> and the trophy. Lose and you keep the stars you have.', '<strong>At midnight the 10 players with the most stars share the jackpot.</strong> 1st gets 30%. The other 9 split the rest.']")
R("const starLine = BC.line(L), sr", "const bd = BC.board(L), ob = bd.find(b => b.h === near.h), ts = ob ? ob.n : Math.max(1, Math.min(hs, bd[bd.length - 1].n)); /* all categories, like yours; not on the board = at or below its last place */ const starLine = BC.line(L), sr")
R('aria-label="${hs} stars today">★ ${hs}</i>', 'aria-label="${ts} stars today">★ ${ts}</i>')
css = """
@ #sheet .pj.stj .stj-how .hw{padding:12px 14px!important}
@ #sheet .pj.stj .stj-how .hw>b{display:none!important}
@ #sheet .pj.stj .stj-how .hw ol{margin:0!important;padding:0!important;counter-reset:hs;list-style:none!important}
@ #sheet .pj.stj .stj-how .hw li{counter-increment:hs;display:block!important;position:relative;min-height:50px;margin:0!important;padding:9px 0 9px 44px!important;text-align:left!important;color:#14213D!important;font:700 16px/1.3 "Nunito Sans",sans-serif!important;background:none!important;white-space:normal!important;overflow:visible!important;width:auto!important;box-sizing:border-box}
@ #sheet .pj.stj .stj-how .hw li::after{display:none!important}
@ #sheet .pj.stj .stj-how .hw li strong{white-space:normal!important;display:inline!important;font:900 16px/1.3 "Nunito Sans",sans-serif!important;color:#14213D!important;background:none!important;position:static!important;padding:0!important;box-shadow:none!important}
@ #sheet .pj.stj .stj-how .hw li::before{content:counter(hs)!important;transform:none!important;box-sizing:border-box;text-align:center;position:absolute!important;left:0!important;top:9px!important;width:32px!important;height:32px!important;margin:0!important;display:grid!important;place-items:center;border-radius:50%;background:linear-gradient(#FFE57A,#FFB800)!important;color:#14213D!important;font:900 17px/1 Fraunces,Georgia,serif!important}
"""
P = 'html:is(#pwA,#pwB,#pwC,#pwD,#pwE,#pwF,#pwG,html) body:is(#pwH,#pwI,#pwJ,#pwK,#pwL,body) '
i = s.rfind('</body>'); s = s[:i] + '<style>/* howstars css */' + css.replace('@ ', P) + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('howstars ok')
