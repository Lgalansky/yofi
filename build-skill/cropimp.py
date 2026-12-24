"""Your photo and Improve (Dec 24, 23:48, user: "You don't need change photo as you just uploaded. We don't have crop and rotate"). Runs last, after nopush.py.
usage: python3 cropimp.py in.html out.html
- Your photo: "Change photo" is gone; "Crop or rotate" sits in its place on the photo.
- Improve: the whole photo shows (no cut-off heads), with a Crop button until the first improvement. The score stays the same after a crop.
- Improve: the ribbon and card edges are no longer cut off."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* cropimp */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
IC = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 2v15h15M2 7h15v15" fill="none" stroke="currentColor" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"/></svg>'
R('id="fvChg">Change photo</button>', 'id="fvChg">Crop or rotate</button>')
R("chg.innerHTML = '⟳ Change photo';", "chg.innerHTML = '%sCrop or rotate';" % IC)
i = s.index("    d.querySelector('#fvChg').onclick = pickFile;\n"); j = s.index("    if (S.fvGift === 1 && !P.s) d.querySelector('#fvScore').before(", i); assert j - i < 900
s = s[:i] + "    { const c = d.querySelector('#fvChg'); if (CI && P.src === P.orig) c.onclick = () => cropPage(); else c.hidden = true; } /* cropimp */\n" + s[j:]
R("function cropPage() { const im = CI;", "function cropPage(done) { const im = CI;")
R("P.src = P.orig = src; shut(); catPop(); }; }", "P.src = P.orig = src; shut(); if (done) { save(); done(); } else catPop(); }; }")
R("window.__im3Open({ p: P, el: ", "window.__im3Open({ p: P, crop: CI && P.src === P.orig ? cropPage : null, el: ", 2)
R('class="im3-spk">✦</i><img id="i3Img" src="${p.src}"', 'class="im3-spk">✦</i><img class="i3bg" src="${p.src}" alt="" aria-hidden="true"><img id="i3Img" src="${p.src}"')
R("Hold to compare</button>' : ''}</div>\n    <div class=\"im3-foot\">", "Hold to compare</button>' : ''}${IM3CTX && IM3CTX.crop && p.src === p.orig ? '<button type=\"button\" class=\"i3crop\">" + IC + "Crop</button>' : ''}</div>\n    <div class=\"im3-foot\">")
R("  const h = st.querySelector('#i3Hold'); if (h) { const img = st.querySelector('#i3Img')", "  { const c = st.querySelector('.i3crop'); if (c) { c.onclick = () => IM3CTX.crop(im3Render); const hb = st.querySelector('#i3Hold'); if (hb) [['left', '10px'], ['right', 'auto'], ['transform', 'none'], ['margin', '0']].forEach(([k, v]) => hb.style.setProperty(k, v, 'important')); } }\n  const h = st.querySelector('#i3Hold'); if (h) { const img = st.querySelector('#i3Img')")
# the green part of the bar waits until the blue part has filled
R("if (bar) { bar.style.transition = 'width 1.2s ease';", "if (bar) { const gr = bar.parentNode.querySelector('s'); if (gr) { gr.style.opacity = 0; setTimeout(() => { gr.style.transition = 'opacity .3s'; gr.style.opacity = 1; }, 2700); } bar.style.transition = 'width 1.2s ease';")
# glow-up: whole photo on a blurred copy of itself
R('<div class="im3-cmp" id="i3Cmp"><img class="a"', '<div class="im3-cmp i3w" id="i3Cmp" style="--cbg:url(\'${p.src}\')"><img class="a"')
P = 'html:is(#ciA,#ciB,#ciC,#ciD,#ciE,#ciF,#ciG,html) body:is(#ciH,#ciI,#ciJ,#ciK,#ciL,#ciM,#ciN,body)'
C = """
@ #fv .fv-card.im3p{overflow:visible!important}
@ #fv .sm-chg{display:inline-flex!important;align-items:center!important;gap:7px!important;white-space:nowrap!important} @ #fv .sm-chg[hidden]{display:none!important}
@ #fv .sm-chg svg{width:16px!important;height:16px!important;flex:none!important}
@ .im3 .im3-ph:has(.i3bg){overflow:hidden!important;isolation:isolate}
@ .im3 .im3-ph .i3bg{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;object-fit:cover!important;filter:blur(18px) brightness(.8)!important;transform:scale(1.2)!important;z-index:0!important}
@ .im3 .im3-ph:has(.i3bg) #i3Img{object-fit:contain!important;object-position:50% 50%!important;border-radius:0!important;z-index:1!important}
@ .im3 .im3-ph:has(.i3bg) .im2-vig,@ .im3 .im3-ph:has(.i3bg) .im2-warm{z-index:2!important}
@ .im3 .im3-ph .im3-hold{z-index:4!important}
@ .im3 .im3-ph:has(.i3crop) .im3-hold{left:10px!important;right:auto!important;transform:none!important}
@ .im3 .im3-cmp.i3w{isolation:isolate}
@ .im3 .im3-cmp.i3w::before{content:""!important;display:block!important;position:absolute!important;inset:0!important;z-index:0!important;background:var(--cbg) center/cover!important;filter:blur(18px) brightness(.8)!important;transform:scale(1.2)!important;opacity:1!important}
@ .im3.im3r .im3-cmp.i3w>img{object-fit:contain!important;object-position:50% 50%!important}
@ .im3 .im3-ph .i3crop{position:absolute!important;right:10px;bottom:12px;z-index:4;display:inline-flex;align-items:center;gap:6px;height:33px;padding:0 14px;border:1.500px solid rgba(255,255,255,.35);border-radius:99px;background:rgba(20,28,70,.9);color:#fff;font:900 15px/1 "Nunito Sans",sans-serif;cursor:pointer}
@ .im3 .im3-ph .i3crop svg{width:15px;height:15px} @ .im3 .im3-ph.im3-busy .i3crop{visibility:hidden}
""".replace('@ ', P + ' ')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* cropimp */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('cropimp ok')
