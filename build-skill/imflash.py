# imflash (Dec 19, user: tapping a touch-up option on Improve "flashes badly"): each tap re-renders the pop in its old
# layout and the restyle passes (stageimprove, improvemock, glowmedals) only ran on timers, so the raw layout showed for a
# moment. Those passes now also run straight after any change to the pop, before the screen paints.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* imflash */' in s: sys.exit('imflash already applied')
for k in ["setInterval(() => { try { document.querySelectorAll('.im3:not(.im3r):not([data-sti])')",
          "setInterval(() => { try { document.querySelectorAll('.im3.sti .im3-card')",
          "setInterval(() => { try { document.querySelectorAll('.stg-sheet')"]:
    assert s.count(k) == 1, k
    i = s.find(k); d = 0; j = i + len('setInterval')
    for x in range(j, len(s)):
        if s[x] == '(': d += 1
        elif s[x] == ')':
            d -= 1
            if d == 0: break
    body = s[j + 1:x]; c = body.rfind(','); fn, ms = body[:c], body[c + 1:].strip()
    s = s[:i] + f"(f => {{ (window.__i3fx = window.__i3fx || []).push(f); setInterval(f, {ms}); }})({fn})" + s[x + 1:]
JS = """<script>/* imflash */
(() => { let mo; const run = () => { mo.disconnect(); try { (window.__i3fx || []).forEach(f => f()); } catch (e) {} mo.takeRecords(); watch(); };
  const watch = () => mo.observe(document.body, { childList: true, subtree: true });
  mo = new MutationObserver(recs => { if (recs.some(r => { const t = r.target; return t.nodeType === 1 && (t.closest('.im3, .stg-sheet, .im3host') || [...r.addedNodes].some(n => n.nodeType === 1 && (n.matches('.im3, .stg-sheet') || n.querySelector('.im3, .stg-sheet')))); })) run(); });
  watch(); })();
</script>
"""
k = s.rfind('</body>'); s = s[:k] + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('imflash ok')
