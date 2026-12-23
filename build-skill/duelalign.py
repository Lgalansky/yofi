# Skill preview (Dec 23, user: "Pairs duel button not aligned with other duels"): the three Quick Duels tiles share one layout, so
#  pictures, names and buttons line up; names no longer touch the tile edges. Same on the coin games.
# Usage: python3 build-skill/duelalign.py in.html out.html   (preview: after jpfull.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* duelalign */' in s: sys.exit('duelalign already applied')
Q = 'html:is(#daA,#daB,html) body:is(#daC,#daD,body) .gx-q3>button'
CSS = f'''<style>/* duelalign */
{Q}{{display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:flex-end!important;padding:25px 4px 13px!important}}
{Q}>.gx-qi{{flex:none!important;height:58px!important;margin:0 0 5px!important;align-items:center!important;justify-content:center!important}}
{Q}>.gx-qi>*{{margin-top:0!important;margin-bottom:0!important}}
{Q}>b{{flex:none!important;margin:0 0 7px!important;font-size:16.5px!important;line-height:22px!important;white-space:nowrap!important}}
{Q}>em{{flex:none!important;margin:0!important;height:28px!important;box-sizing:border-box!important;display:inline-flex!important;align-items:center!important;justify-content:center!important;gap:4px!important;padding:0 11px 1px!important;white-space:nowrap!important}}
{Q}>em>*{{margin-top:0!important;margin-bottom:0!important}}
{Q}>em.gold{{border-color:transparent!important;box-shadow:0 3px 0 #C98A06,0 4px 8px rgba(120,80,0,.22)!important}}
html:is(#daA,#daB,html) body:is(#daC,#daD,body) .gx-fc{{padding-right:12px!important;gap:8px!important}}
html:is(#daA,#daB,html) body:is(#daC,#daD,body) .gx-fc>em{{flex:none!important;margin:0!important;padding-left:10px!important;padding-right:10px!important;font-size:15px!important}}
html:is(#daA,#daB,html) body:is(#daC,#daD,body) .gx-fc .gx-fct b{{font-size:17px!important}}
html:is(#daA,#daB,html) body:is(#daC,#daD,body) .gx-sec .gx-lk[data-gx=friend]{{font-size:14.5px!important}}
</style>'''
k = s.rindex('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s)
