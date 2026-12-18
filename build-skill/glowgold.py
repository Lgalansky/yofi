# Skill preview (Dec 18, user: "keep consistent with Improve"): the glow-up's "Use improved photo" button is gold like
# the Improve button that leads to it (was blue as a free action).
# Usage: python3 build-skill/glowgold.py in.html out.html   (preview: after glowmedals.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* glowgold */' in s: sys.exit('glowgold already applied')
CSS = """<style>/* glowgold */
html body .stg-sheet .im3-go.stg-blue{background:linear-gradient(#FFE780,#FFC93C 55%,#F2A818)!important;color:#1A2A5A!important;text-shadow:none!important;box-shadow:inset 0 0 0 2px #E8A21A,0 6px 0 #C47E0C,0 12px 18px -8px rgba(160,100,0,.55)!important}
html body .stg-sheet .im3-go.stg-blue *{color:#1A2A5A!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('glowgold ok')
