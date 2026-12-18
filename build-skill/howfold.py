# Skill preview (Dec 18, user: "maybe How to play is a drop down"): the How to play card under the duel button is
# folded by default (one row "📷 How to play ⌄"); tapping it opens the 3 steps, tapping again folds them.
# Usage: python3 build-skill/howfold.py in.html out.html   (preview: after howplay.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* howfold */' in s: sys.exit('howfold already applied')
CSS = '''<style>/* howfold */
html body .dx.dxk-pd.stg .dx-how .dx-hh{cursor:pointer;margin:0!important}
html body .dx.dxk-pd.stg .dx-how .dx-hh::after{content:"⌄";margin-left:8px;font:900 18px/1 'Nunito Sans',sans-serif;color:#2A5FDC;transition:transform .2s}
html body .dx.dxk-pd.stg .dx-how.open .dx-hh::after{transform:rotate(180deg)}
html body .dx.dxk-pd.stg .dx-how .dx-hh em{margin-left:auto}
html body .dx.dxk-pd.stg .dx-how:not(.open) p{display:none!important}
html body .dx.dxk-pd.stg .dx-how.open .dx-hh{margin-bottom:4px!important}
</style>
<script>/* howfold */
document.addEventListener('click', e => { const hh = e.target.closest && e.target.closest('.dx.dxk-pd.stg .dx-how .dx-hh'); if (!hh) return; hh.parentElement.classList.toggle('open'); }, true);
</script>
'''
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('howfold ok')
