# missioncard (Dec 19, user mock "improve missions"): the mission card reads as a level goal.
#  Row 1: navy "LEVEL 1" pill, "Unlock Level 2" (serif), "2/4 photos at 70+" | the four photos (52px) with score chips
#  (gold at 70+, white below) and a blue check on photos at 70+ | ›. Row 2 (under a thin line): 🏆 "$100 Daily Free Roll",
#  🕗 8 PM, a progress bar and "0/100 votes ›" (taps open the Free Roll). No "Your mission" tab, no room name, no icon.
#  Runs after missionfr.py. Fix: the grid only applies while the app shows the card (it hides it with an inline display:none
#  on other tabs; the grid rule had kept it on screen over Games).
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* missioncard */' in s: sys.exit('missioncard already applied')
OLD = "r.innerHTML = '<span class=\"t\" aria-hidden=\"true\">🏆</span><b>$100 Free Roll</b><span class=\"bar\"><i></i></span><em></em><span class=\"go\" aria-hidden=\"true\">›</span>';"
assert s.count(OLD) == 1
s = s.replace(OLD, "r.innerHTML = '<span class=\"t\" aria-hidden=\"true\">🏆</span><b>$100 Daily Free Roll</b><span class=\"tm\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><circle cx=\"12\" cy=\"12\" r=\"9\" fill=\"none\" stroke=\"#2F6FE4\" stroke-width=\"2.4\"/><path d=\"M12 7v5.5l3.5 2\" fill=\"none\" stroke=\"#2F6FE4\" stroke-width=\"2.4\" stroke-linecap=\"round\"/></svg>8 PM</span><span class=\"bar\"><i></i></span><em></em><span class=\"go\" aria-hidden=\"true\">›</span>';", 1)
s = s.replace("const em = r.querySelector('em'), t = ok ? 'Entry earned ✓' : n + '/100 votes';", "const em = r.querySelector('em'), t = ok ? 'Entry earned ✓' : n + '/100 votes';", 1)
Z = 'html:is(#mcA,#mcB,#mcC,#mcD,#mcE,html) body:is(#mcF,#mcG,#mcH,#mcI,#mcJ,body) #shell #gmV.gm-v'
CSS = f"""<style>/* missioncard */
{Z}:not([style*="display: none"]):not([style*="display:none"]){{display:grid!important;grid-template-columns:auto 1fr auto;grid-template-areas:'a b c' 'd d d';align-items:center;column-gap:0;row-gap:0;padding:14px 12px 12px 16px!important;border-radius:24px!important;box-shadow:0 10px 24px -12px rgba(20,33,61,.35),inset 0 0 0 2px #EFE2C6!important}}
{Z} .gm-mis,{Z} .gm-ic{{display:none!important}}
{Z} .gm-v1{{grid-area:a;display:flex;flex-direction:column;align-items:flex-start;gap:3px;padding-right:8px;margin:0!important;min-width:0}}
{Z} .gm-v1 .mc-lv{{display:inline-block;padding:4px 10px 3px;border-radius:8px;background:#2D4E86;color:#fff;font:900 11px/1 'Nunito Sans',sans-serif;letter-spacing:.06em}}
{Z} .gm-v1 .mc-t{{font:900 17px/1.05 'Fraunces',serif!important;color:#14213D!important;white-space:nowrap;margin:2px 0 0}}
{Z} .gm-v1 .mc-s{{font:800 14px/1.1 'Nunito Sans',sans-serif!important;color:#14213D!important;font-style:normal!important;white-space:nowrap}}
{Z} .gm-v2{{grid-area:b;display:flex!important;justify-content:space-between;gap:4px;padding-left:8px;border-left:1.5px solid #E6D3A8;margin:0!important;min-width:0}}
{Z} .gm-v2 .gm-th{{position:relative;width:auto!important;flex:1 1 0;max-width:52px;aspect-ratio:1;height:auto!important;border-radius:12px!important;overflow:visible!important;margin:0 0 10px!important}}
{Z} .gm-v2 .gm-th img{{width:100%!important;height:100%!important;object-fit:cover;border-radius:12px!important;display:block}}
{Z} .gm-v2 .gm-th b{{left:50%!important;right:auto!important;bottom:-10px!important;top:auto!important;transform:translateX(-50%)!important;min-width:28px!important;height:20px!important;font:900 12px/20px 'Nunito Sans',sans-serif!important}}
{Z} .gm-v2 .gm-th .shb{{display:none!important}}
{Z} .gm-v2 .gm-th.mc-ok::after{{content:'';position:absolute;right:-5px;top:-6px;width:18px;height:18px;border-radius:50%;background:#2F6FE4 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6 12.5l4 4 8-9' fill='none' stroke='%23fff' stroke-width='3.2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/12px no-repeat;box-shadow:0 0 0 2px #fff}}
{Z} .gm-go{{grid-area:c;position:static!important;margin:0 0 8px 4px!important;width:20px!important;height:auto!important;background:none!important;box-shadow:none!important;border:0!important;color:#2D4E86!important;font:900 24px/1 'Nunito Sans',sans-serif!important;padding:0!important;transform:none!important}}
{Z} .gm-fr{{grid-area:d;position:static!important;display:grid!important;grid-template-columns:auto 1fr auto;grid-template-areas:'t b tm' 't bar em';column-gap:8px;row-gap:6px;margin:10px 0 0!important;padding:10px 2px 0!important;border-top:1.5px solid #E6D3A8!important}}
{Z} .gm-fr .t{{grid-area:t;font-size:30px!important;line-height:1}}
{Z} .gm-fr b{{grid-area:b;font:900 18px/1 'Fraunces',serif!important;color:#14213D!important}}
{Z} .gm-fr .tm{{grid-area:tm;display:flex;align-items:center;gap:5px;justify-self:end;font:900 14px/1 'Nunito Sans',sans-serif;color:#14213D}}
{Z} .gm-fr .tm svg{{width:17px;height:17px}}
{Z} .gm-fr .bar{{grid-area:bar;height:10px!important}}
{Z} .gm-fr em{{grid-area:em;justify-self:end;font:900 14px/1 'Nunito Sans',sans-serif!important;color:#2D4E86}}
{Z} .gm-fr .go{{display:none}}
{Z} .gm-fr em::after{{content:' ›';font-size:16px}}
</style>
"""
JS = r"""<script>/* missioncard */
(() => {
  const fix = () => { try { const v = document.getElementById('gmV'); if (!v) return; const v1 = v.querySelector('.gm-v1'); if (!v1) return;
    const lvT = ((v.querySelector('.gm-ic') || {}).dataset || {}).lv || '', lv = +(lvT.match(/\d+/) || [1])[0];
    const ths = [...v.querySelectorAll('.gm-v2 .gm-th')], sc = ths.map(t => +((t.querySelector('b') || {}).textContent || 0));
    const at = sc.filter(n => n >= 70).length, need = 4, em = v1.querySelector('em'), raw = em ? em.textContent : '';
    if (!v1.querySelector('.mc-lv')) v1.dataset.nx = (raw.match(/Level\s*(\d+)/) || [])[1] || ''; const nx = v1.dataset.nx;
    const sig = [lv, at, nx, ths.length].join('|');
    ths.forEach((t, i) => t.classList.toggle('mc-ok', sc[i] >= 70));
    if (v1.dataset.mc === sig && v1.querySelector('.mc-lv')) return; v1.dataset.mc = sig;
    v1.innerHTML = `<span class="mc-lv">LEVEL ${lv}</span><b class="mc-t">${nx ? 'Unlock Level ' + nx : 'Top level'}</b><em class="mc-s">${nx ? Math.min(at, need) + '/' + need + ' photos at 70+' : 'All rooms open'}</em>`;
  } catch (e) {} };
  setInterval(fix, 600); new MutationObserver(fix).observe(document.body, { childList: true, subtree: true });
})();
</script>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('missioncard ok')
