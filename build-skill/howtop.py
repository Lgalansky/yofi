# Skill preview (Dec 18, user: "I would add on top"): the folded How to play drop-down moves to the top of the duel
# screen, just under the ribbon, and holds the full rules too (the 3 steps, then the full rules text); the separate
# "Full rules" link under the button goes, so the button is followed by nothing else.
# Usage: python3 build-skill/howtop.py in.html out.html   (preview: after howfold.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* howtop */' in s: sys.exit('howtop already applied')
CSS = '''<style>/* howtop */
html body .dx.dxk-pd.stg .dx-how{margin:-6px 0 30px!important}
html body .dx.dxk-pd.stg .dx-rules{display:none!important}
html body .dx.dxk-pd.stg .dx-how .stg-full{display:none;margin:6px 0 2px;padding-top:8px;border-top:1px solid #EBD9B4;font:700 14px/1.4 'Nunito Sans',sans-serif;color:#5D4B44}
html body .dx.dxk-pd.stg .dx-how.open .stg-full{display:block}
html body .dx.dxk-pd.stg .dx-go{margin-bottom:6px!important}
</style>
<script>/* howtop */
setInterval(() => { try { document.querySelectorAll('.dx.dxk-pd.stg[data-hp]:not([data-ht])').forEach(dx => { const h = dx.querySelector('.dx-how'), vs = dx.querySelector('.dx-vs'), t = dx.querySelector('.dx-rtx'); if (!h || !vs) return; dx.dataset.ht = 1;
  vs.parentNode.insertBefore(h, vs); if (t && !h.querySelector('.stg-full')) { const f = document.createElement('p'); f.className = 'stg-full'; f.textContent = t.textContent.trim(); h.appendChild(f); } }); } catch (e) {} }, 150);
</script>
'''
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('howtop ok')
