# glowfit2 (Dec 20, user: "I would like the second screen [glow-up] to keep the size of the photo on screen 1 [Improve]
#  and use the animation on that size. Having them so different ruins the flow"): the glow-up before/after photo is now
#  the Improve screen's photo: 348px wide (or the card width on narrower phones), 348:215, 18px corners, no white frame
#  and no tilt; the before/after slider, labels and "+N points" tag sit on it as before. Replaces glowfit's Meet size.
#  Also: the blue "Enter my photo" style only goes on the full-size button, not the small link under Improve again.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* glowfit2 */' in s: sys.exit('glowfit2 already applied')
css = """<style>/* glowfit2 */
html body .stg .stg-ph:has(.im3-cmp),html body .stg-ph:has(.im3-cmp){width:min(348px,calc(100vw - 48px))!important;height:auto!important;padding:0!important;border:0!important;background:none!important;box-shadow:none!important;transform:none!important;rotate:none!important}
html body .stg-ph .im3-cmp.im3-cmp.im3-cmp{width:min(348px,calc(100vw - 48px))!important;height:auto!important;aspect-ratio:348/215!important;max-height:none!important;border:0!important;border-radius:18px!important;transform:none!important;rotate:none!important;box-shadow:0 10px 24px -12px rgba(20,33,61,.45)!important;overflow:hidden!important}
</style>
"""
A = "b.classList.toggle('gf-blue', /Enter my photo/.test(b.textContent))"
assert s.count(A) == 1; s = s.replace(A, "b.classList.toggle('gf-blue', /Enter my photo/.test(b.textContent) && b.getBoundingClientRect().height > 46) /* glowfit2: big button only, not the link */")
i = s.rindex('</body>'); s = s[:i] + css + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('glowfit2 ok')
