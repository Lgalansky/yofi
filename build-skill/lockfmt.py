# Skill preview: the "locked collection" steal pop-up is rebuilt to the style guide (user feedback: formatting).
#  Was: a gold lock circle, a long mixed title ("Night market is in Baking"), a 4-line paragraph and a repeat card.
#  Now: the card you tried to steal, greyed with a 🔒 badge on it (what you're missing), one title
#  "Baking is locked", one line "Add a baking photo to steal cards like Night market · 4 coins a vote",
#  then the navy "Add a baking photo" button (free) and "Back to voting".
# Usage: python3 build-skill/lockfmt.py in.html out.html  (run after iconfit.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("""    openSheet(`<div class="shs shp"><div class="shp-ic">🔒</div><h2 class="shs-h">${esc(w.nm)} is in ${esc(cn)}</h2><p class="shs-p">You can only steal from collections you’ve started. Add your own ${esc(cn.toLowerCase())} photo, then ${esc(cn)} cards like this one are yours to steal, and they earn coins on every vote.</p>
      <div class="shp-card"><img src="${w.src}" alt=""><span><b>${esc(w.nm)}</b><small>${esc(cn)} · about ${GAL.BASE * galMult(w.sc || 70)} coins a vote</small></span></div>
      <button class="btn block shs-go" id="lkGo">""",
  """    openSheet(`<div class="shs lkf"><span class="lkf-ph"><img src="${w.src}" alt=""><i class="lkf-b" aria-hidden="true">🔒</i></span><h2 class="lkf-h">${esc(cn)} is locked</h2>
      <p class="lkf-p">Add a ${esc(cn.toLowerCase())} photo to steal cards like ${esc(w.nm)} · <b>${GAL.BASE * galMult(w.sc || 70)} coins a vote</b></p>
      <button class="btn block shs-go" id="lkGo">""")
CSS = r'''
html body #sheetBody .lkf,html body .lkf{text-align:center!important;padding-top:6px}
html body .lkf-ph{position:relative;display:block;width:132px;height:170px;margin:4px auto 16px;border-radius:18px;overflow:visible}
html body #sheetBody .lkf-ph img,html body .lkf-ph img{width:100%!important;height:100%!important;object-fit:cover;border-radius:18px;filter:grayscale(.55) brightness(.92)!important;box-shadow:0 0 0 3px #FFFDF9,0 10px 22px -10px rgba(40,30,20,.55)}
html body .lkf-b{position:absolute;right:-12px;bottom:-12px;width:52px;height:52px;border-radius:50%;display:grid;place-items:center;font-size:1.6rem;font-style:normal;background:linear-gradient(180deg,#F6DE93,#E0A82E);box-shadow:0 0 0 3px #FFFDF9,0 6px 14px -6px rgba(0,0,0,.4)}
html body #sheetBody .lkf-h,html body .lkf-h{text-align:center!important;margin:6px 0 6px;font:800 1.7rem/1.15 Fraunces,serif;color:#1F2A44}
html body #sheetBody .lkf-p,html body .lkf-p{text-align:center!important;margin:0 auto 18px;max-width:300px;font:700 .98rem/1.4 'Nunito Sans',sans-serif;color:#5A4B3D}
html body .lkf-p b{color:#2B2420;white-space:nowrap}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('lockfmt ok')
