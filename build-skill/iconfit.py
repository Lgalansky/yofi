# Skill preview: photo status icons are consistent, and the Vote card's Improve button fits its text (user feedback).
#  - Before and after: the score shows just the number (the line under it already says "Sterling is 🥇 Gold"),
#    matching the Improve screen; the goal's next-level icon is the same large size as on Improve.
#  - Vote card button ("Improve" / "Collect"): grows to fit its text instead of a fixed width, one text size for both; the line under the title wraps rather than being cut with "…".
# Usage: python3 build-skill/iconfit.py in.html out.html  (run after cardcta.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
CSS = r'''
html body #flowBody .ba-sc .en-sc .medal{display:none!important}
html body #flowBody .goal70 .g-ic{display:inline-block;font-size:1.75em;line-height:1;vertical-align:-.22em;margin-left:2px}
html body #vgGoal.jt-rel .vg-cta,html body #vgGoal .vg-cta.jt-one,html body #vgGoal .vg-cta.jt-two,html body #vgGoal .vg-cta{flex:0 0 auto!important;width:auto!important;max-width:none!important;min-width:88px!important;padding:12px 14px!important;white-space:nowrap!important;font:800 1rem/1.1 'Nunito Sans',sans-serif!important;display:inline-flex!important;align-items:center!important;justify-content:center!important;align-self:center!important}
html body #vgGoal .vg-tx small{white-space:normal!important;overflow:visible!important;text-overflow:clip!important}
html body #vgGoal .vg-cta .jt-cl{font:800 1rem/1.1 'Nunito Sans',sans-serif!important;white-space:nowrap!important;margin:0!important}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('iconfit ok')
