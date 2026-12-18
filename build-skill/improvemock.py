# Skill preview (Dec 18, user's mock of the Improve pop): wide rounded photo (no tilt); goal panel reads
# "62 → 66 | Gold at 70", the bar, "4 more points to Gold after upgrade", "Earn 10 coins per vote at Gold",
# "Raid protection at 80" with thin dividers; touch-up tiles show the +N as a pale blue chip under the name.
# Usage: python3 build-skill/improvemock.py in.html out.html   (preview: after stageimprove.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* improvemock */' in s: sys.exit('improvemock already applied')
JS = r"""<script>/* improvemock */
setInterval(() => { try { document.querySelectorAll('.im3.sti .im3-card').forEach(c => {
  const tg = document.querySelector('.im3.sti #i3Go .im3-tgt'), cur = c.querySelector('.im3-goal .im3-md b'), g = c.querySelector('.im3-h .im3-md b'), h = c.querySelector('.im3-h'), pay = c.querySelector('.im3-pay');
  if (!cur || !g || !h) return;
  const to = tg ? +tg.textContent : +cur.textContent, goal = +g.textContent, lv = (h.textContent.match(/Unlock\s+(\w+)/) || [])[1] || 'Gold';
  const sig = cur.textContent + '|' + to + '|' + goal; if (c.dataset.imk === sig) return; c.dataset.imk = sig;
  c.querySelectorAll('.imk-row,.imk-ln').forEach(x => x.remove());
  const left = goal - to, line = left > 0 ? `${left} more point${left === 1 ? '' : 's'} to ${lv} after upgrade` : `Reaches ${lv}!`;
  c.insertAdjacentHTML('afterbegin', `<div class="imk-row"><span class="imk-m s">${cur.textContent}</span><b class="imk-ar">→</b><span class="imk-m s">${to}</span><i class="imk-dv"></i><span class="imk-gl">${lv} at</span><span class="imk-m g">${goal}</span></div>`);
  c.querySelector('.im3-goal').insertAdjacentHTML('afterend', `<p class="imk-ln">${line}</p>`);
  if (pay && !/at \w+$/.test(pay.textContent.trim())) pay.lastChild.textContent = pay.textContent.trim() + ' at ' + lv;
}); } catch (e) {} }, 150);
</script>
"""
CSS = r"""<style>/* improvemock */
html body .gl.im3.sti .im3-ph,html body #studio .gl.im3.sti .im3-ph{width:100%!important;max-width:none!important;height:auto!important;aspect-ratio:2/1!important;margin:6px 0 12px!important;padding:0!important;border-radius:18px!important;border:3px solid #fff!important;transform:none!important;overflow:hidden;box-shadow:0 8px 18px -10px rgba(10,20,60,.6)!important}
html body .im3.sti .im3-ph img{border-radius:0!important}
html body .im3.sti .im3-ph .im3-hold{transform:translateX(-50%) scale(.9)!important}
html body .im3.sti .im3-goal .im3-md,html body .im3.sti .im3-h{display:none!important}
html body .im3.sti .im3-goal{margin:10px 0 4px!important}
html body .im3.sti .imk-row{display:flex;align-items:center;justify-content:center;gap:10px}
html body .im3.sti .imk-m{display:grid;place-items:center;width:58px;height:58px;border-radius:50%;font:900 26px Fraunces,Georgia,serif;color:#14213D}
html body .im3.sti .imk-m.s{background:radial-gradient(circle at 35% 28%,#fff,#E3E7EF 55%,#B9C0CF);box-shadow:inset 0 0 0 3px #C9CFDB,0 3px 0 #A7AFBF}
html body .im3.sti .imk-m.g{background:radial-gradient(circle at 35% 28%,#FFF7C2,#FFD24A 45%,#F0A818);box-shadow:inset 0 0 0 3px #E39A12,0 3px 0 #B87808}
html body .im3.sti .imk-ar{font:900 26px 'Nunito Sans',sans-serif;color:#2A5FDC}
html body .im3.sti .imk-dv{width:1px;height:40px;background:#E2CDA0;margin:0 2px}
html body .im3.sti .imk-gl{white-space:nowrap;font:900 19px 'Nunito Sans',sans-serif;color:#14213D}
html body .im3.sti .imk-ln{margin:2px 0 0;padding-bottom:8px;border-bottom:1px solid #E2CDA0;font:800 16px 'Nunito Sans',sans-serif;color:#14213D}
html body .im3.sti .im3-pay{margin:8px 0 0!important;padding-bottom:8px;border-bottom:1px solid #E2CDA0;font-size:17px!important;color:#14213D!important}
html body .im3.sti .im3-shd{margin-top:6px!important;border:0!important;padding-top:0!important}
html body .im3.sti .im3-t em{position:static!important;display:inline-block;margin-top:4px;padding:1px 12px!important;border-radius:99px!important;background:#DCE7FB!important;color:#14213D!important;font:900 14px 'Nunito Sans',sans-serif!important;box-shadow:none!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('improvemock ok')
