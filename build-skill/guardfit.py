"""Guard rows fit when you can't afford to improve (Dec 30, 10:04, screenshot). Runs last, after loginsso.py.
usage: python3 guardfit.py in.html out.html
- "Improve" you can't afford became "Vote to earn 1,425 more" even on Guard's small button, squashing the name to one letter per line. There it is now a blue "Vote" with "Need 1,425 more" (that photo's own price) under the points line.
- The coin in every "Vote to earn ..." button is Yofi's gold coin, not the phone's emoji. The Grab/Guard background picture fades out instead of stopping at a hard edge."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* guardfit */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("else { const t = b.classList.contains('gx-i') ? `${need.toLocaleString('en-US')} to go` : `🗳 Vote to earn ${need.toLocaleString('en-US')} more 🪙`; if (b.textContent !== t) b.textContent = t; } return; }", "else lab(b, need, g); return; }")
R("b.dataset.nc = b.innerHTML; b.textContent = `🗳 Vote to earn ${need} more 🪙`; b.classList.add('nc-btn'); }); }", "b.dataset.nc = b.innerHTML; lab(b, need, g); b.classList.add('nc-btn'); }); }")
R("if (!short) { b.innerHTML = b.dataset.nc; delete b.dataset.nc; b.classList.remove('nc-btn'); }", "if (!short) { b.innerHTML = b.dataset.nc; delete b.dataset.nc; delete b.dataset.nt; b.classList.remove('nc-btn'); const x = b.classList.contains('sh-im') && b.parentNode.querySelector('.gd-n'); if (x) x.remove(); }")
R("  function scan() { if (!S || !S.user) return; const c = cheapest()", """  /* guardfit */ const NF = v => v.toLocaleString('en-US'), CO = '<i class="gm-coin"></i>';
  function lab(b, need, g) { const im = b.classList.contains('sh-im'); let t = b.classList.contains('gx-i') ? `${NF(need)} to go` : im ? 'Vote' : `🗳️ Vote to earn ${NF(need)} more ${CO}`;
    if (im) { const p = (S.photos || []).find(x => x.id === b.dataset.imp), box = b.parentNode.querySelector('.gh-n'); let own = need; try { if (p) own = Math.max(1, fixCost(p) - g); } catch (e) {}
      if (box) { let x = box.querySelector('.gd-n'); if (!x) { x = document.createElement('small'); x.className = 'gd-n'; box.appendChild(x); } if (x.dataset.v !== String(own)) { x.dataset.v = own; x.innerHTML = `Need ${NF(own)} more ${CO}`; } } }
    if (b.dataset.nt !== t) { b.dataset.nt = t; b.innerHTML = t; } }
  function scan() { if (!S || !S.user) return; const c = cheapest()""")
R("html body .rv-fun,html body #dp{background:url(${L})", "html body .rv-fun{background:linear-gradient(rgba(182,216,242,0) 55%,#B6D8F2 98%) 0 0/100% 404px no-repeat,url(${L}) left -6px top -4px/auto 400px no-repeat,url(${Rr}) right -10px top 40px/auto 360px no-repeat,linear-gradient(#5D9FF2 0,#8CC2F0 290px,#CFE5F3 470px,#F8F1E4 640px) !important}html body #dp{background:url(${L})")
P = "html:is(#gfA,#gfB,#gfC,#gfD,#gfE,#gfF,#gfG,#gfH,#gfQ,#gfR,html) body:is(#gfI,#gfJ,#gfK,#gfL,#gfM,#gfN,#gfO,#gfP,#gfS,body) "
CSS = '<style>/* guardfit */\n' + P + '.gh-r .rv-btn.sh-im.nc-btn{min-width:92px;background:linear-gradient(#3F85FF,#1558EA 55%,#0A3FC4)!important;color:#fff!important;box-shadow:inset 0 2px 0 rgba(255,255,255,.4),0 4px 0 #0A2F92!important;text-shadow:0 2px 0 rgba(8,30,110,.5)!important}\n' + P + '.nc-btn .gm-coin,' + P + '.gd-n .gm-coin{width:20px;height:20px;margin:0 0 0 3px;vertical-align:-4px;flex:none}\n' + P + '.gd-n .gm-coin{width:16px;height:16px;vertical-align:-3px}\n' + P + '.gh-n .gd-n{white-space:nowrap}\n</style>\n'
i = s.rfind('</body>'); s = s[:i] + CSS + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('guardfit ok')
