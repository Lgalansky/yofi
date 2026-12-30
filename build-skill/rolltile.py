"""Shorter New Photo Daily Free Roll (Dec 31, 09:53, Larry: "Remove not today next mission. Remove 4th to 20th. In initial pop only show the tile no ribbon and button text and button"). Runs after rollname.py.
usage: python3 rolltile.py in.html out.html
- The mission shows only the trophy tile; tapping it (or the mission bar) opens the Free Roll page. The ribbon pop with text and a button is gone.
- Every upright mission tile keeps its shape on "Tap to open".
- "Not today, next mission" is gone from the page; Skip stays on the mission bar.
- Only the top 3 win: the 4th to 20th line, wording and 50 coin payout are gone."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* rolltile */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
i = s.index('function rollPop(again) {'); j = s.index('\n', i); assert s[i:j].endswith('popX(vote); }')
s = s[:i] + "/* rolltile */ function rollPop() { window.__frPage(); }" + s[j:]
R("const mr = !inP && window.__mrOn && window.__mrOn('fr'), foot", "const mr = 0, foot")
R("<p>Plus coins for 4th–20th place</p>", "")
R("Most stars at 8 PM win: top 3 win cash, 4th–20th win coins", "Most stars at 8 PM win. The top 3 share $100")
R("v.insertAdjacentHTML('beforeend', '<p class=\"fc-nt\">4th to 20th win 50 coins each</p>');", "")
R("win $50, $30 and $20, and 4th to 20th win 50 coins each.", "win $50, $30 and $20.")
R("+ coins for 4th to 20th", "Top 3 win cash")
R("<div><small>4th–20th</small><b>50 <i class=\"frp-c\"></i> <i>each</i></b></div>", "")
R("c: ok && rk && rk <= 20 ? 50 : 0 }", "c: 0 }")
# upright mission tiles stand upright on "Tap to open" (the reel window's wide frame left dark gaps at the sides)
R('<img class="rc dlvi" src="${D.img}" alt="">', '<img class="rc dlvi" src="${D.img}" alt="" onload="this.naturalWidth<this.naturalHeight*.9&&this.classList.add(\'dlvp\')">')
P = 'html:is(#rtA,#rtB,#rtC,#rtD,#rtE,#rtF,#rtG,#rtH,#rtI,#rtJ,html) body:is(#rtK,#rtL,#rtM,#rtN,#rtO,#rtP,#rtQ,#rtR,#rtS,body) #shell '
css = ''.join(P + '.dlv-o.' + c + ' .dlv-t.ls-one:has(.dlvp){width:52px!important;height:66px!important;margin:-24px 0 0 2px!important}' for c in ('tt-w', 'tt-go'))
i = s.rfind('</body>'); s = s[:i] + '<style>/* rolltile css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('rolltile ok')
