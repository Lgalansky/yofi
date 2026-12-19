# improvewide (Dec 19, user: "the photo here feels bigger"): Improve pop card is wider (nearly edge to edge) with less
# side padding, so the photo spans almost the full card like the user's mock.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* improvewide */' in s: sys.exit('improvewide already applied')
Z = 'html:is(#iwZa,#iwZb,#iwZc,#iwZd,#iwZe,#iwZf,html) body:is(#iwZg,#iwZh,#iwZi,#iwZj,#iwZk,body) .im3.sti'
CSS = f"""<style>/* improvewide */
{Z}{{margin-left:-10px!important;margin-right:-10px!important;padding-left:8px!important;padding-right:8px!important}}
{Z} .im3-card,{Z} .im3-tiles,{Z} .im3-foot{{margin-left:0!important;margin-right:0!important;box-sizing:border-box!important;width:auto!important}}
{Z} .im3-foot{{padding-left:0!important;padding-right:0!important}}
{Z} .im3-go{{margin-left:0!important;margin-right:0!important;width:100%!important;box-sizing:border-box!important}}
{Z} .sti-rib{{width:82%!important;left:9%!important;right:auto!important;top:-49px!important;height:auto!important}}
{Z} .sti-rib svg.stg-rsvg{{width:100%!important;height:auto!important;display:block!important}}
{Z} .im3-ph{{margin-top:34px!important}}
html:is(#iwZa,#iwZb,#iwZc,#iwZd,#iwZe,#iwZf,#iwZg,html) body:is(#iwZh,#iwZi,#iwZj,#iwZk,#iwZl,#iwZm,body) .fv-card.im3p .im3.sti{{margin-left:0!important;margin-right:0!important}}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('improvewide ok')
