"""Winning a photo back is a grab (Jan 2 2027, 19:39-19:40, Larry: "Should it fall under the guard tab or the grab icon", "Yea preview").
- "Win Lake back" opens with the Grab tab lit. Pick a rival starts with "Zoe has Lake / Win it back". The red 1 sits on Grab while a rival has your photo. Guard only guards.
- From a grab, the Improve screen's first line says the score you need ("You need 61 or more to win Lake back"), and the link says "Back to the grab" (was "Enter original for free").
- A photo that is too low: "Milo scores 59. You need 61 or more." and the price on the Improve button."""
import sys, os, io, base64
from PIL import Image
src, dst = sys.argv[1:3]
s = open(src, encoding='utf8').read()
here = os.path.dirname(os.path.abspath(__file__))
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# ---- tabs ----
R("const g = RV.tab === 'guard' || (RV.tab === 'pick' && RV.mode === 'back'), a = window.__reelArt || {};", "const g = RV.tab === 'guard', a = window.__reelArt || {}; /* winbackgrab */")
R("""alt="">Grab</button>""", """alt="">Grab${g && heldP() ? '<i class="sh-n">1</i>' : ''}</button>""")
R("Guard${!g && window.__ghNew() ? '<i class=\"sh-n\">1</i>' : ''}</button>", "Guard</button>")
R("if (hp && RV.tab === 'guard' && S.grSeen !== heldK(hp))", "if (hp && (RV.tab === 'rivals' || (RV.tab === 'pick' && RV.mode === 'back')) && S.grSeen !== heldK(hp))")
R("RV.tab = RV.mode === 'back' ? 'guard' : 'target'; RV.mode = null; return RV.tab === 'guard' ? guardView() : targetView(h);", "RV.tab = RV.mode === 'back' ? 'rivals' : 'target'; RV.mode = null; return RV.tab === 'rivals' ? rivalsView() : targetView(h);")
R("window.__bbBuy(p.id, 0); else window.__rvOpen('guard'); }", "window.__bbBuy(p.id, 0); else window.__rvOpen('rivals'); }")
# the raccoon on Vote: straight to Grab when a rival has your photo /* vgrab */
R("window.__rvOpen(op || (window.__ghNew && window.__ghNew()) ? 'guard' : 'rivals'); };", "window.__rvOpen(op && !(window.__ghNew && window.__ghNew()) ? 'guard' : 'rivals'); };")
# ---- Guard: photos you still have ----
R("if (RV.tab === 'guard') return held ? hero : '';", "if (RV.tab === 'guard') return '';")
R("${L.length && !L2.length ? '' : L.length ?", "${L.length && !L2.length ? (h => h ? `<div class=\"gh-w\"><b>${esc(rvName(h.heldBy))} has ${esc(alName(h))}</b><button class=\"rv-btn navy\" data-back=\"${h.id}\">Win it back</button></div>` : '')(L.find(p => p.heldBy)) : L.length ?")
R("${held ? '<h3 class=\"rv-h3\">Protect the rest</h3>' : ", "${held && 0 ? '' : ")
# ---- Pick a rival: your own photo first ----
R("${order().length ? '' : '<p class=\"rk-no\">No rivals yet. Find one below.</p>'}", "${(S.photos || []).filter(p => p.heldBy && p.s).map(p => `<button class=\"wb-c\" data-back=\"${p.id}\"><span class=\"wb-p\"><img src=\"${p.src}\" alt=\"\">${av(p.heldBy)}</span><span class=\"wb-n\"><b>${esc(rvName(p.heldBy))} has ${esc(alName(p)).length <= 10 ? esc(alName(p)) : 'your photo'}</b><small>Home in <i data-rvtm=\"${(p.heldAt || Date.now()) + RH_MS}\">--:--:--</i></small></span><em>Win it back</em></button>`).join('')}${order().length ? '' : '<p class=\"rk-no\">No rivals yet. Find one below.</p>'}")
# ---- too low: say whose score, and the price ----
R("`You need ${t.sc >= 70 ? 71 : 61} or more to win this one.`", "`${/^my photo$/i.test(alName(me)) || mn.length > 11 ? 'Your photo' : mn} scores ${my}. You need ${t.sc >= 70 ? 71 : 61} or more.`")
R("esc(alName(top)).length <= 11 ? esc(alName(top)) : 'a photo'}</button>` : '';", "esc(alName(top)).length <= 11 ? esc(alName(top)) : 'a photo'}${(c => c ? `<u class=\"wb-pr\"><i></i>${c.toLocaleString('en-US')}</u>` : '')((() => { try { return fixCost(top) || 0; } catch (e) { return 0; } })())}</button>` : '';")
# ---- the Improve screen knows which grab it is for ----
R("imp: !!t.closest('[data-imp]'), ids:", "imp: !!t.closest('[data-imp]'), nd: (() => { try { const x = curT(), kn = (S.gkn || {})[x.sk || x.key] || 0; return { n: kn ? kn + 1 : x.sc >= 70 ? 71 : 61, src: x.back ? x.back.src : x.src, nm: x.back ? alName(x.back) : '', back: !!x.back }; } catch (e) { return null; } })(), ids:")
R("window.__hsOff = () => { B = null; };", "window.__hsOff = () => { B = null; }; window.__wbNeed = v => B && B.nd && v < B.nd.n ? B.nd : null;")
R("const ok = !B.imp && b.matches('#fv [data-keep]') ? x === 'Keep voting'", "const ok = b.matches('#fv #i3Skip') ? x === 'Enter original for free' : !B.imp && b.matches('#fv [data-keep]') ? x === 'Keep voting'")
R("""${v < 70 ? row('<i class="st-co"></i><i class="st-co"></i>', 70, `Earn ${p.g} coins per vote and play for cash`) : ''}""",
  """${(d => d ? row(`<img class="st-wb" src="${d.src}" alt="">`, d.n, d.back ? `You need ${d.n} or more to win ${/^my photo$/i.test(d.nm) || d.nm.length > 9 ? 'your photo' : `<u>${d.nm.replace(/[&<>"]/g, x => `&#${x.charCodeAt(0)};`)}</u>`} back` : `You need ${d.n} or more to grab this photo`) : v < 70 ? row('<i class="st-co"></i><i class="st-co"></i>', 70, `Earn ${p.g} coins per vote and play for cash`) : '')(window.__wbNeed && window.__wbNeed(v))}""")
