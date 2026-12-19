# siteclean (Dec 19, user: "take 'Choose your photo' off the website: we want you to enter the Free Roll, and that has a
# unique category"): the landing page keeps one main button, "Win $100 free today", plus "How it works". The
# "Choose your photo" button, "or try one of ours" and the three sample photos are gone. The line under the headline
# reads "Vote on photos. Win your share of $100 every day." (was "Get your first photo scored free.").
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* siteclean */' in s: sys.exit('siteclean already applied')
CSS = """<style>/* siteclean */
html body #landing #obPick,html body #landing .ob-or,html body #landing .ob-smp{display:none!important}
</style>
"""
JS = """<script>/* siteclean */
setInterval(() => { try { const t = document.querySelector('#landing .ca-sub'); if (t && t.textContent !== 'Vote on photos. Win your share of $100 every day.') t.textContent = 'Vote on photos. Win your share of $100 every day.'; } catch (e) {} }, 300);
</script>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('siteclean ok')
