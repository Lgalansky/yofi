# Skill preview (Dec 18, user approved): photo scores on the Vote screen's mission card are small medals (silver below 70,
# gold 70+, blue ribbon tails) instead of gold coins, matching the medal rule.
# Usage: python3 build-skill/missionmedals.py in.html out.html   (preview: after stagelive.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* missionmedals */' in s: sys.exit('missionmedals already applied')
CSS = """<style>/* missionmedals */
html body #shell .gm-v .gm-th b{position:absolute!important;width:30px!important;height:30px!important;min-width:0!important;padding:0!important;border-radius:50%!important;display:grid!important;place-items:center!important;font:900 13px Fraunces,Georgia,serif!important;color:#14213D!important;background:radial-gradient(circle at 35% 28%,#fff,#E3E7EF 55%,#B9C0CF)!important;box-shadow:inset 0 0 0 2px #C9CFDB,inset 0 0 0 4px #fff,inset 0 0 0 5px #C9CFDB,0 2px 3px rgba(20,33,61,.35)!important;overflow:visible!important}
html body #shell .gm-v .gm-th b.ok{background:radial-gradient(circle at 35% 28%,#FFF7C2,#FFD24A 45%,#F0A818)!important;box-shadow:inset 0 0 0 2px #E39A12,inset 0 0 0 4px #FFE88A,inset 0 0 0 5px #E39A12,0 2px 3px rgba(20,33,61,.35)!important}
html body #shell .gm-v .gm-th b::before,html body #shell .gm-v .gm-th b::after{content:"";position:absolute;z-index:-1;top:20px;width:7px;height:10px;background:#2A5FDC;clip-path:polygon(0 0,100% 0,100% 100%,50% 75%,0 100%)}
html body #shell .gm-v .gm-th b::before{left:6px;transform:rotate(18deg)}html body #shell .gm-v .gm-th b::after{right:6px;transform:rotate(-18deg);background:#1C45B5}
html body #shell .gm-v .gm-th b{bottom:2px!important;top:auto!important;left:50%!important;transform:translateX(-50%)!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('missionmedals ok')
