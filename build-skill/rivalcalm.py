# Skill preview (Dec 19, user): Rivals and History tabs keep their glossy NAVY score pills (1–1, 3–1…) on cream (user:
# "I prefer these navy buttons on the cream"); rival and history cards get the soft cream edge of the Vote screen cards; "Find a rival" is cream.
# Usage: python3 build-skill/rivalcalm.py in.html out.html   (preview: after shieldpop.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* rivalcalm */' in s: sys.exit('rivalcalm already applied')
JS = r"""<script>/* rivalcalm */
setInterval(() => { try { document.querySelectorAll('#gal b, #gal span, #gal em, #gal i, .gm b, .gm span, .gm em').forEach(p => {
  if (p.dataset.rc || p.children.length || !/^\d+–\d+$/.test(p.textContent.trim()) || !p.getClientRects().length) return; p.dataset.rc = 1; p.classList.add('rc-chip');
  let r = p; for (let i = 0; i < 6 && r; i++) { r = r.parentElement; if (r && r.getBoundingClientRect().width > 300) break; } if (r) r.classList.add('rc-card'); });
  document.querySelectorAll('button, div').forEach(f => { if (f.dataset.rcf || f.children.length > 4 || !/^\+?\s*Find a rival/.test(f.textContent.trim()) || f.getBoundingClientRect().width < 300) return; f.dataset.rcf = 1; f.classList.add('rc-card'); });
} catch (e) {} }, 250);
</script>
"""
CSS = """<style>/* rivalcalm */
html body .rc-card.rc-card{background:#FFFCF4!important;border:0!important;box-shadow:0 0 0 1.5px #E8DCC2,0 6px 14px -8px rgba(20,33,61,.35)!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('rivalcalm ok')
