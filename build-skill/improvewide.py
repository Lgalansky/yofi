# improvewide (Dec 19, user: "the photo here feels bigger"): Improve pop card is wider (nearly edge to edge) with less
# side padding, so the photo spans almost the full card like the user's mock.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* improvewide */' in s: sys.exit('improvewide already applied')
Z = 'html:is(#iwZa,#iwZb,#iwZc,#iwZd,#iwZe,#iwZf,html) body:is(#iwZg,#iwZh,#iwZi,#iwZj,#iwZk,body) .im3.sti'
CSS = f"""<style>/* improvewide */
{Z}{{margin-left:-10px!important;margin-right:-10px!important;padding-left:8px!important;padding-right:8px!important}}
{Z} .im3-card,{Z} .im3-tiles,{Z} .im3-foot{{margin-left:4px!important;margin-right:4px!important}}
{Z} .im3-foot{{padding-left:6px!important;padding-right:6px!important}}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('improvewide ok')
