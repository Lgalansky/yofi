# Skill preview (Dec 24, user: "The 100 looks much better in original and the text on top", then "That's true for a lot of the pops we have"):
#  the prize header of the user's own mock-up on every pop with a blue band: plain deep blue (no rays, no gold haze), a bigger gold number
#  with real depth, and the lines in the round, heavy cut of Fraunces (opsz 9). Win screens keep their full-screen rays.
# Usage: python3 build-skill/prizehead.py in.html out.html   (preview: after frclean.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* prizehead */' in s: sys.exit('prizehead already applied')
a = "`${one[0].toUpperCase() + one.slice(1)} photos`, inn ?"; assert s.count(a) == 1
s = s.replace(a, "`${one[0].toUpperCase() + one.slice(1)} photos · top 3 win`, inn ?")
X = 'html:is(#phA,#phB,#phC,html) body:is(#phD,#phE,#phF,body) '
def L(t): return ','.join(X + x for x in t)
BAND = ['.frp.sf .sf-head', '.pj.stj .stj-head', '.stt-wrap.tc .tc-band', '.dx.stg.dc .dc-band', '#dp.dpc .dpc-band', '#coach .fdb .mk-band', '.shs.sp .sp-band', '#fv .frp2-band', '.pf2 .band']
NUM = ['.frp.sf .sf-pz b', '.pj.stj .stj-pz b', '.stt-wrap.tc .tc-pz b', '.stt-wrap.tc .tc-band .stt-pz b', '.dx.stg.dc .dc-pz b', '#dp.dpc .dpc-band b', '#coach .fdb .mk-band b', '.shs.sp .sp-band b', '#fv .frp2-band b']
TOP = ['.frp.sf .sf-pz small', '.pj.stj .stj-pz small', '.stt-wrap.tc .tc-pz small', '.dx.stg.dc .dc-pz small', '#dp.dpc .dpc-band small', '#coach .fdb .mk-band small', '.shs.sp .sp-band small', '#fv .fv-card.frp2 .frp2-band small']
SUB = ['.frp.sf .sf-pz p', '.stt-wrap.tc .tc-pz em', '.stt-wrap.tc .tc-band .stt-pz small', '.dx.stg.dc .dc-pz em', '#dp.dpc .dpc-band em', '#coach .fdb .mk-band em']
css = '<style>/* prizehead */\n' + \
 L(BAND) + '{background:radial-gradient(120% 95% at 50% 30%,#2166F2 0,#1650D2 58%,#0E3FB6 100%)!important}\n' + \
 L(NUM) + "{color:#FFDD17!important;-webkit-text-fill-color:#FFDD17!important;background-image:none!important;filter:none!important;font-variation-settings:'opsz' 9!important;font-optical-sizing:none!important;line-height:.95!important;letter-spacing:-.4px;text-shadow:0 -1px 0 #FFF49A,0 1px 0 #DB8E00,0 2px 0 #D08000,0 3px 0 #C07200,0 4px 0 #AE6400,0 7px 8px rgba(4,16,70,.5)!important}\n" + \
 L(TOP) + "{font:900 20px/1.05 Fraunces,Georgia,serif!important;font-variation-settings:'opsz' 9!important;font-optical-sizing:none!important;color:#fff!important;text-shadow:0 2px 0 rgba(8,30,100,.55),0 3px 6px rgba(5,20,80,.35)!important}\n" + \
 L(SUB) + "{font-family:Fraunces,Georgia,serif!important;font-weight:900!important;font-variation-settings:'opsz' 9!important;font-optical-sizing:none!important;color:#fff!important;text-shadow:0 2px 0 rgba(8,30,100,.55),0 3px 6px rgba(5,20,80,.35)!important}\n" + \
 X + '#dp.dpc .dpc-band b{font-size:54px!important;gap:10px!important;margin:1px 0 5px!important}' + X + '#dp.dpc .dpc-band em{font-size:17px!important;line-height:1.15!important}' + X + '#dp.tnp.nofan:not(.art) .dpc-band{padding-bottom:12px!important}' + X + '#dp.tnp.nofan .dpc-band em{margin-bottom:0!important}' + X + '#dp.art .dpc-band{padding:37px 0 0!important;height:158px!important;box-sizing:border-box}' + X + '#dp.art .dpc-band em{display:none!important}' + X + '#dp.art .dpc-band small{font-size:20px!important}' + X + '#dp.art .dpc-band b{font-size:64px!important;margin:17px 0 0!important}' + X + '#dp.art .dpc-band b .stg-bu{display:none!important}' + X + '#dp.art .wk-a{height:98px!important;width:98px!important;object-fit:cover}' + X + '#dp.art .wk-a.l{object-position:0 100%}' + X + '#dp.art .wk-a.r{object-position:100% 100%}\n' + X + '#dp.dpc:not(.tnp) .dpc-band b{font-size:41px!important;white-space:nowrap}' + X + '.pj.stj .stj-pz b{margin-bottom:9px!important}' + X + '#coach .fdb .mk-band b{margin-bottom:7px!important}' + X + '.dx.stg.dc .dc-pz em{margin-top:3px!important}\n' + \
 X + '.stt-wrap.tc .tc-pz b{font-size:62px!important}' + X + '.pj.stj .stj-pz b{font-size:58px!important}' + X + '#fv .frp2-band b{font-size:58px!important}' + X + '#coach .fdb .mk-band b{font-size:62px!important}' + X + '.shs.sp .sp-band b{font-size:62px!important}\n' + \
 L(['.stg-rsvg text', '.dpc-rib svg text']) + "{font-variation-settings:'opsz' 9;font-optical-sizing:none}\n" + \
 L(['#dp.dpc .dp-in', '.frp.sf']) + '{box-shadow:0 0 0 4px #F2B72E,0 0 0 5.5px #C98A12,0 18px 40px -12px rgba(0,0,0,.6)!important}\n' + \
 '</style>\n'
k = s.index('</head>'); s = s[:k] + css + s[k:]
# the ribbon itself: a brighter, cleaner royal blue
for a, b in (('<stop offset="0" stop-color="#4C86F5"/><stop offset=".5" stop-color="#2A5FDC"/><stop offset="1" stop-color="#1C45B5"/></linearGradient><path id="stdP"', '<stop offset="0" stop-color="#2C74FF"/><stop offset=".5" stop-color="#165AEE"/><stop offset="1" stop-color="#0848DA"/></linearGradient><path id="stdP"'),):
    n = s.count(a); print('ribbons', n); s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s); print('prizehead ok')
