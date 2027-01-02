"""After winning a photo back: "Protect Lake" (Jan 2 2027, 20:13 mock-up, 20:29 go-ahead). It opens that photo's Improve screen; the card says its score and what 80 does.
A photo that is already safe (80+ or holding a shield) keeps "View in Gallery". No price on the button: one improvement does not buy full protection."""
import sys
src, dst = sys.argv[1:3]
s = open(src, encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const mine = won || lost ? `<div class=\"hs-fin\"><b>", "const plP = won && back ? (S.photos || []).find(x => x.id === t.back.id && x.s && x.s.total < 80 && !x.shield) : null, plN = plP ? (/^my photo$/i.test(alName(plP)) || alName(plP).length > 11 ? '' : esc(alName(plP))) : ''; /* protectwon */\n    const mine = plP ? `<div class=\"hs-fin pw\">${window.__shieldSvg(50)}<span><b>${plN || 'Your photo'} scores ${plP.s.total}</b><small>At 80, nobody can grab it again.</small></span></div>` : won || lost ? `<div class=\"hs-fin\"><b>")
R("const btn = won ? `<button class=\"hs-go\" data-hsgal=", "const btn = plP ? `<button class=\"hs-go\" data-pw=\"${plP.id}\">Protect ${plN || 'your photo'}</button><button class=\"hs-l\" data-vote>Back to voting</button>` : won ? `<button class=\"hs-go\" data-hsgal=")
R("g.querySelectorAll('[data-hsgal]').forEach(b => b.onclick = () => { const id", "g.querySelectorAll('[data-pw]').forEach(b => b.onclick = () => { const p = (S.photos || []).find(x => x.id === b.dataset.pw); RV.fx = null; RV.mode = null; if (p) window.__toImp(p); }); g.querySelectorAll('[data-hsgal]').forEach(b => b.onclick = () => { const id")
# the Improve button with its price stays on one line (500 wrapped after a loss)
R("up = top ? `<button class=\"hs-go\" data-imp=", "up = top ? `<button class=\"hs-go${(n => n > 8 ? ' pl2' : ' pl1')(/^my photo$/i.test(alName(top)) ? 10 : Math.min(11, alName(top).length))}\" data-imp=")
H = "html:is(#cgA,#cgB,#cgC,#cgD,#cgE,#cgF,#cgG,#cgH,#cgQ,#cgR,#cgT,html) body:is(#cgI,#cgJ,#cgK,#cgL,#cgM,#cgN,#cgO,#cgP,#cgS,body) .hs-fin.pw"
css = H + "{flex-direction:row!important;gap:13px!important}" + H + ">svg," + H + ">img{flex:none;width:50px;height:50px}" + H + " span{text-align:left}" + H + " b{display:block!important;font-size:21px!important}" + H + " small{display:block!important;margin-top:5px;font-size:16.5px!important}"
B2 = H.replace('.hs-fin.pw', '.hs-go')
css += B2 + '.pl1{white-space:nowrap!important;font-size:24px!important}' + B2 + '.pl2{white-space:nowrap!important;font-size:20px!important}' + B2 + ' .wb-pr{margin-left:10px!important;padding-left:10px!important}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* protectwon css */' + css + '</style>' + s[i:]
open(dst, 'w', encoding='utf8').write(s); print('protectwon ok')
