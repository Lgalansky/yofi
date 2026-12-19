# missionfr (Dec 19, user: "extend the mission bar with a second line"): the Your mission card gets a second line for
# today's Daily Free Roll: trophy, "$100 Free Roll", a thin gold bar and "12/100 votes today" ("Entry earned ✓" at 100).
# Tapping the line opens the Free Roll. Keeps the day's goal in view all day.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* missionfr */' in s: sys.exit('missionfr already applied')
B = "window.__frlTest = () => vfTile('frl');"
assert s.count(B) == 1
s = s.replace(B, B + " window.__frDV = () => { const td = new Date().toDateString(); return S && S.dt && S.dt.d === td ? Math.max(0, (S.votes || 0) - S.dt.b) : 0; };", 1)
X = r"""<style>/* missionfr */
#shell .gm-v .gm-fr{position:absolute;left:14px;right:14px;bottom:9px;display:flex;align-items:center;gap:8px;margin:0;padding:8px 2px 0;border:0;border-top:1.5px dashed #E6D6B8;background:none;font:800 13px/1 'Nunito Sans',sans-serif;color:#2D4E86;cursor:pointer;text-align:left}
#shell .gm-v .gm-fr .t{font-size:16px;line-height:1}
#shell .gm-v .gm-fr b{font:900 14px/1 'Fraunces',serif;color:#14213D;white-space:nowrap}
#shell .gm-v .gm-fr .bar{flex:1;height:8px;border-radius:5px;background:#EFE4CF;overflow:hidden;box-shadow:inset 0 1px 2px rgba(0,0,0,.08)}
#shell .gm-v .gm-fr .bar i{display:block;height:100%;border-radius:5px;background:linear-gradient(90deg,#F6D46A,#E0A82E);transition:width .6s ease}
#shell .gm-v .gm-fr em{font-style:normal;white-space:nowrap;color:#2D4E86}
#shell .gm-v .gm-fr em.ok{color:#2E8B47}
#shell .gm-v .gm-fr .go{color:#2D4E86;font-size:16px}
html:is(#mfA,#mfB,#mfC,html) body:is(#mfD,#mfE,#mfF,body) #shell .gm-v:has(.gm-fr){padding-bottom:46px!important}
</style>
<script>/* missionfr */
(() => {
  const paint = () => { try { const v = document.querySelector('#shell .gm-v'); if (!v || !window.__frDV) return;
    const n = Math.min(100, window.__frDV()), ok = n >= 100;
    let r = v.querySelector('.gm-fr');
    if (!r) { r = document.createElement('button'); r.className = 'gm-fr'; r.type = 'button'; r.setAttribute('aria-label', 'Open the Daily Free Roll');
      r.innerHTML = '<span class="t" aria-hidden="true">🏆</span><b>$100 Free Roll</b><span class="bar"><i></i></span><em></em><span class="go" aria-hidden="true">›</span>';
      r.onclick = e => { e.stopPropagation(); if (window.__frPage) window.__frPage(); }; v.appendChild(r); }
    r.querySelector('.bar i').style.width = n + '%';
    const em = r.querySelector('em'), t = ok ? 'Entry earned ✓' : n + '/100 votes'; if (em.textContent !== t) em.textContent = t; em.classList.toggle('ok', ok);
  } catch (e) {} };
  setInterval(paint, 700); new MutationObserver(paint).observe(document.body, { childList: true, subtree: true });
})();
</script>
"""
k = s.rfind('</body>'); s = s[:k] + X + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('missionfr ok')
