"""The Daily Quiz is there for everyone from day 2 (Dec 30, 19:07, Larry: "When will I see the daily quiz"). Runs last, after popsee.py.
usage: python3 quizday2.py in.html out.html
- Day 1: after the first mission (20 votes), as before. From the next day on: always, from 8 AM, even with the first mission unfinished (it used to stay hidden, so a player who voted 3 times and came back never saw it). S.d10s = the first day this player was seen.
- The daily "Add a photo" page waits until the quiz has been played (or 10 votes): it opened a few seconds after the morning pop and covered the quiz card.
- "Improve again · 25 coins" stays on one line."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* quizday2 */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:100]); s = s.replace(a, b)
R("canPlay() && (m.lv > 1 || m.i >= 1) &&", "canPlay() && (/* quizday2 */ m.lv > 1 || m.i >= 1 || (S.d10s || (S.d10s = today())) !== today()) &&")
R("if (S.dayPop !== d || ++calm < 2) return; calm = 0; S.tnPop = d;", "if (S.dayPop !== d || ++calm < 2) return; /* quizday2 */ if (document.getElementById('d10')) { calm = 0; return; } if (document.getElementById('d10Bar')) { if (!S.tnV || S.tnV.d !== d) { S.tnV = { d, v: S.votes || 0 }; save(); } if ((S.votes || 0) - S.tnV.v < 10) { calm = 0; return; } } calm = 0; S.tnPop = d;")
C = 'html:is(#hxA,#hxB,#hxC,#hxD,#hxE,#hxF,#hxG,#hxH,#hxI,#hxJ,html) body:is(#hxK,#hxL,#hxM,#hxN,#hxO,#hxP,#hxQ,#hxR,#hxS,body) #i3Again#i3Again'
css = C + ' span,' + C + ' em{font-size:21px!important;white-space:nowrap!important}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* quizday2 css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('quizday2 ok')
