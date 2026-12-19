# imscore (Dec 19, user mock): the Improve score panel shows the current medal with "Photo score" next to it, then
# "Gold at 70" (the "57 → 61" arrow and second medal are gone; the gain shows as the green bar and on the button).
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* imscore */' in s: sys.exit('imscore already applied')
X = """<style>/* imscore */
html body .imk-row .imk-ar,html body .imk-row .imk-ar + .imk-m{display:none!important}
html body .imk-row .imk-ps{flex:1;font:900 21px/1.05 Fraunces,serif;color:#14213D;text-align:center;margin:0 4px}
</style>
<script>/* imscore */
(() => { const fix = () => { document.querySelectorAll('.imk-row').forEach(r => { if (r.querySelector('.imk-ps')) return; const m = r.querySelector('.imk-m'); if (m) m.insertAdjacentHTML('afterend', '<span class="imk-ps">Photo<br>score</span>'); }); };
  new MutationObserver(fix).observe(document.documentElement, { childList: true, subtree: true }); })();
</script>
"""
k = s.rfind('</body>'); s = s[:k] + X + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('imscore ok')
