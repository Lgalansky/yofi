"""Best of Category: see your own stars before you play (Dec 30, 08:33, screenshot, "It's not clear how many stars I have when I challenge ... Is there a how it works"). Runs last, after landmid.py.
usage: python3 mystars.py in.html out.html
- Your photo carries the same star badge as the rival's (it showed the photo's score, 78, next to the rival's stars).
- The panel's heading says where you stand: "You have 3 ⭐ · 5 more for the top 10", or "You're 4th with 12 ⭐ · about $52". It replaces "Win the trophy and earn stars".
- How to play now explains stars: a win is 1 ⭐, a loss keeps your stars, and at midnight the top 10 share the jackpot with 30% to 1st. Rules are unchanged."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* mystars css */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const starLine = BC.line(L);", "const starLine = BC.line(L), sr = BC.rank(L), sl = sr.on ? starLine : `You have ${sr.y} ⭐ · ${sr.need} ${sr.y ? 'more for' : 'to reach'} the top 10`;")
R('<div class="pj-st"><span class="pj-stars">${stars}</span>', '<div class="pj-st" data-n="${sr.y}" data-l="${sl}"><span class="pj-stars">${stars}</span>')
R("if (st) st.remove();\n    const panel", "const sc = vs.querySelector('.pj-me .pj-sc'), sn = st && st.dataset.n, sl = st && st.dataset.l; if (sc && sn != null) { sc.className = 'pj-hs pj-mh'; sc.textContent = `★ ${sn}`; sc.setAttribute('aria-label', `You have ${sn} stars today`); }\n    if (st) st.remove();\n    const panel")
R('<h3 class="stj-h">Win the trophy and earn stars</h3>', '<h3 class="stj-h">${sl || \'Win the trophy and earn stars\'}</h3>')
R("['Your photo vs the best one in the category', 'Voters pick the better one', 'Every win is 1 ⭐. The top 10 for stars share the jackpot']", "['Your photo vs the trophy holder’s. Voters pick the winner', 'Win and you get 1 ⭐. Lose and you keep your stars', 'At midnight the top 10 for stars share the jackpot. 1st takes 30%']")
css = """
@ #sheet .pj.stj .stj-h{font-size:18px!important;white-space:nowrap}
@media (max-width:400px){ @ #sheet .pj.stj .stj-h{font-size:16.5px!important} }
"""
P = 'html:is(#prA,#prB,#prC,#prD,#prE,#prF,html) body:is(#prG,#prH,#prI,#prJ,#prK,body) '
i = s.rfind('</body>'); s = s[:i] + '<style>/* mystars css */' + css.replace('@ ', P) + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('mystars ok')
