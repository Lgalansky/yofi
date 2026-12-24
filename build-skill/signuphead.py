# Skill preview (Dec 24, user: "The font is not consistent with rest of site"): the sign-up pop ("Ready to compete!") gets the shared prize
#  header (plain blue, gold with depth, white Fraunces) and fits a 718px phone, so its ribbon is no longer cut off at the top.
# Usage: python3 build-skill/signuphead.py in.html out.html   (preview: after luckystage.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* signuphead */' in s: sys.exit('signuphead already applied')
Z = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv .fv-card.su'
k = s.index('</head>')
s = s[:k] + '<style>/* signuphead */\n' + \
 Z + ' .mk-band{background:radial-gradient(120% 95% at 50% 30%,#2166F2 0,#1650D2 58%,#0E3FB6 100%)!important}' + \
 Z + " .mk-band small{font:900 20px/1.05 Fraunces,Georgia,serif!important;font-variation-settings:'opsz' 9!important;color:#fff!important;text-shadow:0 2px 0 rgba(8,30,100,.55),0 3px 6px rgba(5,20,80,.35)!important}" + \
 Z + " .mk-band b{margin:3px 0 14px!important;font-size:38px!important;line-height:.98!important;font-variation-settings:'opsz' 9!important;color:#FFDD17!important;text-shadow:0 -1px 0 #FFF49A,0 1px 0 #DB8E00,0 2px 0 #D08000,0 3px 0 #C07200,0 4px 0 #AE6400,0 7px 8px rgba(4,16,70,.5)!important}\n" + \
 Z + '{box-shadow:0 0 0 4px #F2B72E,0 0 0 5.5px #C98A12,0 18px 40px -12px rgba(0,0,0,.6)!important}@media (max-height:790px){' + Z + '{zoom:.92;margin-top:44px!important}}\n</style>\n' + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('signuphead ok')
