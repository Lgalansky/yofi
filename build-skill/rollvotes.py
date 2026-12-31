"""The New Photo Daily Free Roll counts votes, not stars (Dec 31, 10:08, Larry: "It is not based on stars"). Runs after rolltile.py.
usage: python3 rollvotes.py in.html out.html
- Most votes at 8 PM win. A photo still only faces photos from its own category, and all categories share one board. Best of Category keeps its stars.
- Today's top photos, How to play, the winners pop and the rules page say votes.
Simulated: rivals' votes and the player's count (grows as they vote, stays under 3rd to match the 8 PM result). Real build: give every photo the same number of match-ups."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* rollvotes */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
R("window.__srStars = v => Math.min(85, Math.max(1, Math.round(v * .6)));", "/* rollvotes */ window.__srVotes = v => Math.min(85, Math.round(v * .6)); window.__srV = n => `${n} vote${n === 1 ? '' : 's'}`;")
R('<span class="srl-s" aria-label="${v} stars">★ ${v}</span>', '<span class="srl-s">${window.__srV(v)}</span>')
R('<span class="srl-s" aria-label="${window.__srStars(dv)} stars">★ ${window.__srStars(dv)}</span>', '<span class="srl-s">${window.__srV(window.__srVotes(dv))}</span>')
R("<span>${k} · ★ ${v}</span>", "<span>${k} · ${window.__srV(v)}</span>")
R("The most stars at 8 PM win.</p>", "The most votes at 8 PM win.</p>")
R("<li><i>❤️</i>It only faces its own category, like pets against pets</li><li><i>⭐</i>Every time voters pick your photo, it wins 1 star</li><li><i>🏆</i>Most stars at 8 PM win.", "<li><i>🐾</i>It only faces its own category, like pets against pets</li><li><i>❤️</i>Players vote on it until 8 PM</li><li><i>🏆</i>Most votes win.")
R("from its own category, and every win is 1 star. At 8 PM the 3 photos with the most stars win", "from its own category. At 8 PM the 3 photos with the most votes win")
R("At 8 PM the photos with the most stars share the $100.", "At 8 PM the photos with the most votes share the $100.")
P = 'html:is(#rvA,#rvB,#rvC,#rvD,#rvE,#rvF,#rvG,#rvH,#rvI,#rvJ,#rvK,#rvL,#rvM,#rvN,#rvO,#rvP,html) body:is(#rvQ,#rvR,#rvS,#rvT,#rvU,#rvV,#rvW,#rvX,#rvY,#rvZ,#rv1,#rv2,#rv3,#rv4,body) #sheet .frp.sf.fc.rwd '
css = P + '.fc-tp .frp-lr .srl-s{padding:0!important;background:none!important;color:#14213D!important;font-size:15px!important}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* rollvotes css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('rollvotes ok')
