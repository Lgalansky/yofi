"""Photo mission pops match the other reel pops (Dec 26, 00:18, user: "I am not sure it look like that on other pop"; 00:20 "Ok"). Runs last, after nobox.py.
usage: python3 milopay.py in.html out.html
- "Get Milo to 70": points to go, +50 when it gets there, and the coins every vote will pay (with today's rate).
- "New photo": "Keep voting" link instead of the X, same text sizes as the rest."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* milopay */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("line: () => 'A better photo wins more votes, and more coins for each one.', cta: 'Improve my score' }",
  "/* milopay */ line: () => { const p = newP(), t = (p && tgt(p)) || 90; const g = p ? t - p.s.total : 0; return `${g > 0 ? `Just ${g} point${g === 1 ? '' : 's'} to go.` : ''}<span class=\"mpw\"><span><b>${COIN}+50</b><small>at ${t}</small></span><span><b>${COIN}+${GAL.BASE * galMult(t)}</b><small>every vote (now ${GAL.BASE * galMult(p ? p.s.total : 60)})</small></span></span>`; }, cta: 'Improve my score' }")
R("link: o.first && !o.start && !(S.photos || []).length ? 'Use a Yofi demo photo' : ''", "link: o.mis ? 'Keep voting' : o.first && !o.start && !(S.photos || []).length ? 'Use a Yofi demo photo' : ''")
R("const l = d.querySelector('.tp-l'); if (l) l.onclick = () => { d.remove(); window.__frWant = 0;", "const l = d.querySelector('.tp-l'); if (l) l.onclick = () => { if (o.mis) { d.querySelector('.dpc-x').onclick(); return; } d.remove(); window.__frWant = 0;")
css = r'''
@ #dp.ay.npf .dpc-x{display:none!important}
@ #dp.ay.npf .tp-l{display:block!important;margin:16px auto 0!important;background:none!important;border:0!important;padding:4px!important;color:#fff!important;-webkit-text-fill-color:#fff!important;font:900 17px/1.2 Nunito Sans,sans-serif!important;text-decoration:underline!important;text-underline-offset:3px}
@ #dp.ay.npf .ay-h{font-size:32px!important}
@ #dp.ay.npf .ay-s{font:800 18px/1.3 Nunito Sans,sans-serif!important;letter-spacing:0!important}
@ #coach .crbox.mr-pop>p .mpw{display:grid!important;grid-template-columns:1fr 1fr;margin:14px 0 0}
@ #coach .crbox.mr-pop>p .mpw>span{display:flex!important;flex-direction:column;align-items:center;gap:5px}
@ #coach .crbox.mr-pop>p .mpw>span+span{border-left:1.5px solid rgba(255,255,255,.35)}
@ #coach .crbox.mr-pop>p .mpw b{display:flex!important;align-items:center;gap:7px;font:900 40px/1 Fraunces,Georgia,serif!important;color:#FFD84A!important;text-shadow:0 3px 0 rgba(5,12,45,.6)}
@ #coach .crbox.mr-pop>p .mpw b>*:first-child{display:grid!important;place-items:center!important;width:38px!important;height:38px!important;font-size:22px!important;line-height:1!important;padding:0!important;text-shadow:none;flex:none}
@ #coach .crbox.mr-pop>p .mpw small{font:800 16px/1.2 Nunito Sans,sans-serif!important;color:#fff!important}
'''
P = 'html:is(#mpA,#mpB,#mpC,#mpD,#mpI,#mpJ,html) body:is(#mpE,#mpF,#mpG,#mpH,#mpK,#mpL,body) '
css = css.replace('@ #', P + '#')
i = s.rfind('</body>'); s = s[:i] + '<style>/* milopay css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('milopay ok')
