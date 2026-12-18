# Skill preview (Dec 18, user: "Need rules" -> show How to play on screen): the stage duel screen keeps its How to play
# steps, as a compact cream card under the button and Full rules link (3 short numbered lines, small style).
# Usage: python3 build-skill/howplay.py in.html out.html   (preview: after stageduel.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* howplay */' in s: sys.exit('howplay already applied')
CSS = '''<style>/* howplay */
html body .dx.dxk-pd.stg .dx-how{display:block!important;margin:12px 0 4px!important;padding:10px 14px 8px!important;background:#FBF1DF!important;border:0!important;border-radius:18px!important;box-shadow:inset 0 0 0 2px #EBD9B4!important;text-align:left}
html body .dx.dxk-pd.stg .dx-how .dx-hh{display:flex;align-items:center;gap:8px;margin:0 0 4px!important;padding:0!important;background:none!important;box-shadow:none!important;border:0!important;transform:none!important;position:static!important}
html body .dx.dxk-pd.stg .dx-how .dx-hh b{font:900 17px Fraunces,Georgia,serif!important;color:#14213D!important}
html body .dx.dxk-pd.stg .dx-how .dx-hh i{display:none!important}
html body .dx.dxk-pd.stg .dx-how .dx-hh em{margin-left:auto;font:800 13px 'Nunito Sans',sans-serif!important;font-style:normal!important;color:#5D4B44!important}
html body .dx.dxk-pd.stg .dx-how p{display:flex;align-items:center;gap:8px;margin:0!important;padding:5px 0!important;border:0!important;border-top:1px solid #EBD9B4!important;font:800 15px/1.3 'Nunito Sans',sans-serif!important;color:#14213D!important}
html body .dx.dxk-pd.stg .dx-how p span{flex:none;font-size:18px!important}
</style>
<script>/* howplay */
setInterval(() => { try { document.querySelectorAll('.dx.dxk-pd.stg:not([data-hp])').forEach(dx => { const h = dx.querySelector('.dx-how'), r = dx.querySelector('.dx-rules'); if (!h || !r) return; dx.dataset.hp = 1; r.insertAdjacentElement('afterend', h); }); } catch (e) {} }, 150);
</script>
'''
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('howplay ok')
