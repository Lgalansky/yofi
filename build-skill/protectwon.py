"""After winning a photo back: "Protect Lake" (Jan 2 2027, 20:13 mock-up, 20:29 go-ahead). It opens that photo's Improve screen; the card shows its score and 80 as medals (Larry, 21:53: "The 58 should be a medal. And 80").
A photo that is already safe (80+ or holding a shield) keeps "View in Gallery". No price on the button: one improvement does not buy full protection."""
import sys
src, dst = sys.argv[1:3]
s = open(src, encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const mine = won || lost ? `<div class=\"hs-fin\"><b>", "const plP = won && back ? (S.photos || []).find(x => x.id === t.back.id && x.s && x.s.total < 80 && !x.shield) : null, plN = plP ? (/^my photo$/i.test(alName(plP)) || alName(plP).length > 11 ? '' : esc(alName(plP))) : ''; /* protectwon */\n    const mine = plP ? `<div class=\"hs-fin pw\"><span class=\"imk-m\"><b>${plP.s.total}</b></span><svg class=\"ar\" viewBox=\"0 0 24 20\" aria-hidden=\"true\"><path d=\"M2 7h10V1l10 9-10 9v-6H2z\"/></svg><span class=\"imk-m\"><b>80</b></span><i></i><p>Then nobody can grab it again</p></div>` : won || lost ? `<div class=\"hs-fin\"><b>")
R("const btn = won ? `<button class=\"hs-go\" data-hsgal=", "const btn = plP ? `<button class=\"hs-go\" data-pw=\"${plP.id}\">Protect ${plN || 'your photo'}</button><button class=\"hs-l\" data-vote>Back to voting</button>` : won ? `<button class=\"hs-go\" data-hsgal=")
R("g.querySelectorAll('[data-hsgal]').forEach(b => b.onclick = () => { const id", "g.querySelectorAll('[data-pw]').forEach(b => b.onclick = () => { const p = (S.photos || []).find(x => x.id === b.dataset.pw); RV.fx = null; RV.mode = null; if (p) window.__toImp(p); }); g.querySelectorAll('[data-hsgal]').forEach(b => b.onclick = () => { const id")
# the Improve button with its price stays on one line (500 wrapped after a loss)
R("up = top ? `<button class=\"hs-go\" data-imp=", "up = top ? `<button class=\"hs-go${(n => n > 8 ? ' pl2' : ' pl1')(/^my photo$/i.test(alName(top)) ? 10 : Math.min(11, alName(top).length))}\" data-imp=")
H = "html:is(#cgA,#cgB,#cgC,#cgD,#cgE,#cgF,#cgG,#cgH,#cgQ,#cgR,#cgT,html) body:is(#cgI,#cgJ,#cgK,#cgL,#cgM,#cgN,#cgO,#cgP,#cgS,body) .hs-fin.pw"
css = (H + "{flex-direction:row!important;gap:9px!important;padding:0 16px!important;white-space:normal!important}"
  + H + " .imk-m{flex:none;display:block!important;width:46px!important;height:57px!important;margin:4px 0 0!important}" + H + " .imk-m>b{font:900 20px/1 Fraunces,Georgia,serif!important;gap:0!important}"
  + H + " .ar{flex:none;width:24px;height:20px;fill:#FFB31A;stroke:#C77F0A;stroke-width:1.5;stroke-linejoin:round}"
  + H + ">i{flex:none;width:2px;height:40px;border-radius:2px;background:#E7CFA0;margin:0 4px}"
  + H + " p{flex:1;min-width:0;margin:0;font:900 18px/1.22 'Nunito Sans',sans-serif;color:#0E1550;text-align:left;text-wrap:balance}")
B2 = H.replace('.hs-fin.pw', '.hs-go')
css += B2 + '.pl1{white-space:nowrap!important;font-size:24px!important}' + B2 + '.pl2{white-space:nowrap!important;font-size:20px!important}' + B2 + ' .wb-pr{margin-left:10px!important;padding-left:10px!important}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* protectwon css */' + css + '</style>' + s[i:]
open(dst, 'w', encoding='utf8').write(s); print('protectwon ok')
