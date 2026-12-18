# Skill preview (Dec 18, user: "we should use medals"): the glow-up result uses the same medals as the Improve pop:
# old and new score as medals (silver below 70, gold 70-79, blue-ribbon tails), the goal on the bar as a gold medal.
# Usage: python3 build-skill/glowmedals.py in.html out.html   (preview: after improvemock.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* glowmedals */' in s: sys.exit('glowmedals already applied')
JS = r"""<script>/* glowmedals */
(() => {
  const M = (k, n) => `<svg viewBox="0 0 100 120" aria-hidden="true"><defs><radialGradient id="gmd${k}" cx=".35" cy=".28" r=".8">${k === 'g' ? '<stop offset="0" stop-color="#FFF7C2"/><stop offset=".45" stop-color="#FFD24A"/><stop offset="1" stop-color="#F0A818"/>' : '<stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#E3E7EF"/><stop offset="1" stop-color="#B9C0CF"/>'}</radialGradient></defs><path d="M30 78 20 116 34 106 42 118 50 82Z" fill="#2A5FDC"/><path d="M70 78 80 116 66 106 58 118 50 82Z" fill="#1C45B5"/><circle cx="50" cy="50" r="46" fill="url(#gmd${k})"/><circle cx="50" cy="50" r="46" fill="none" stroke="${k === 'g' ? '#E39A12' : '#C9CFDB'}" stroke-width="4"/><circle cx="50" cy="50" r="36" fill="none" stroke="${k === 'g' ? '#E39A12' : '#B9C0CF'}" stroke-width="2" opacity=".8"/></svg><b>${n}</b>`;
  const kind = n => n >= 70 ? 'g' : 's';
  setInterval(() => { try { document.querySelectorAll('.stg-sheet').forEach(sh => {
    const cur = sh.querySelector('.im3-jump .im3-md.cur b, .im3-jump .gm-md:not(.new) b'), gain = +(((sh.querySelector('.stg-tag') || {}).textContent || '').match(/\d+/) || [0])[0];
    sh.querySelectorAll('.im3-jump .im3-md:not([data-gm])').forEach(m => { let n = +(m.querySelector('b') || m).textContent; if (m.classList.contains('new') && cur && gain) n = +cur.textContent + gain; if (!n) return; m.dataset.gm = 1; m.className = 'gm-md ' + kind(n) + (m.classList.contains('new') ? ' new' : ''); m.innerHTML = M(kind(n), n); });
    sh.querySelectorAll('.stg-med:not([data-gm])').forEach(m => { const n = +(m.querySelector('b') || m).textContent; if (!n) return; m.dataset.gm = 1; m.className = 'gm-md g goal'; m.innerHTML = M('g', n); });
  }); } catch (e) {} }, 150);
})();
</script>
"""
CSS = r"""<style>/* glowmedals */
html body .stg-sheet .gm-md{position:relative;display:block;flex:none;width:62px;height:74px;margin-bottom:-12px}
html body .stg-sheet .gm-md.new{width:76px;height:91px}
html body .stg-sheet .gm-md.goal{width:56px;height:67px;margin:0 0 -10px -10px}
html body .stg-sheet .gm-md svg{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 3px 3px rgba(20,33,61,.3))}
html body .stg-sheet .gm-md b{position:absolute;left:0;right:0;top:0;height:83%;display:grid;place-items:center;font:900 25px Fraunces,Georgia,serif;color:#14213D}
html body .stg-sheet .gm-md.new b{font-size:31px}html body .stg-sheet .gm-md.goal b{font-size:21px}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('glowmedals ok')
