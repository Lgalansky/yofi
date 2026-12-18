# Skill preview (Dec 18, user picked option C from the win-title board): win pops use the design system's win title,
# white Fraunces 900 on a tilted navy ribbon. Applied first to the shield pops ("Shield won!", "Raid blocked!");
# the other win pops move over with the pop migration.
# Usage: python3 build-skill/ribbontitle.py in.html out.html   (preview: after backvote.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* ribbontitle */' in s: sys.exit('ribbontitle already applied')
CSS = '''<style>/* ribbontitle */
html body #coach .crbox.shx #crT{display:inline-block!important;margin:2px auto 16px!important;padding:10px 18px!important;border-radius:14px!important;background:#2D4E86!important;color:#fff!important;-webkit-text-fill-color:#fff!important;-webkit-text-stroke:0!important;text-shadow:none!important;font:900 2rem/1 Fraunces,Georgia,serif!important;text-transform:none!important;letter-spacing:0!important;transform:rotate(-2deg);box-shadow:0 4px 0 #234070!important;white-space:nowrap}
html body #coach .crbox.shx .cr-photo .shx-safe{left:10px!important;bottom:auto!important;top:10px!important;transform:none!important;animation-name:shxSafe2!important}
@keyframes shxSafe2{0%{opacity:0;transform:scale(.4)}100%{opacity:1;transform:none}}
html body #coach .crbox.shx #crT *{color:#fff!important;-webkit-text-fill-color:#fff!important}
</style>
'''
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('ribbontitle ok')
