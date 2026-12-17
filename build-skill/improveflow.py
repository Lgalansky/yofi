# Skill preview (Dec 17, user: "The improve page scroll is frozen and the photo cannot be seen").
# On short screens (the Claude app pane can be ~500-640px tall) the sticky footer (goal card, four touch-up tiles,
# Improve button) was taller than the space under the photo, so it sat on top of the photo and the page could not
# scroll it out of the way. Now: if fewer than 150px are left for the photo, the footer stops being sticky
# ("flow" mode): the photo gets a proper size (about a third of the screen, at least 160px) and the page scrolls
# normally to the goal card, tiles and button. On taller screens nothing changes (footer stays sticky).
# Also: the big photo name is smaller on short screens, so more of the photo shows.
# Usage: python3 build-skill/improveflow.py in.html out.html   (preview: after missions.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if 'im3-flow' in s: sys.exit('improveflow already applied')
FIT = """<script>/* improveflow */window.__im3Fit=function(){var st=document.querySelector('.im3');if(!st)return;var ph=st.querySelector('.im3-ph'),ft=st.querySelector('.im3-foot');if(!ph||!ft)return;st.classList.remove('im3-flow');ph.style.height='';ph.style.aspectRatio='';var r=ph.getBoundingClientRect(),stuck=ft.getBoundingClientRect().top+6,room=Math.floor(stuck-6-r.top);if(r.bottom<=stuck-6)return;ph.style.aspectRatio='auto';if(room>=150){ph.style.height=room+'px';return;}st.classList.add('im3-flow');ph.style.height=Math.max(160,Math.round(innerHeight*.34))+'px';};</script>
<style>/* improveflow */html body .im3.im3-flow .im3-foot,html body #studio .im3.im3-flow .im3-foot,html body .im3.im3ctx.im3-flow .im3-foot{position:static!important;bottom:auto!important;margin-top:8px!important;padding-bottom:8px!important;background:none!important}
@media (max-height:700px){html body #studio .im3 h2.im3-nm,html body #fv .im3 h2.im3-nm,html body .im3 h2.im3-nm{font-size:2.1rem!important}}</style>
"""
i = s.rfind('</body>'); assert i > 0
s = s[:i] + FIT + s[i:]
open(p, 'w').write(s); print('improveflow ok')
