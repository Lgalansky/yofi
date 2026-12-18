# Skill preview (Dec 18, user compared the Games list mock-ups): keep the existing Games list (Coin Play banner, duel
# tiles, Jackpot unlock banner) and the existing Photo Duel screen, but every cash game tile gets the design system's
# glossy green price chip ("From $1", "$1 entry", "16 photos · $2", "Hourly · $2"): green = real money.
# Usage: python3 build-skill/gamechips.py in.html out.html   (preview: after panelcream.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* gamechips */' in s: sys.exit('gamechips already applied')
CSS = '''<style>/* gamechips */
html body #gallery .gx-q3 button em,html body #gallery .gx-t2 button em{position:relative;overflow:hidden;display:inline-block;padding:5px 12px 6px!important;border:0!important;border-radius:99px!important;background:linear-gradient(#4FD083,#23A05A 55%,#178045)!important;color:#fff!important;font:900 14px/1.1 'Nunito Sans',sans-serif!important;font-style:normal!important;text-shadow:0 1px 0 rgba(0,70,30,.35);box-shadow:inset 0 0 0 1.5px #1C8A4C,0 3px 0 #116A36!important;white-space:nowrap}
html body #gallery .gx-q3 button em::before,html body #gallery .gx-t2 button em::before{content:"";position:absolute;left:8px;right:8px;top:2px;height:5px;border-radius:99px;background:rgba(255,255,255,.4)}
</style>
'''
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('gamechips ok')
