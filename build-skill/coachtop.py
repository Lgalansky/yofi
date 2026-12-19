# coachtop (Dec 19, user: "hanged" on Improve in the opening): any pop that opens while the opening (#fv) is on screen,
# e.g. "need more coins" after tapping Improve with no coins, opened underneath it and the screen looked frozen. Pops
# now lift above the opening while they are open.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* coachtop */' in s: sys.exit('coachtop already applied')
X = """<script>/* coachtop */
(() => { let home = null, nx = null;
  setInterval(() => { try { const c = document.getElementById('coach'), fv = document.getElementById('fv'); if (!c) return;
    if (fv && c.classList.contains('on') && c.parentElement !== document.body) { home = c.parentElement; nx = c.nextSibling; document.body.appendChild(c); c.classList.add('frw-top'); }
    else if (!c.classList.contains('on') && home && c.parentElement === document.body && !c.dataset.frwKeep) { c.classList.remove('frw-top'); home.insertBefore(c, nx && nx.parentNode === home ? nx : null); home = null; }
  } catch (e) {} }, 120); })();
</script>
"""
k = s.rfind('</body>'); s = s[:k] + X + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('coachtop ok')
