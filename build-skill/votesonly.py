# votesonly (Jan 2 2027, 10:56-11:06, Larry: "That duel is based on votes" / "Score is only about grabs and coins... confusing as real duels don't use"). Runs after catentry.py, last.
#  Score = what a photo earns per vote and whether it wins or blocks a Photo Grab. Nothing voters decide uses it, apart from the 70 needed to enter.
#  - The stand-in votes (no real voters yet) ignore the score: 50/50 in Photo Duel, Best of Category, Knockout and challenges; the Free Roll rank is random. A first free duel and a revenge keep their friendlier odds. Photo Grab and winning a photo back still use the score.
#  - No score medal on your photo on the Photo Duel, Best of Category and friend-invite cards (a photo under 70 keeps it, next to "Improve to 70"). Judge Duel keeps its accuracy.
#  - A lost duel no longer says or offers "improve to win more votes": "Voters preferred the other photo", with Rematch.
#  - No guard dog badge on your photo in a duel result: it is about grabs.
#  usage: python3 votesonly.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("pWin = Math.max(.15, Math.min(.85, .5 + (me.s.total - c.theirScore) / 30))", "pWin = /* votesonly */ .5")
R("pWin = Math.max(.2, Math.min(.8, .5 + (me.s.total - their) / 30))", "pWin = .5")
R("Math.random() < Math.max(.2, Math.min(.8, .5 + (me.s.total - their) / 30))", "Math.random() < .5")
R("pWin = Math.max(.25, Math.min(.75, .5 + (me.s.total - their) / 30))", "pWin = .5")
R("pWin = opt.revenge ? .6 : free ? .8 : Math.max(.35, Math.min(.65, .45 + (my - 60) / 80))", "pWin = opt.revenge ? .6 : free ? .8 : .5")
R("(CASH ? Math.max(.3, Math.min(.65, .45 + (my - 60) / 80)) : pWin)", "(CASH ? .5 : pWin)")
R("pWin = Math.max(.3, Math.min(.65, .45 + (my - 60) / 80))", "pWin = .5")
R("pWin = Math.max(.08, Math.min(.6, .3 + (my - K.rate) / 40))", "pWin = .5")
R("pWin = Math.max(.35, Math.min(.7, .55 + (my - opp.rate) / 40))", "pWin = .5")
R("const q = Engine.clamp((p.s.total - 70) / 25);", "const q = .5;")
R("const r = frRank(p.s.total);", "const r = frRank(62 + Math.random() * 32);")
# cards
R("const pl = sc ? sc.textContent.trim() : (acc.match", "const pl = sc && /%/.test(sc.textContent) ? sc.textContent.trim() : (acc.match")
R('<em class="du2-sc">${me.s.total}</em>', '${mine ? "" : `<em class="du2-sc">${me.s.total}</em>`}')
R('<em class="du2-sc">${p.s.total}</em>', '')
# results
s = s.replace("Touch up your photo to win more votes", "Voters preferred the other photo")
R("? 'A better photo wins more votes' :", "? 'Voters preferred the other photo' :")
R("best = p && LI0.best(p), rich", "best = null, rich")
R("w.querySelectorAll('.gr-tip').forEach(x => x.remove());", "w.querySelectorAll('.gr-tip').forEach(x => x.remove()); return;")
i = s.rindex('</body>'); s = s[:i] + "<style>/* votesonly: the guard dog badge is about grabs, not duels */html body #sheet#sheet :is(#gb,.pj,.de-pair,.pjm,.du2) .shb{display:none!important}</style>\n" + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('votesonly ok')
