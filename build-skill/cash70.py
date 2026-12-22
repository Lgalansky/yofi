# Skill preview (user on a call, Dec 22: "we can force it to go 70. And you improve it, and then goes back to the cash [duel]"):
#  "Improve Milo to 70" on the cash Photo Duel page now returns there. At 70 the glow-up says "Ready for cash!" with "Back to my cash duel";
#  if one improvement isn't enough you stay on Improve and the way back is kept. Leaving the Improve screen drops it.
#  Usage: python3 build-skill/cash70.py build-skill/preview.html   (run after frfirst.py)
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
R("        onGo: () => { closeSheet(); window.__needGo(); } });\n    return true; }",
  "        onGo: () => { closeSheet(); window.__cash70(m); window.__needGo(); } });\n    return true; }")
R("let IM3RET = null;\n", """let IM3RET = null;
window.__cash70 = p => { const back = () => { IM3RET = null; try { go('judge'); } catch (e) {} window.__h2hMe = p.id; window.__dxCur = 'cash'; setTimeout(() => { try { h2hSheet(); } catch (e) {} }, 280); };
  IM3RET = { cash: 1, pid: p.id, at: Date.now(), label: 'Cash duel', go: back }; };
setInterval(() => { try { if (IM3RET && IM3RET.cash && Date.now() - IM3RET.at > 1500 && $('#panes').dataset.at !== 'studio') IM3RET = null; } catch (e) {} }, 500);
""")
R("  const msg = up ? `<i class=\"im3-st\">", "  const C70 = !IM3CTX && IM3RET && IM3RET.cash && IM3RET.pid === p.id ? IM3RET : null, rdy = C70 && v1 >= CFG.QUALIFY; /* cash70 */\n  const msg = rdy ? '<i class=\"im3-st\">✦</i>Ready for cash!<i class=\"im3-st\">✦</i>' : up ? `<i class=\"im3-st\">")
R("<p class=\"im3-pay\"><i class=\"im3-coin\"></i>${!up && next ?", "<p class=\"im3-pay\">${rdy ? `${nm} can play cash duels now` : ''}<i class=\"im3-coin\" ${rdy ? 'hidden style=\"display:none\"' : ''}></i>${rdy ? '' : !up && next ?")
R("${IM3CTX && IM3CTX.useLabel ? IM3CTX.useLabel : 'Use improved photo'}</span></button><button class=\"im3-lk\" id=\"i3Keep\">", "${rdy ? 'Back to my cash duel' : C70 ? 'Keep improving' : IM3CTX && IM3CTX.useLabel ? IM3CTX.useLabel : 'Use improved photo'}</span></button><button class=\"im3-lk\" id=\"i3Keep\">")
R("st.querySelector('#i3Use').onclick = () => { if (up && window.__lvPop)", "st.querySelector('#i3Use').onclick = () => { if (rdy) { IM3RES = null; save(); try { paintEnhBadge(); } catch (e) {} C70.go(); return; } if (up && window.__lvPop)")
open(p, 'w', encoding='utf-8').write(s); print('cash70 ok')