im = Image.open(os.path.join(here, 'art/du-coin.webp')).convert('RGBA'); im.thumbnail((56, 56)); o = io.BytesIO(); im.save(o, 'webp', quality=86)
COIN = 'data:image/webp;base64,' + base64.b64encode(o.getvalue()).decode()
H = "html:is(#cgA,#cgB,#cgC,#cgD,#cgE,#cgF,#cgG,#cgH,#cgQ,#cgR,#cgT,html) body:is(#cgI,#cgJ,#cgK,#cgL,#cgM,#cgN,#cgO,#cgP,#cgS,body) "
W = H + ".rk .wb-c"
css = (W + "{position:relative;z-index:3;display:flex;align-items:center;gap:12px;box-sizing:border-box;width:100%;min-height:84px;margin:0 0 10px;padding:9px 12px 9px 11px;border:0;border-radius:24px;background:linear-gradient(#FFFDF8,#F3EBFF);box-shadow:inset 0 0 0 3px #7A2BC2,0 4px 0 #5A1C96,0 9px 14px -5px rgba(20,33,61,.45);text-align:left;cursor:pointer}"
  + W + " .wb-p{flex:none;position:relative;width:72px;height:62px}" + W + " .wb-p>img{position:absolute;right:0;top:0;width:58px;height:58px;object-fit:cover;border-radius:12px;border:3px solid #fff;box-shadow:0 0 0 2px #F2B62E,0 3px 6px rgba(20,33,61,.35);transform:rotate(4deg);box-sizing:border-box}"
  + W + " .wb-p>:not(img){position:absolute!important;left:-3px!important;bottom:-3px!important;width:34px!important;height:34px!important;margin:0!important;z-index:2}"
  + W + " .wb-n{flex:1;min-width:0}" + W + " .wb-n b{display:block;font:900 19px/1.15 Fraunces,Georgia,serif;color:#14213D}"
  + W + " .wb-n small{display:block;margin-top:3px;font:800 14.5px/1.2 'Nunito Sans',sans-serif;color:#5A1C96;white-space:nowrap}" + W + " .wb-n i{font-style:normal;font-variant-numeric:tabular-nums}"
  + W + " em{flex:none;padding:12px 13px 13px;border-radius:99px;background:linear-gradient(#5C8BFF,#1746D1 55%,#0F33A8);box-shadow:inset 0 2px 2px rgba(255,255,255,.55),0 4px 0 #0A2580;font:900 16px/1 Fraunces,Georgia,serif;font-style:normal;color:#fff;white-space:nowrap}"
  + H + ".hs-go .wb-pr{display:inline-flex;align-items:center;gap:6px;margin-left:13px;padding-left:13px;border-left:2px solid rgba(160,100,0,.45);text-decoration:none;line-height:1}" + H + ".hs-go .wb-pr i{width:25px;height:25px;background:url(" + COIN + ") center/contain no-repeat}"
  + H + ".im3.sti .st-box .st-wb{width:46px;height:46px;object-fit:cover;border-radius:10px;border:3px solid #fff;box-sizing:border-box;box-shadow:0 0 0 2px #F2B62E,0 3px 5px rgba(20,33,61,.35);transform:rotate(-5deg)}"
  + H + ".im3.sti .st-box p u{text-decoration:none;font-style:italic;color:#8E2530}")
i = s.rfind('</body>'); s = s[:i] + '<style>/* winbackgrab css */' + css + '</style>' + s[i:]
open(dst, 'w', encoding='utf8').write(s); print('winbackgrab ok')
