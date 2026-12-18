# Skill preview (Dec 18, user's mock of the Improve pop): wide rounded photo (no tilt); goal panel reads
# "62 → 66 | Gold at 70", the bar, "4 more points to Gold after upgrade", "Earn 10 coins per vote at Gold",
# "Raid protection at 80" with thin dividers; touch-up tiles show the +N as a pale blue chip under the name.
# Usage: python3 build-skill/improvemock.py in.html out.html   (preview: after stageimprove.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* improvemock2 */' in s: sys.exit('improvemock already applied')
JS = r"""<script>/* improvemock */ /* improvemock2 */
const MED = (k, n) => { const L = k === 'g' ? '#B8860B' : '#8A93A3', T = '#2A5FDC';
  const leaves = [...Array(6)].map((_, i) => { const a = 120 + i * 22; const r = a * Math.PI / 180; const x = 50 + 38 * Math.cos(r), y = 50 + 38 * Math.sin(r);
    return `<ellipse cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" rx="3.2" ry="7" transform="rotate(${a + 90} ${x.toFixed(1)} ${y.toFixed(1)})" fill="${L}" opacity=".75"/><ellipse cx="${(100 - x).toFixed(1)}" cy="${y.toFixed(1)}" rx="3.2" ry="7" transform="rotate(${-(a + 90)} ${(100 - x).toFixed(1)} ${y.toFixed(1)})" fill="${L}" opacity=".75"/>`; }).join('');
  return `<span class="imk-m ${k}"><svg viewBox="0 0 100 120" aria-hidden="true"><path d="M30 78 20 116 34 106 42 118 50 82Z" fill="${T}"/><path d="M70 78 80 116 66 106 58 118 50 82Z" fill="#1C45B5"/><circle cx="50" cy="50" r="46" fill="url(#imk${k})"/><circle cx="50" cy="50" r="46" fill="none" stroke="${k === 'g' ? '#E39A12' : '#C9CFDB'}" stroke-width="4"/><circle cx="50" cy="50" r="36" fill="none" stroke="${k === 'g' ? '#E39A12' : '#B9C0CF'}" stroke-width="2" opacity=".8"/><defs><radialGradient id="imk${k}" cx=".35" cy=".28" r=".8">${k === 'g' ? '<stop offset="0" stop-color="#FFF7C2"/><stop offset=".45" stop-color="#FFD24A"/><stop offset="1" stop-color="#F0A818"/>' : '<stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#E3E7EF"/><stop offset="1" stop-color="#B9C0CF"/>'}</radialGradient></defs></svg><b>${n}</b></span>`; };
setInterval(() => { try { document.querySelectorAll('.im3.sti .im3-card').forEach(c => {
  const tg = document.querySelector('.im3.sti #i3Go .im3-tgt'), cur = c.querySelector('.im3-goal .im3-md b'), g = c.querySelector('.im3-h .im3-md b'), h = c.querySelector('.im3-h'), pay = c.querySelector('.im3-pay');
  if (!cur || !g || !h) return;
  const to = tg ? +tg.textContent : +cur.textContent, goal = +g.textContent, lv = (h.textContent.match(/Unlock\s+(\w+)/) || [])[1] || 'Gold';
  const sig = cur.textContent + '|' + to + '|' + goal; if (c.dataset.imk === sig) return; c.dataset.imk = sig;
  c.querySelectorAll('.imk-row,.imk-ln').forEach(x => x.remove());
  const left = goal - to, line = left > 0 ? `${left} more point${left === 1 ? '' : 's'} to ${lv} after upgrade` : `Reaches ${lv}!`;
  c.insertAdjacentHTML('afterbegin', `<div class="imk-row">${MED('s', cur.textContent)}<b class="imk-ar">→</b>${MED('s', to)}<i class="imk-dv"></i><span class="imk-gl">${lv} at</span>${MED('g', goal)}</div>`);
  if (pay && !/at \w+$/.test(pay.textContent.trim())) pay.lastChild.textContent = pay.textContent.trim() + ' at ' + lv;
}); } catch (e) {} }, 150);
</script>
"""
CSS = r"""<style>/* improvemock */ /* improvemock2 */
html body .gl.im3.sti .im3-ph,html body #studio .gl.im3.sti .im3-ph{width:100%!important;max-width:none!important;height:auto!important;aspect-ratio:2/1!important;margin:6px 0 12px!important;padding:0!important;border-radius:18px!important;border:3px solid #fff!important;transform:none!important;overflow:hidden;box-shadow:0 8px 18px -10px rgba(10,20,60,.6)!important}
html body .im3.sti .im3-ph img{border-radius:0!important}
html body .im3.sti .im3-ph .im3-hold{transform:translateX(-50%) scale(.9)!important}
html body .im3.sti .im3-goal .im3-md,html body .im3.sti .im3-h{display:none!important}
html body .im3.sti .im3-goal{margin:16px 0 4px!important}
html body .im3.sti .imk-row{display:flex;align-items:center;justify-content:center;gap:10px}
html body .im3.sti .imk-m{position:relative;display:block;width:60px;height:72px;margin-bottom:-12px}html body .im3.sti .imk-m.g{width:76px;height:91px}html body .im3.sti .imk-m svg{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 3px 3px rgba(20,33,61,.3))}html body .im3.sti .imk-m b{position:absolute;left:0;right:0;top:0;height:83%;display:grid;place-items:center;font:900 24px Fraunces,Georgia,serif;color:#14213D}html body .im3.sti .imk-m.g b{font-size:31px}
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
