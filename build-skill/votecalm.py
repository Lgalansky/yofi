# Skill preview (Dec 18, user picked "C and A"): Vote screen option A (calm cream Mission and Photo Bank cards,
# soft border, no gold frame) with gold tabs (option C), and the Yofi wordmark in blue app-wide.
# Usage: python3 build-skill/votecalm.py in.html out.html   (preview: after glowgold.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* votecalm */' in s: sys.exit('votecalm already applied')
CSS = """<style>/* votecalm */
html body #shell #gmV.gm-v,html body #shell #judge #eaCard.ea{background:#FFFCF4!important;box-shadow:0 0 0 1.5px #E8DCC2,0 6px 14px -8px rgba(20,33,61,.4)!important}
html body #shell .gm-mis,html body #shell .pb-tab,html body .gm-mis,html body .pb-tab{background:linear-gradient(#FFE07A,#F2B530)!important;color:#14213D!important;box-shadow:0 0 0 1.5px #E39A12!important;border:0!important;font-family:Fraunces,Georgia,serif!important;font-weight:900!important}
html body #shell#shell#shell#shell > .top .wm,html body .wm,html body .top .wm,html body #shell .wm,html:not(.yg) body .wm{background:none!important;-webkit-background-clip:border-box!important;background-clip:border-box!important;color:#1C3F9E!important;-webkit-text-fill-color:#1C3F9E!important;text-shadow:0 2px 0 #0E2A70!important;filter:none!important}
html body .wm::before,html body .wm::after{display:none!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('votecalm ok')
