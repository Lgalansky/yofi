# Skill preview (Dec 19, user mock of Pairs/Photo Duel: "text too close to the cream card — make it a rule"): on every
# game screen the last line on the blue band sits 24px above the top of the photos, and the links under the photos
# (Milo ✎ / Change rival) sit 20px below them. The blue band follows the photos down.
# Usage: python3 build-skill/bandgap.py in.html out.html   (preview: after pairscta.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* bandgap */' in s: sys.exit('bandgap already applied')
JS = r"""<script>/* bandgap */
(() => { const GAP = 24;
  const pairs = [['.dc-pz', '.dx-vs'], ['.stj-pz', '.pj-vs'], ['.tc-band .stt-pz', '.stt-ph']];
  setInterval(() => { try { const sh = document.querySelector('#sheet.on'); if (!sh) return;
    for (const [tq, pq] of pairs) { const t = sh.querySelector(tq), ph = sh.querySelector(pq); if (!t || !ph) continue;
      const last = t.lastElementChild || t; const tb = last.getBoundingClientRect().bottom, pt = ph.getBoundingClientRect().top; if (!tb || !pt) continue;
      const d = GAP - (pt - tb); if (Math.abs(d) >= 1) { const m = parseFloat(getComputedStyle(last).marginBottom) || 0; last.style.setProperty('margin-bottom', (m + d) + 'px', 'important'); }
      const dx = ph.closest('.dx.dc'); if (dx) { const h = (ph.offsetTop + 46) + 'px'; if (dx.style.getPropertyValue('--dcH') !== h) dx.style.setProperty('--dcH', h); } }
  } catch (e) {} }, 150); })();
</script>
"""
CSS = """<style>/* bandgap */
html body #sheet .dx.stg.dc .dx-vs{margin-bottom:20px!important}
html body #sheet .dx.stg.dc .dx-chg.mid .dx-mini,html body #sheet .dx.stg.dc .dx-chg.mid > i:first-child{display:none!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('bandgap ok')
