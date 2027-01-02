"""Photo Bank banner for a player with no photos, from Larry's second picture (Jan 2 2027, 18:47; replaces the navy one from 18:34): the Photo Bank tab, a cream card
with a gold edge, the photo + coins picture, "Your photos earn coins" and a navy "+ Add Photo". Tapping the card or its tab adds a photo. Players with photos keep the jar."""
import sys, os, base64
src, dst = sys.argv[1:3]
s = open(src, encoding='utf8').read()
here = os.path.dirname(os.path.abspath(__file__))
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
IMG = 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(here, 'assets/photocoins.webp'), 'rb').read()).decode()
R("    if (g && /^Add|^Start/.test(g.t || '')) { const r = g.p ?", "    if (!(S.photos || []).length && g && /^Add|^Start/.test(g.t || '')) return { k: 'add', cls: 'rose pbn', fan: [], t: 'Your photos<br>earn coins', s: '', go: '<i>+</i>Add Photo', gc: 'navy', act: () => { if (window.__addAny) window.__addAny(); else old(); } }; /* bankbanner */\n    if (g && /^Add|^Start/.test(g.t || '')) { const r = g.p ?")
# anywhere on the banner, or its tab, adds a photo (the words used to open an empty jar)
R("if (/Add your first photo/.test(t)) {", "{ const c = document.querySelector('#eaCard.pbn'), b = c && c.querySelector('.ea-go'); if (b && (x === c || x.classList.contains('pb-tab'))) { if (!b.contains(e.target)) { e.preventDefault(); e.stopImmediatePropagation(); b.click(); } return; } } if (/Add your first photo/.test(t)) {")
R("e.target.closest('button, a, [role=button]') && /^\\s*Add\\s*$/", "e.target.closest('button, a, [role=button]') && /^\\s*\\+?\\s*Add( Photo)?\\s*$/")
H = "html:is(#cgA,#cgB,#cgC,#cgD,#cgE,#cgF,#cgG,#cgH,#cgQ,#cgR,#cgT,html) body:is(#cgI,#cgJ,#cgK,#cgL,#cgM,#cgN,#cgO,#cgP,#cgS,body) "
C = H + "#shell #judge #eaCard.pbn"
css = (C + "{left:9px!important;right:9px!important;height:76px!important;min-height:76px!important;max-height:76px!important;padding:0 10px 0 11px!important;gap:8px!important;border:0!important;border-radius:20px!important;"
  "background:linear-gradient(#FFFDF8,#FFF8E9)!important;box-shadow:inset 0 0 0 2px #FFF1CF,0 0 0 2px #EDBE4E,0 0 0 2.8px #D49A2A,0 7px 12px -4px rgba(20,33,61,.4)!important;box-sizing:border-box!important}"
  + C + " .ea-fan{flex:0 0 78px!important;width:78px!important;height:64px!important;background:url(" + IMG + ") center/contain no-repeat;transform:none!important;margin:0!important;filter:drop-shadow(0 2px 2px rgba(60,45,20,.35))}"
  + C + " .ea-tx{align-items:center!important;text-align:center!important}"
  + C + " .ea-tx b{font:900 20px/1.13 Fraunces,serif!important;color:#1E2F55!important;white-space:nowrap!important;display:block!important;text-align:center!important}"
  + C + " .ea-tx small{display:none!important}"
  + C + " .ea-go{flex:0 0 auto!important;width:auto!important;min-width:0!important;height:42px!important;min-height:42px!important;padding:0 12px!important;flex-direction:row!important;gap:5px!important;border:0!important;border-radius:14px!important;"
  "background:linear-gradient(#24539A,#1B4484 55%,#173B76)!important;box-shadow:inset 0 0 0 1.5px #163A75,0 5px 0 #0C2350!important;color:#fff!important;font:900 16.5px/1 \"Nunito Sans\",sans-serif!important;white-space:nowrap!important;text-shadow:none!important}"
  + C + " .ea-go i{font:900 21px/1 \"Nunito Sans\",sans-serif;font-style:normal}"
  + "@media (max-width:380px){" + C + " .ea-fan{flex-basis:66px!important;width:66px!important}" + C + "{gap:7px!important;padding:0 8px!important}" + C + " .ea-tx b{font-size:18px!important}" + C + " .ea-go{font-size:15px!important;padding:0 10px!important}}")
i = s.rfind('</body>'); s = s[:i] + '<style>/* bankbanner css */' + css + '</style>' + s[i:]
open(dst, 'w', encoding='utf8').write(s); print('bankbanner ok')
