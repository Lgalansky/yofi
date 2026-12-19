# minichip (Dec 19, user): mission thumbnail score was covering the whole photo. Now a small corner badge (bottom-right),
# white below 70, gold at 70+, so the photo shows.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* minichip */' in s: sys.exit('minichip already applied')
Z = 'html:is(#mcZa,#mcZb,#mcZc,#mcZd,html) body:is(#mcZe,#mcZf,#mcZg,body) #shell .gm-v .gm-th'
CSS = f"""<style>/* minichip */
{Z}{{overflow:visible!important}}
{Z} b{{left:auto!important;top:auto!important;right:-6px!important;bottom:-6px!important;transform:none!important;width:auto!important;min-width:22px!important;height:18px!important;padding:0 4px!important;border-radius:9px!important;font:900 11px/18px 'Nunito Sans',sans-serif!important;z-index:2}}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('minichip ok')
