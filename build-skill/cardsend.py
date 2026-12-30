"""The cards come at the end of the day (Dec 30, 21:01, Larry: "Pack cards should come at end"). Runs last, after journey.py.
usage: python3 cardsend.py in.html out.html
- The Free Roll mission no longer pays Poison and Reverse on the spot; any photo pays 50 coins instead.
- Day complete pays 500 coins, a Poison, a Reverse and the card pack (opens after "Collect"). The results list them."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* cardsend */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("Today: ${c}. Any photo wins you<br>a Poison and a Reverse.", "Today: ${c}.<br>Any photo earns you 50 coins.")
R("if (x === 'roll') { setTimeout(cards, 350); return; }", "/* cardsend */ if (x === 'roll') { pay(50); if (at === 'judge') okCard('Photo added!', '+50 coins', 1900); else toast('Photo added · +50 coins'); return; }")
R("d.fin = 1; ownT = Date.now(); m.open", "d.fin = 1; { const b = window.__DC.bag(); b.psn = Math.min(5, (b.psn || 0) + 1); b.rev = Math.min(5, (b.rev || 0) + 1); d.pk = window.__albMore && window.__albMore() ? 1 : 0; } ownT = Date.now(); m.open")
R("""${row('Day complete', FIN)}<li class="t">""", """${row('Day complete', FIN)}<li class="cd"><span>Your cards</span><b>${d.pk && window.__MCX ? `<img src="${window.__MCX.wrap}" alt="Card pack">` : ''}<img src="${window.__DC.IM.psn}" alt="Poison"><img src="${window.__DC.IM.rev}" alt="Reverse"></b></li><li class="t">""")
P = 'html:is(#ceA,#ceB,#ceC,#ceD,#ceE,#ceF,#ceG,#ceH,#ceI,#ceJ,html) body:is(#ceK,#ceL,#ceM,#ceN,#ceO,#ceP,#ceQ,#ceR,#ceS,body) '
i = s.rfind('</body>'); s = s[:i] + '<style>/* cardsend css */' + P + '#coach .dz li.cd{padding:3px 2px}' + P + '#coach .dz li.cd img{display:block;width:auto!important;height:40px!important;border-radius:5px}</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('cardsend ok')
