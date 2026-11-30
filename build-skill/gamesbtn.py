# Skill preview: Compete becomes a big gold "Games" button in the centre of the bottom menu (user decision B, step 1).
#  Menu: Vote · 🏆 Games · Gallery. The raised gold button opens the same Compete screen as before (jackpots,
#  tournaments, quick games, Challenge a friend). A red count shows how many games are live right now.
#  Nothing else moves yet.
# Usage: python3 build-skill/gamesbtn.py in.html out.html  (run after jptile.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
JS = r'''
// ---- Compete → gold Games button in the centre ----
(() => { const paint = () => { const b = document.getElementById('segGallery'); if (!b) return;
    if (!b.dataset.gb) { b.dataset.gb = 1; b.classList.add('gb-btn'); b.innerHTML = '<span class="gb-ic">🏆</span><span class="gb-lb">Games</span><i class="gb-n" hidden></i>'; b.setAttribute('aria-label', 'Games'); }
    let n = 0; try { n = (typeof lgxTiles === 'function' ? lgxTiles() : []).length; } catch (e) {}
    const c = b.querySelector('.gb-n'); if (c) { c.hidden = !n; c.textContent = n; } };
  setInterval(() => { try { paint(); } catch (e) {} }, 800); setTimeout(paint, 100); })();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
s = s.replace(a, JS + a)
CSS = r'''
html body nav #segJudge{order:1}html body nav.seg #segGallery.gb-btn.gb-btn{order:2}html body nav #segStudio{order:3}
html body nav.seg #segGallery.gb-btn.gb-btn{position:relative;flex:0 0 84px!important;align-self:flex-end;display:flex!important;flex-direction:column;align-items:center;justify-content:center;width:84px!important;height:84px!important;min-height:84px!important;max-height:84px!important;margin:-34px 4px 2px!important;padding:0!important;border:0;border-radius:50%!important;
  background:radial-gradient(circle at 50% 32%,#FFE58A,#E0A82E 70%,#C98E1C)!important;background-image:radial-gradient(circle at 50% 32%,#FFE58A,#E0A82E 70%,#C98E1C)!important;box-shadow:0 0 0 5px #F6EFE3,0 10px 20px -8px rgba(0,0,0,.5)!important;color:#3A2600!important}
html body nav.seg #segGallery.gb-btn.gb-btn[aria-pressed="true"]{background-image:radial-gradient(circle at 50% 32%,#FFE58A,#E0A82E 70%,#C98E1C)!important;color:#3A2600!important;box-shadow:0 0 0 5px #F6EFE3,0 0 0 8px #2D4E86,0 10px 20px -8px rgba(0,0,0,.5)!important}
html body #shell > nav.seg #segGallery.gb-btn.gb-btn{border-radius:50%!important;height:84px!important;min-height:84px!important}
html body nav.seg #segGallery.gb-btn.gb-btn .gb-ic{font-size:2rem;line-height:1}
html body nav.seg #segGallery.gb-btn.gb-btn .gb-lb{font:900 .78rem 'Nunito Sans',sans-serif;margin-top:1px}
html body nav.seg #segGallery.gb-btn.gb-btn .gb-n{position:absolute;right:4px;top:2px;min-width:20px;height:20px;border-radius:99px;background:#E23B3B;color:#fff;font:900 .7rem 'Nunito Sans',sans-serif;font-style:normal;display:grid;place-items:center;box-shadow:0 0 0 2px #fff}
html body nav.seg #segGallery.gb-btn.gb-btn .gb-n[hidden]{display:none}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('gamesbtn ok')
