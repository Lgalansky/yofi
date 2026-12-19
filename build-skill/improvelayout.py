# improvelayout (Dec 19, user mock "use this layout it's better"): Improve pop photo is taller (about 1.6:1) with rounded
# corners and no white frame, inset inside the cream card under the ribbon.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* improvelayout */' in s: sys.exit('improvelayout already applied')
Z = 'html:is(#ilZa,#ilZb,#ilZc,#ilZd,#ilZe,html) body:is(#ilZf,#ilZg,#ilZh,#ilZi,body) .im3.sti'
CSS = f"""<style>/* improvelayout */
{Z} .im3-ph{{height:auto!important;aspect-ratio:1.62/1!important;border:0!important;border-radius:18px!important;overflow:hidden!important;background:#E9E1D3!important;box-shadow:0 2px 8px rgba(31,49,87,.14)!important;transform:none!important;margin-left:0!important;margin-right:0!important}}
{Z} .im3-ph > img{{width:100%!important;height:100%!important;object-fit:cover!important;border-radius:18px!important;border:0!important}}
{Z} .im3-ph .im3-hold{{bottom:12px!important}}
{Z} .im3-ph{{margin-top:26px!important;margin-bottom:12px!important}}
{Z} .im3-card{{margin-bottom:12px!important;padding-bottom:10px!important}}
{Z} .im3-tiles{{margin-top:0!important;margin-bottom:14px!important}}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('improvelayout ok')
