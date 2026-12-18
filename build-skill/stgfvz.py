# Skill preview (Dec 18, bug: "got stuck improving"): in the welcome flow the glow-up stage was drawn under the
# welcome overlay (#fv z 2147483000 vs #stgHost 2000), so the screen stayed blurred. Lift #stgHost above #fv
# whenever the stage came from inside #fv.
# Usage: python3 build-skill/stgfvz.py in.html out.html   (preview: after votecalm.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* stgfvz */' in s: sys.exit('stgfvz already applied')
JS = r"""<script>/* stgfvz */
setInterval(() => { try { const h = document.getElementById('stgHost'); if (!h) return;
  const inFv = !!(h.firstElementChild && document.querySelector('#fv .im3host') && [...document.querySelectorAll('#fv .im3host')].some(x => x.innerHTML.includes('<!--stg-->')));
  const z = inFv ? '2147483500' : ''; if (h.style.zIndex !== z) h.style.zIndex = z; } catch (e) {} }, 100);
</script>
"""
k = s.rfind('</body>'); s = s[:k] + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('stgfvz ok')
