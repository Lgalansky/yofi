"""Guard has no win-back on it (Jan 2 2027, 20:04, Larry: "Why is winning back on guard").
With nothing to guard (no photos, or your only photo is with a rival) Guard says so and offers "Add a photo": straight to the camera roll, and back to Guard after."""
import sys
src, dst = sys.argv[1:3]
s = open(src, encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
NX = """<div class="gh-nx">${window.__shieldSvg(104)}<h2>Nothing to guard yet</h2><p>Add a photo and get it to 80.<br>Then nobody can grab it.</p><button class="rv-btn navy" data-rvadd>Add a photo</button></div>"""
a = s.index("${L.length && !L2.length ? (h => h ? `<div class=\"gh-w\">"); b = s.index(": L.length ? `${held && 0", a)
assert b - a < 400
s = s[:a] + "${!L2.length ? `/*gx*/` ".replace('/*gx*/', NX) + s[b:]
R("""'<div class="gh-w"><b>Add a photo to start earning</b><button class="rv-btn navy" data-rvadd>Add a photo</button></div>'}${window.__gaRow""", "''}${window.__gaRow")
R("if(b.closest('.hs')&&window.__addRoll", "if(b.closest('.hs,.gh-nx')&&window.__addRoll")
R("if (t.closest('.hs [data-rvadd], .hs [data-imp]')) { B = { h: RV.h,", "if (t.closest('.hs [data-rvadd], .hs [data-imp], .gh-nx [data-rvadd]')) { const gd = !!t.closest('.gh-nx'); B = { gd, h: RV.h,")
R("nd: (() => { try { const x = curT()", "nd: gd ? null : (() => { try { const x = curT()")
R("RV.h = b.h; RV.t = b.t; RV.mode = b.mode; RV.fx = null; RV.me = n ? n.id : null; window.__rvOpen('pick'); }, 450);", "if (b.gd) { window.__rvOpen('guard'); return; } RV.h = b.h; RV.t = b.t; RV.mode = b.mode; RV.fx = null; RV.me = n ? n.id : null; window.__rvOpen('pick'); }, 450);")
R("n.data = n.data.replace(x, 'Back to the grab');", "n.data = n.data.replace(x, B && B.gd ? 'Back to Guard' : 'Back to the grab');")
H = "html:is(#cgA,#cgB,#cgC,#cgD,#cgE,#cgF,#cgG,#cgH,#cgQ,#cgR,#cgT,html) body:is(#cgI,#cgJ,#cgK,#cgL,#cgM,#cgN,#cgO,#cgP,#cgS,body) .gh-nx"
css = (H + "{margin:26px 0 16px;padding:0 18px 20px;border-radius:26px;background:#FFFCF4;box-shadow:0 0 0 2px #EFDDBB,0 4px 0 #E3D3A6,0 10px 18px -8px rgba(20,33,61,.35);text-align:center}"
  + H + ">svg," + H + ">img{display:block;width:104px;height:104px;margin:0 auto;position:relative;top:-18px;margin-bottom:-10px;filter:drop-shadow(0 5px 6px rgba(20,33,61,.3))}"
  + H + " h2{margin:0;font:900 27px/1.15 Fraunces,Georgia,serif;color:#14213D}" + H + " p{margin:8px 0 16px;font:800 17.5px/1.35 'Nunito Sans',sans-serif;color:#1E2F55}" + H + " .rv-btn{width:100%;margin:0}")
i = s.rfind('</body>'); s = s[:i] + '<style>/* guardempty css */' + css + '</style>' + s[i:]
open(dst, 'w', encoding='utf8').write(s); print('guardempty ok')
