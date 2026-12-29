"""Best of Category: the star counts stand out (Dec 30, 08:44, "Let's highlight them a bit more"). Runs last, after mystars.py.
usage: python3 goldstars.py in.html out.html
- Both photos: a larger glossy gold star badge with a big number, on the photo's top corner (was a small white pill).
- "You have 3 ⭐ · 5 more for the top 10" sits in a gold strip across the panel, with your number larger."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* goldstars css */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("sc.textContent = `★ ${sn}`; sc.setAttribute('aria-label', `You have ${sn} stars today`); }", "sc.textContent = `★ ${sn}`; sc.setAttribute('aria-label', `You have ${sn} stars today`); }\n    vs.querySelectorAll('.pj-hs').forEach(e => { e.innerHTML = `<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M12 1.8l3.1 6.5 7.1.9-5.2 4.9 1.3 7-6.3-3.4-6.3 3.4 1.3-7L1.8 9.200l7.100-.9z\" fill=\"#fff\" stroke=\"#A85B00\" stroke-width=\"1.800\" stroke-linejoin=\"round\"/></svg><b>${e.textContent.replace(/[^\\d]/g, '')}</b>`; });")
R("<h3 class=\"stj-h\">${sl || 'Win the trophy and earn stars'}</h3>", "<h3 class=\"stj-h${sl ? ' gd' : ''}\">${sl ? sl.replace(/(\\d+) ⭐/, '<b>$1 <svg viewBox=\"0 0 24 24\" aria-label=\"stars\"><path d=\"M12 1.8l3.1 6.5 7.1.9-5.2 4.9 1.3 7-6.3-3.4-6.3 3.4 1.3-7L1.8 9.200l7.100-.9z\" fill=\"#fff\" stroke=\"#A85B00\" stroke-width=\"1.800\" stroke-linejoin=\"round\"/></svg></b>') : 'Win the trophy and earn stars'}</h3>")
css = """
@ #sheet .pj.stj .pj-ph .pj-hs{top:-10px!important;right:-10px!important;left:auto!important;display:flex!important;align-items:center;gap:4px;width:auto!important;height:38px!important;min-width:0!important;padding:0 11px 0 8px!important;border-radius:99px!important;border:2.5px solid #fff!important;background:linear-gradient(#FFE57A,#FFCB24 52%,#FFB000)!important;box-shadow:inset 0 2px 0 rgba(255,255,255,.6),0 3px 0 #C5860F,0 6px 10px rgba(20,33,61,.35)!important;z-index:4}
@ #sheet .pj.stj .pj-ph .pj-hs svg{display:block!important;width:22px!important;height:22px!important;flex:none} @ #sheet .pj.stj .pj-ph .pj-hs b{display:block!important;color:#14213D!important;font:900 22px/1 Fraunces,Georgia,serif!important}
@ #sheet .pj.stj .pj-ph{overflow:visible!important}
@ #sheet .pj.stj .stj-h.gd{display:flex!important;align-items:center;justify-content:center;gap:.26em;box-sizing:border-box;height:36px;margin:-2px 0 6px!important;padding:0 8px!important;border-radius:99px;background:linear-gradient(#FFF0B0,#FFDB62)!important;border:2px solid #F0B92A;font-size:17px!important;line-height:1!important;color:#14213D!important}
@ #sheet .pj.stj .stj-h.gd b{display:inline-flex;align-items:center;gap:3px;font:900 22px/1 Fraunces,Georgia,serif!important;color:#14213D!important}
@ #sheet .pj.stj .stj-h.gd svg{display:block!important;width:20px!important;height:20px!important;flex:none}
@ #sheet .pj.stj .pj-vs{margin-top:-6px!important}
@media (max-width:400px){ @ #sheet .pj.stj .stj-h.gd{font-size:15px!important;height:33px} @ #sheet .pj.stj .stj-h.gd b{font-size:19px!important} @ #sheet .pj.stj .pj-ph .pj-hs{height:34px!important} @ #sheet .pj.stj .pj-ph .pj-hs b{font-size:20px!important} }
"""
P = 'html:is(#ptA,#ptB,#ptC,#ptD,#ptE,#ptF,#ptG,html) body:is(#ptH,#ptI,#ptJ,#ptK,#ptL,body) '
i = s.rfind('</body>'); s = s[:i] + '<style>/* goldstars css */' + css.replace('@ ', P) + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('goldstars ok')
