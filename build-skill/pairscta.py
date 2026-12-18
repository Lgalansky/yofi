# Skill preview (Dec 18, user): the Pairs Duel button always reads "Enter duel · $1" like the other duels, even when the
# balance is short (tapping it still opens Add cash first).
# Usage: python3 build-skill/pairscta.py in.html out.html   (preview: after ribgap.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* pairscta */' in s: sys.exit('pairscta already applied')
JS = r"""<script>/* pairscta */
setInterval(() => { try { document.querySelectorAll('#sheet.on .dx [data-dxgo], #sheet.on .pp-btn[data-go]').forEach(b => {
  if (!/Add cash to play/.test(b.textContent)) return; const d = b.closest('.dx'), fee = d && (d.textContent.match(/Entry each\s*\$([\d.]+)/) || [])[1];
  b.innerHTML = `Enter duel · $${fee || 1}`; b.disabled = false; }); } catch (e) {} }, 150);
</script>
"""
k = s.rfind('</body>'); s = s[:k] + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('pairscta ok')
