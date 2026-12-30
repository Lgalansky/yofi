"""Daily Quiz icon in the duel style, and the card pack on its own (Dec 30, 21:40, Larry: "The cards don't have weapon now they earned in voting", "I need a icon for daily quiz that aligns duels and the other icons"). Runs last, after losscash.py.
usage: python3 quizcard.py in.html out.html
- The Daily Quiz mission shows art/quiz-tile.jpg (navy, neon blue frame, the quiz host, cream lettering) on the journey, the Vote bar, the reel and the pop.
- Day complete pays 500 coins and the card pack only. Poison and Reverse come from voting (85% accuracy, potion.py), so they are gone from the pay, the results and the end of the road."""
import sys, base64, os
s = open(sys.argv[1], encoding='utf8').read()
if '/* quizcard */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
IMG = base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art/quiz-tile.jpg'), 'rb').read()).decode()
R("quiz: { st: 'Daily Quiz', img: () => window.__qzHead,", "/* quizcard */ quiz: { st: 'Daily Quiz', img: () => QZT,")
R("    const DS = {\n", f"    const QZT = 'data:image/jpeg;base64,{IMG}';\n    const DS = {{\n")
R("{ const b = window.__DC.bag(); b.psn = Math.min(5, (b.psn || 0) + 1); b.rev = Math.min(5, (b.rev || 0) + 1); d.pk =", "{ d.pk =")
R("""<li class="cd"><span>Your cards</span><b>${d.pk && window.__MCX ? `<img src="${window.__MCX.wrap}" alt="Card pack">` : ''}<img src="${window.__DC.IM.psn}" alt="Poison"><img src="${window.__DC.IM.rev}" alt="Reverse"></b></li>""", """${d.pk && window.__MCX ? `<li class="cd"><span>Card pack</span><b><img src="${window.__MCX.wrap}" alt=""></b></li>` : ''}""")
R("""<img class="a" src="${window.__DC.IM.psn}" alt=""><img class="c" src="${window.__DC.IM.rev}" alt=""><img class="b" src="${(window.__PK""", """<img class="b" src="${(window.__PK""")
assert 'Then cards and ' in s; s = s.replace('Then cards and ', 'Then a card pack and ')
open(sys.argv[2], 'w', encoding='utf8').write(s); print('quizcard ok')
