# Skill preview (Dec 17, user screenshot: "Improve spacing between raid text and the scores").
# On the Improve screen the "+3 / +2 / +4" pills on the touch-up tiles sat right under "Raid protection at 80".
# More room between the goal card and the tiles (18px; 16px on short screens).
# Usage: python3 build-skill/improvegap.py in.html out.html   (preview: after rivalsub.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* improvegap */' in s: sys.exit('improvegap already applied')
X = """<style>/* improvegap */html body #studio .im3 .im3-foot .im3-card,html body .im3 .im3-foot .im3-card{margin-bottom:18px!important}@media (max-height:780px){html body #studio .im3 .im3-foot .im3-card,html body .im3 .im3-foot .im3-card{margin-bottom:16px!important}}</style>
"""
i = s.rfind('</body>'); s = s[:i] + X + s[i:]
open(p, 'w').write(s); print('improvegap ok')
