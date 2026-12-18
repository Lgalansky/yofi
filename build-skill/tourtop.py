# Skill preview (Dec 18, user: "check 4 and 5"): tournament entry screens (Photo Knockout, Showdown, Championships)
# start at the top instead of floating in the middle of the stage, so there's no empty band above the ribbon.
# Usage: python3 build-skill/tourtop.py in.html out.html   (preview: after galmedals.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* tourtop */' in s: sys.exit('tourtop already applied')
CSS = """<style>/* tourtop */
html body #sheet .stt-wrap{justify-content:flex-start!important;padding-top:20px!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('tourtop ok')
