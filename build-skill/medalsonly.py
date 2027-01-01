"""Levels are medals too, no diamonds; and the welcome gift shows once (Jan 1, 13:42-13:43, Larry: "80 is a medal but I have seen it show as a diamond. Let's keep medals", "Welcome gift should only be there on first ever photo"). Runs after bankgem.py, before soundkit.py.
usage: python3 medalsonly.py in.html out.html
- 80 and 90 on the bars in My gallery and the Photo Bank, the big medal on the glow-up screen (was a cut gem) and the numbers in the coins sheet are all the same medal. The gem emoji and badge are gone. "Diamond" and "Elite" stay as level names.
- The welcome gift line on "Your photo" showed on every upload (`S.fvGift` stays 1 for good). Now it needs to be the first photo ever: no scored photo of your own, now or before (`S.gift1`, kept even if that photo is deleted). The coins were only ever paid once.
- The bar between 80 and 90 on a theme page had shrunk to nothing; it is full width again."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* medalsonly */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
a = s.index('const gcPt = (n, side) =>'); z = s.index('\n', a)
s = s[:a] + '/* medalsonly */ const gcPt = (n, side) => `<b class="gc-pt mdl ${side}">${window.__gxMed(n)}</b>`;' + s[z:]
a = s.index('end = nx < 80 ? (window.__gxMed'); z = s.index('; return `<span class="pn-pr">', a); s = s[:a] + 'end = window.__gxMed(nx)' + s[z:]
R("nx >= 90 ? ' el' : nx < 80 ? ' md' : ''", "' md'")
a = s.index('const med = t => `<svg viewBox="0 0 120 148"'); z = s.index('\n', a)
s = s[:a] + "const med = t => { const x = window.__gxMed({ s: 65, g: 70, d: 80, e: 90 }[t] || 70); return x.slice(x.indexOf('<svg'), x.indexOf('</svg>') + 6); };" + s[z:]
R("<span>${T[ci][3]} ${v < 60", "<span>${v < 60")
R("if (S.fvGift === 1 && !P.s) d.querySelector('#fvScore')", "if (S.fvGift === 1 && !P.s && !S.gift1 && !(S.photos || []).some(x => x.s && !x.card && x.id !== P.id)) d.querySelector('#fvScore')")
R("  window.__fvPick = () => pickFile();", "  setInterval(() => { try { if (S.user && !S.gift1 && (S.photos || []).some(x => x.s && !x.card)) { S.gift1 = 1; save(); } } catch (e) {} }, 1500);\n  window.__fvPick = () => pickFile();")
R(",.gu-old'", ",.gu-old,.cb-r'")
H = 'html:is(#ckA,#ckB,#ckC,#ckD,#ckE,#ckF,#ckG,html) body:is(#ckH,#ckI,#ckJ,#ckK,#ckL,#ckM,#ckN,body) '
css = '''@#studio#studio .gc-pt.mdl{position:relative;display:block;flex:none;width:44px;height:54px;background:none;box-shadow:none;border:0}@#studio#studio .gc-pt.mdl .gx-m.gx-m{position:absolute;left:0;right:auto;top:0;bottom:auto;width:44px;min-width:0;height:auto;margin:0;padding:0;border:0;border-radius:0;background:none;box-shadow:none;overflow:visible;font-size:19px}@#studio#studio .gc-pt.mdl .gx-m svg{position:static;width:100%;height:auto;display:block;filter:none}@#studio#studio .gc-pt.mdl .gx-m b{position:absolute;left:0;right:0;top:0;bottom:auto;width:auto;height:auto;aspect-ratio:1;margin:0;display:grid;place-items:center;font:900 1em/1 Fraunces,Georgia,serif;color:#07123F}
@#studio#studio .gc-p{width:auto;align-self:stretch;box-sizing:border-box;align-items:center;margin-left:12px;margin-right:12px}@#studio#studio .gc-p>span{flex:1 1 0;min-width:60px}
@.lvp-md{display:none!important}
@.cb-r.smed.smed.smed{--mw:34px;position:relative!important;right:auto!important;bottom:auto!important;flex:none}'''.replace('@', H)
i = s.rfind('</body>'); s = s[:i] + '<style>/* medalsonly css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('medalsonly ok')
