# Skill preview (Dec 24, user approved the mock-up; Games order stays as it was): start page shows Jackpot Duels without scrolling. Today's category
#  stays big, the other six days are one row to swipe, and the jackpot cards sit right under the Free Roll button, shorter, titled "Jackpot Duels".
# Usage: python3 build-skill/startrow.py in.html out.html   (preview: after jackfirst.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* startrow */' in s: sys.exit('startrow already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
R("<small>$100 prize pool</small></span></button>` + [1, 2, 3, 4, 5, 6].map(", "<small>$100 prize pool</small></span></button><div class=\"fw-row\">` + [1, 2, 3, 4, 5, 6].map(")
R("<u>${D[q]}</u><span>${T[q]}</span></button>`; }).join('');", "<u>${D[q]}</u><span>${T[q]}</span></button>`; }).join('') + '</div>'; /* startrow */")
R("w.innerHTML = '<h2>Today’s jackpots</h2><p>Real players · winners paid at midnight</p><div class=\"ljp-row\">' +", "w.innerHTML = '<h2>Jackpot Duels</h2><p>One in every category, paid at midnight</p><div class=\"ljp-row\">' +")
R('return `<button class="ljp" data-ljp="${k}"><span class="ljp-ph"><img src="${P[', 'return `<button class="ljp" data-ljp="${k}" aria-label="${NM[k][1]} Jackpot Duel, $${Math.round(L.jp[k]).toLocaleString()}. Add your ${NM[k][1]} photo"><span class="ljp-ph"><img src="${P[')
L = 'html body #landing '
i = s.index('</head>')
s = s[:i] + '<style>/* startrow css */\n' + L + '.ca-grid .fw-row{grid-column:1/-1;display:flex;gap:9px;min-width:0;margin:0 -20px;padding:3px 20px 8px;overflow-x:auto;scroll-snap-type:x proximity;scroll-padding-left:20px;scrollbar-width:none}' + L + '.fw-row::-webkit-scrollbar{display:none}' + \
 L + '.ca-grid .fw-row .ca-t{flex:0 0 98px;width:98px;scroll-snap-align:start}' + L + '.ca-grid .fw-row .ca-t>img{height:58px;width:100%}' + L + '.ca-grid .fw-row .ca-t>span:not(.fw-pp):not(.fw-tt){padding:5px 8px;font-size:15px}' + L + '.fw-row .ca-t>u{left:5px;top:5px;padding:2px 7px;font-size:12px}' + \
 L + '.frc-go{margin:8px 0 14px}' + L + '.ca-win{margin-top:0;padding-top:10px}' + L + '.ca-win h2{font-size:1.55rem}' + L + '.ca-win .ljp-row{margin-top:4px}' + L + '.ca-win .ljp.ljp{width:58%}' + L + '.ca-win .ljp-ph{height:92px}' + L + '.ca-win .ljp-bd{padding:7px 12px 11px}' + L + '.ca-win .ljp-bd small,' + L + '.ca-win .ljp-go{display:none}' + L + '.ca-win .ljp-sub{margin:2px 0 0}' + \
 '@media (max-height:760px){' + L + '.ca-grid .fw-now{height:96px}' + L + '.ca-top{margin-bottom:0}' + L + '.ca-win .ljp-ph{height:78px}}\n</style>\n' + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('startrow ok')
