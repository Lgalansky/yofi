# improveanim (Dec 19, user: "the improve screen 2 needs an animation with the score increasing"): on the glow-up
# result, the new score medal counts up from the old score, the green part of the bar fills, the "+N points" tag pops
# in, and the medal bumps when it lands (with a gold flash when it reaches Gold). Update (user): only that one medal
# shows (the old-score medal and arrow are hidden), so the number itself goes 57 → 65.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* improveanim */' in s: sys.exit('improveanim already applied')
X = """<style>/* improveanim */
.im3r .stg-tag.ia-in{animation:iaTag .5s cubic-bezier(.3,1.6,.5,1) both}
@keyframes iaTag{0%{transform:scale(.3) rotate(-14deg);opacity:0}100%{opacity:1}}
.im3r .im3-jump .gm-md.new.ia-bump{animation:iaBump .55s cubic-bezier(.3,1.7,.5,1)}
@keyframes iaBump{0%{transform:scale(1)}40%{transform:scale(1.28)}100%{transform:scale(1)}}
.im3r .im3-jump .gm-md.new.ia-gold::after{content:'';position:absolute;inset:-14px;border-radius:50%;background:radial-gradient(circle,rgba(255,214,90,.85),rgba(255,214,90,0) 70%);animation:iaFlash .9s ease-out forwards;pointer-events:none}
.im3r .im3-jump .gm-md.new{position:relative}
@keyframes iaFlash{0%{opacity:0;transform:scale(.4)}30%{opacity:1}100%{opacity:0;transform:scale(1.5)}}
.im3r .im3-ar.ia-wait,.im3r .stg-tag.ia-wait{opacity:0}
/* update (user): one medal only, counting up from the old score */
.im3r .im3-jump > .gm-md:first-child,.im3r .im3-jump > .im3-ar{display:none!important}
.im3r .im3-jump{justify-content:center!important}
</style>
<script>/* improveanim */
(() => {
  const run = r => { if (r.dataset.ia) return; r.dataset.ia = 1;
    const md = r.querySelectorAll('.im3-jump .gm-md'), nb = md[1] && md[1].querySelector('b'), ob = md[0] && md[0].querySelector('b');
    if (!nb || !ob) return; const a = +ob.textContent, b = +nb.textContent; if (!(b > a)) return;
    const seg = r.querySelector('.stg-bar s'), tag = r.querySelector('.stg-tag'), ar = r.querySelector('.im3-ar'), M = md[1];
    const wasGold = M.classList.contains('g'); if (wasGold && a < 70) { M.classList.remove('g'); M.classList.add('s'); }
    nb.textContent = a; if (tag) tag.classList.add('ia-wait'); if (ar) ar.classList.add('ia-wait');
    let w = ''; if (seg) { w = seg.style.width; seg.style.transition = 'none'; seg.style.width = '0%'; }
    setTimeout(() => { if (seg) { void seg.offsetWidth; seg.style.transition = 'width 1.1s cubic-bezier(.3,.7,.3,1)'; seg.style.width = w; }
      if (ar) { ar.classList.remove('ia-wait'); }
      const t0 = performance.now(), D = 1100, step = now => { const k = Math.min(1, (now - t0) / D), v = Math.round(a + (b - a) * (1 - Math.pow(1 - k, 3)));
        nb.textContent = v; if (wasGold && a < 70 && v >= 70 && !M.classList.contains('g')) { M.classList.remove('s'); M.classList.add('g'); M.classList.add('ia-gold'); }
        if (k < 1) requestAnimationFrame(step);
        else { M.classList.add('ia-bump'); if (tag) { tag.classList.remove('ia-wait'); tag.classList.add('ia-in'); } try { navigator.vibrate && navigator.vibrate(18); } catch (e) {} } };
      requestAnimationFrame(step); }, 650); };
  const scan = () => document.querySelectorAll('.im3r.stg:not([data-ia])').forEach(r => { if (r.querySelector('.im3-jump .gm-md + .im3-ar + .gm-md, .im3-jump .gm-md.new')) run(r); });
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
})();
</script>
"""
k = s.rfind('</body>'); s = s[:k] + X + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('improveanim ok')
