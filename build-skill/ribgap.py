# Skill preview (Dec 18, user: "space between the ribbon and 'Tonight's jackpot' — make all other pops use that as
# standard"): the first line under the ribbon sits the same distance below it on every game screen as on the Jackpot
# Duel (6px up into the ribbon's tail area, measured from the ribbon's bottom edge to the top of the first text).
# Usage: python3 build-skill/ribgap.py in.html out.html   (preview: after howpanel.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* ribgap */' in s: sys.exit('ribgap already applied')
JS = r"""<script>/* ribgap */
(() => { const GAP = -6;
  setInterval(() => { try { const sh = document.querySelector('#sheet.on'); if (!sh) return;
    const r = sh.querySelector('.stg-rib svg, .stt-rib svg'), t = sh.querySelector('.stj-pz small, .sf-pz small, .dc-pz small, .tc-band .stt-pz');
    if (!r || !t) return; let rb = r.getBoundingClientRect(); if (!rb.height) return;
    const w = sh.querySelector('.stt-wrap.tc'); if (w && sh.scrollTop < 2 && (sh.querySelector('#sheetBody') || sh).scrollTop < 2) { const dw = 120 - rb.bottom; if (Math.abs(dw) >= 1) { const mw = parseFloat(getComputedStyle(w).marginTop) || 0; w.style.setProperty('margin-top', (mw + dw) + 'px', 'important'); rb = r.getBoundingClientRect(); } }
    const d = GAP - (t.getBoundingClientRect().top - rb.bottom); if (Math.abs(d) < 1) return;
    const m = parseFloat(getComputedStyle(t).marginTop) || 0; t.style.setProperty('margin-top', (m + d) + 'px', 'important');
  } catch (e) {} }, 150); })();
</script>
"""
CSS = '<style>/* ribgap */ html body #sheet .pj:has(> .stt-wrap.tc),html body #sheet #sheetBody > :has(.stt-wrap.tc){overflow:visible!important;padding-top:0!important;margin-top:0!important}</style>\n'
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('ribgap ok')
