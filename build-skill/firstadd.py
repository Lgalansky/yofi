"""First photo (Dec 24, user: "The idea is replace the add your photo with the new one"). Runs after addpage.py.
usage: python3 firstadd.py in.html out.html
After the five sign-up votes a new player gets the same Add a photo page as everyone else, with the welcome gift on a gold strip.
The theme tapped on the start page glows. X keeps voting. The old gift pop is only the fallback if the page can't open."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* firstadd */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
R("  function giftPop() {\n    const ph = (picks", "  function giftPop() { /* firstadd */ try { if (window.__addFirst && window.__addFirst({ gift: GIFT, keep })) return; } catch (e) { const d = document.querySelector('#dp.adp'); if (d) d.remove(); }\n    const ph = (picks")
R("const openRoll = () => { const a = pre;", "const isNewP = () => S.fvStage === 'gift' && (!S.user || !!S.user.guest); window.__addAny = () => addPop({});\n  const openRoll = () => { const a = pre, first = isNewP();")
# the Photo Bank's Add button on Vote opens the page too, not the Gallery
R("go: 'Add', gc: 'navy', act: old };", "go: 'Add', gc: 'navy', act: () => { if (window.__addAny) window.__addAny(); else old(); } };")
R("window.__frAdd = a && a.i === wkI() ? Date.now() : 0;", "window.__frAdd = !first && a && a.i === wkI() ? Date.now() : 0; if (first) window.__frWant = 1;")
R("gone(); try { go('judge'); } catch (e) {} } }, 60); };", "gone(); if (!first) try { go('judge'); } catch (e) {} } }, 60); };")
R("el.id = 'dp'; el.className = 'adp';", "el.id = 'dp'; el.className = (o.first = o.first || isNewP()) ? 'adp first' : 'adp';")
R("aria-label=\"Close\">✕</button></header>\n      <section class=\"wk\">", "aria-label=\"Close\">✕</button></header>${o.gift ? `<div class=\"gift\"><span aria-hidden=\"true\">🎁</span>Welcome gift<b><i class=\"gm-coin\"></i>+${o.gift} coins</b></div>` : ''}\n      <section class=\"wk\">")
R("<p>You’ll review it before uploading.</p></footer></div>`;", "<p>${o.first ? '<button type=\"button\" class=\"demo\">Use a Yofi demo photo</button>' : 'You’ll review it before uploading.'}</p></footer></div>`;")
R("el.querySelector('.x').onclick = () => { pre = null; el.remove(); };", "el.querySelector('.x').onclick = () => { pre = null; el.remove(); if (o.keep) o.keep(); }; const dm = el.querySelector('.demo'); if (dm) dm.onclick = () => { el.remove(); window.__frWant = 0; const z = window.__frDemoP && window.__frDemoP(); if (z) window.__fvDemo(z.src, z.cat, z.nm); };")
R("  function addFor(i) { const c = WKT[i];", "  window.__addFirst = o => { const i = WKT.indexOf(window.__thm), c = i >= 0 ? WKT[i] : null; return !!addPop({ first: 1, gift: o.gift, keep: o.keep, c, ask: c && ONEP[c], fr: c && i === wkI(), pre: c ? { i, cat: window.__frcOf(c)[0] } : null }); };\n  function addFor(i) { const c = WKT[i];")
R("  // the gift pop's \"Try with Milo\" becomes", "  window.__frDemoP = demo;\n  // the gift pop's \"Try with Milo\" becomes")
# a new player who closed the page and kept voting gets the same page from every add button
G = "if (!seen()) { if (S.fvStage === 'gift' && !document.querySelector('#fv')) return window.__addFirst({}); "
R("pickPhoto = function (x) { if (!seen()) return _pk(x);", "pickPhoto = function (x) { " + G + "return _pk(x); }")
R("window.__fvPick = function () { if (!seen()) return _fp();", "window.__fvPick = function () { " + G + "return _fp(); }")
R("window.yWL = function () { if (!seen()) return _yw.apply(this, arguments);", "window.yWL = function () { " + G + "return _yw.apply(this, arguments); }")
A = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #dp.adp'; a = lambda n: f'calc(var(--a)*{n})'
SER = "Fraunces,Georgia,serif;font-variation-settings:'opsz' 9"
C = f'''{A} .gift{{display:flex;align-items:center;gap:{a(8)};margin:0 0 {a(8)};padding:{a(6)} {a(14)};border-radius:{a(14)};background:linear-gradient(#FFE27A,#F8BE36);box-shadow:inset 0 0 0 1.5px #D99A12,0 3px 6px -3px rgba(150,100,0,.5);font:900 {a(19)}/1.2 {SER};color:#0B1637;animation:adG .5s cubic-bezier(.2,1.5,.4,1) both}}
{A} .gift span{{font-size:{a(20)}}}{A} .gift b{{display:flex;align-items:center;gap:{a(6)};margin-left:auto;font:900 {a(21)}/1 {SER}}}{A} .gift .gm-coin{{width:{a(23)}!important;height:{a(23)}!important;margin:0!important}}
{A} .demo{{border:0;background:none;padding:0;font:900 {a(16)}/1.2 "Nunito Sans",sans-serif;color:#1C4FD6;text-decoration:underline;text-underline-offset:3px}}
{A}.first{{z-index:2147483000!important}}{A}.first .g img{{height:{a(74)}}}{A}.first .g button:nth-child(n+5) img{{height:{a(80)}}}{A}.first .q{{margin:{a(12)} 0 {a(9)}}}{A}.first .ad-f{{margin-top:{a(10)}}}{A}.first .wk{{padding:{a(10)} {a(14)}}}
@keyframes adG{{from{{transform:scale(.8);opacity:0}}}}@media (prefers-reduced-motion:reduce){{{A} .gift{{animation:none}}}}'''
i = s.rindex('</body>'); s = s[:i] + '<style>/* firstadd */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('firstadd ok')
