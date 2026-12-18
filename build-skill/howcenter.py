# Skill preview (Dec 18, user: "center it below the ribbon"): the folded How to play row is a centred pill under the
# ribbon; opened, it widens to the full card.
# Usage: python3 build-skill/howcenter.py in.html out.html   (preview: after howtop.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* howcenter */' in s: sys.exit('howcenter already applied')
CSS = '''<style>/* howcenter */
html body .dx.dxk-pd.stg .dx-how:not(.open){display:table!important;margin:-8px auto 30px!important;padding:7px 16px!important;border-radius:99px!important}
html body .dx.dxk-pd.stg .dx-how:not(.open) .dx-hh{justify-content:center}
html body .dx.dxk-pd.stg .dx-how:not(.open) .dx-hh em{display:none!important}
</style>
'''
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('howcenter ok')
