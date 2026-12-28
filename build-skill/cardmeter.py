"""The accuracy meter in My Duel Cards, and the same words in the Voting accuracy pop (Dec 28, 12:07-12:14, Larry: "Not clear what 85 perc is", "Maybe show accuracy meter", "I like 85 perc and the voting stats"). Runs last, after topten.py.
usage: python3 cardmeter.py in.html out.html
- My Duel Cards: a small dial with the player's accuracy, what to reach and what that means in votes. Replaces the purple bar there.
- Voting accuracy pop: "Win a Poison at 85%", purple bar, "Get 17 of your last 20 right"."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* cardmeter */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
R("box(k, `Win a ${D.NM[k]} at ${PNEED / WIN * 100}%`, Math.min(100, ok / PNEED * 100), `${ok} of ${PNEED} right picks`)", "box(k, `Win a ${D.NM[k]} at ${PNEED / WIN * 100}%`, Math.min(100, ok / PNEED * 100), `Get ${PNEED} of your last ${WIN} right`)")
R("panel: () => pPanel(hist().reduce((a, b) => a + (b ? 1 : 0), 0)),","""panel: () => { /* cardmeter */ const D = window.__DC, h = hist(), v = pct(h), ok = h.reduce((a, b) => a + (b ? 1 : 0), 0), k = pK(), w = pLeft(), few = h.length < WIN;
    const t = !k ? 'You have 2 of each card' : few ? `Vote ${WIN - h.length} more times to start` : w ? `Next: a ${D.NM[k]}, after ${w} more vote${w === 1 ? '' : 's'}` : `Reach ${PNEED / WIN * 100}% to win a ${D.NM[k]}`, l = !k ? 'Use one in a coin duel to win more.' : few ? `Then ${PNEED} right out of ${WIN} wins` : w ? `Be at ${PNEED / WIN * 100}% or more to win it` : `Get ${PNEED} of your last ${WIN} right`;
    return `<div class="wam"><div class="wad">${dial('wa', v)}<b>${v}%</b></div><span><em>Your voting accuracy</em><b>${t}</b><small>${l}</small></span></div>`; },""")
P='html:is(#mtA1,#mtB1,#mtC1,#mtD1,#mtI1,#mtJ1,#mtM1,#mtO1,#mtQ1,#mtS1,html) body:is(#mtE1,#mtF1,#mtG1,#mtH1,#mtK1,#mtL1,#mtN1,#mtR1,#mtT1,body) #wpn '
css='\n'.join(P+r for r in ['.wam{display:flex;align-items:center;gap:14px;padding:12px 14px;border-radius:18px;background:#EEF4FF;box-shadow:inset 0 0 0 1.5px #A9C3F5;text-align:left}','.wad{flex:none;width:104px;text-align:center}','.wad .mtd{display:block;width:104px;height:auto;overflow:visible}','.wad b{display:block;margin-top:5px;font:900 27px/1 "Nunito Sans",sans-serif;color:#1450D8}','.wam span{flex:1;min-width:0;display:grid;gap:5px}','.wam em{font:800 14px/1 "Nunito Sans",sans-serif;font-style:normal;color:#3A4A80}','.wam span b{font:900 18.5px/1.15 "Nunito Sans",sans-serif;color:#0B1550;text-wrap:balance}','.wam small{font:700 14px/1.25 "Nunito Sans",sans-serif;color:#1B2A62}'])
i=s.rfind('</body>');open(sys.argv[2],'w',encoding='utf8').write(s[:i]+'<style>/* cardmeter css */'+css+'</style>'+s[i:])

print('cardmeter ok')
