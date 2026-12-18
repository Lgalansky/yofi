# Skill preview (Dec 18, user: "You made the inner tile white. That was never white"): the stage screens' inner panel
# goes back to the app's cream (a shade deeper than the sheet, soft gold edge), as on the original glow-up card.
# Usage: python3 build-skill/panelcream.py in.html out.html   (preview: after stageglow.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* panelcream */' in s: sys.exit('panelcream already applied')
a = "html body .stg-sheet .im3-card{position:relative;margin:4px 0 16px!important;padding:12px 12px 16px!important;background:#fff!important;"
assert s.count(a) == 1
s = s.replace(a, "html body .stg-sheet .im3-card{position:relative;margin:4px 0 16px!important;padding:12px 12px 16px!important;background:#FBF1DF!important;/* panelcream */")
s = s.replace("border-radius:22px!important;box-shadow:inset 0 0 0 2px #F1E3BF,0 3px 0 #EADBB5!important;overflow:hidden}", "border-radius:22px!important;box-shadow:inset 0 0 0 2px #EBD9B4,0 3px 0 #E2CDA0!important;overflow:hidden}", 1)
open(p, 'w', encoding='utf-8').write(s); print('panelcream ok')
