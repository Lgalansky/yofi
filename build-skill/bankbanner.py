"""Photo Bank banner for a player with no photos, from Larry's picture (Jan 2 2027, 18:34): navy panel with a gold edge, photo + coins picture,
"Photo Bank / Your photos earn coins" and a gold "+ Add Photo". Tapping anywhere on it adds a photo. Players with photos keep the jar."""
import sys, os, base64
src, dst = sys.argv[1:3]
s = open(src, encoding='utf8').read()
here = os.path.dirname(os.path.abspath(__file__))
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
IMG = 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(here, 'assets/photocoins.webp'), 'rb').read()).decode()
R("    if (g && /^Add|^Start/.test(g.t || '')) { const r = g.p ?", "    if (!(S.photos || []).length && g && /^Add|^Start/.test(g.t || '')) return { k: 'add', cls: 'rose pbn', fan: [], t: 'Photo Bank', s: 'Your photos earn coins', go: '<i>+</i>Add Photo', gc: 'gold', act: () => { if (window.__addAny) window.__addAny(); else old(); } }; /* bankbanner */\n    if (g && /^Add|^Start/.test(g.t || '')) { const r = g.p ?")
# anywhere on the banner adds a photo (the words used to open an empty jar)
R("if (/Add your first photo/.test(t)) {", "if (x.id === 'eaCard' && x.classList.contains('pbn')) { const b = x.querySelector('.ea-go'); if (b && !b.contains(e.target)) { e.preventDefault(); e.stopImmediatePropagation(); b.click(); } return; } if (/Add your first photo/.test(t)) {")
H = "html:is(#cgA,#cgB,#cgC,#cgD,#cgE,#cgF,#cgG,#cgH,#cgQ,#cgR,#cgT,html) body:is(#cgI,#cgJ,#cgK,#cgL,#cgM,#cgN,#cgO,#cgP,#cgS,body) "
C = H + "#shell #judge #eaCard.pbn"
css = (C + "{left:8px!important;right:8px!important;height:78px!important;min-height:78px!important;max-height:78px!important;padding:0 9px 0 10px!important;gap:8px!important;border:0!important;border-radius:20px!important;"
  "background:radial-gradient(60% 14px at 50% 0,rgba(70,190,255,.75),transparent),linear-gradient(#1C5AA0,#16468A 22%,#0F326B 58%,#08205A)!important;"
  "box-shadow:inset 0 0 0 1.5px rgba(40,140,220,.55),0 0 0 2.5px #F2B62E,0 0 0 3.5px #B97A0C,0 7px 12px -3px rgba(10,20,60,.45)!important;box-sizing:border-box!important}"
  + C + " .ea-fan{flex:0 0 68px!important;width:68px!important;height:58px!important;background:url(" + IMG + ") center/contain no-repeat;transform:none!important;margin:0!important;filter:drop-shadow(0 3px 3px rgba(0,0,20,.4))}"
  + C + " .ea-tx{gap:3px!important}"
  + C + " .ea-tx b{font:900 21px/1.1 Fraunces,serif!important;color:#fff!important;white-space:nowrap!important;display:block!important}"
  + C + " .ea-tx small{font:800 14px/1.2 \"Nunito Sans\",sans-serif!important;color:#fff!important;white-space:nowrap!important;margin:0!important;display:block!important}"
  + C + " .ea-go{flex:0 0 auto!important;width:auto!important;min-width:0!important;height:40px!important;min-height:40px!important;padding:0 10px!important;flex-direction:row!important;gap:4px!important;border:0!important;border-radius:14px!important;"
  "background:linear-gradient(#FFE07A,#FFC928 55%,#FBBE14)!important;box-shadow:inset 0 0 0 1.5px #E8A317,0 5px 0 #D08A08!important;color:#0B1238!important;font:900 16px/1 \"Nunito Sans\",sans-serif!important;white-space:nowrap!important;text-shadow:none!important}"
  + C + " .ea-go i{font:900 20px/1 \"Nunito Sans\",sans-serif;font-style:normal}"
  + H + "#shell:has(#judge #eaCard.pbn) .pb-tab{opacity:0!important;pointer-events:none!important}"
  + H + "#shell:has(#judge #eaCard.pbn) #rlSnd{margin-top:-9px!important}"
  + "@media (max-width:380px){" + C + " .ea-fan{flex-basis:54px!important;width:54px!important}" + C + "{gap:7px!important;padding:0 8px!important}" + C + " .ea-tx b{font-size:19px!important}" + C + " .ea-tx small{font-size:12.8px!important}" + C + " .ea-go{font-size:14.5px!important;padding:0 9px!important}}")
i = s.rfind('</body>'); s = s[:i] + '<style>/* bankbanner css */' + css + '</style>' + s[i:]
open(dst, 'w', encoding='utf8').write(s); print('bankbanner ok')
