# Skill preview (Dec 23, user: "You win covering trophy"): in the shared "You win!" pop the prize box sits clear of the trophy, and the prize is the big number.
# Usage: python3 build-skill/winfit.py in.html out.html   (preview: after trophy.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* winfit */' in s: sys.exit('winfit already applied')
a = 'function winPop(amt, cur, label, o = {}) {'; assert s.count(a) == 1
s = s.replace(a, 'window.__winPop = function () { return winPop.apply(this, arguments); };\n' + a)
W = 'html:is(#dsA,#dsB,html) body:is(#dsC,#dsD,body) #coach .crbox.wpbox '
css = f"<style>/* winfit */{W}.wp-photo{{margin:6px auto 34px!important;overflow:visible!important;flex:none!important}}{W}.wp-badge{{z-index:3}}{W}.wp-trophy{{margin-bottom:14px!important}}{W}.wp-amt,{W}.wp-amt>span:first-child,{W}.wp-amt>span:first-child span{{font:900 38px/1.1 Fraunces,Georgia,serif!important;color:#14213D!important;text-shadow:none!important}}{W}.wp-amt.cash,{W}.wp-amt.cash>span:first-child,{W}.wp-amt.cash>span:first-child span{{color:#15703A!important}}</style>"
k = s.rindex('</body>'); s = s[:k] + css + s[k:]
open(p, 'w', encoding='utf-8').write(s)
