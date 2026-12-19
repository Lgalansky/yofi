# nofrline (Dec 20, user screenshot of the Vote screen: "We need to remove the free roll"): the mission card loses its
#  "$100 Daily Free Roll · 8 PM · 0/1 · n/50" line, so it is just the 4-photos-to-70 goal; and ("Photo bank is touching
#  card") the vote photos keep 24px clear of the Photo Bank tab (was 8px).
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* nofrline */' in s: sys.exit('nofrline already applied')
css = """<style>/* nofrline */
html:is(#nfA,#nfB,#nfC,#nfD,#nfE,#nfF,html) body:is(#nfG,#nfH,#nfI,#nfJ,#nfK,#nfL,body) #shell #gmV.gm-v .gm-fr.gm-fr{display:none!important}
</style>
"""
i = s.rindex('</body>'); s = s[:i] + css + s[i:]
# a little more air between the vote photos and the Photo Bank tab (was 8px, tilted frames looked like they touched)
A = "lim = tab.getBoundingClientRect().top - 8;"
assert s.count(A) == 1; s = s.replace(A, "lim = tab.getBoundingClientRect().top - 24;")
open(p, 'w', encoding='utf-8').write(s); print('nofrline ok')
