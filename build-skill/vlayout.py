# Skill preview: Vote screen layout from the user's mock-up (Dec 14 evening, "Use this layout").
#  - Top: a cream header tray. Red 3D "Yofi" wordmark, cream cash and coin pills with gold edges (gold star coin),
#    navy avatar with a gold ring. When the earnings card ("1 photo earning · Collect") shows, it sits inside the tray.
#  - Bigger vote photos (narrower side margins).
#  - Paris strip: a gold Eiffel Tower icon on the left (other galleries show their painting in a round frame).
#  - Bottom menu: three equal tabs (Vote, Games, Gallery) with big colour icons ⚖️ 🏆 🖼️ and bold navy labels; the
#    open tab sits in a light-blue pill with a blue bar under its label. The round floating Games button is gone.
# Usage: python3 build-skill/vlayout.py in.html out.html   (preview: after galmap.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)

# the gallery strip sits just above the (no longer bumped) menu
R("nav.getBoundingClientRect().top + 20) + 'px';", "nav.getBoundingClientRect().top + 10) + 'px';")
# gallery strip: an icon for the gallery on the left
R("    el.innerHTML = `<div class=\"gm-v1\">", "    el.innerHTML = `<span class=\"gm-mis\">🎯 Your mission · Level ${r.i + 1}</span>${galIcon(r.g)}<div class=\"gm-v1\">")
R("  function card() {", """  const EIFFEL = '<svg viewBox="0 0 48 64" width="40" height="54" aria-hidden="true"><defs><linearGradient id="gmEf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE08A"/><stop offset="1" stop-color="#D99A1E"/></linearGradient></defs><path d="M24 2l2 10h-4zM21 12h6l2 14h-10zM18 26h12l3 10H15zM14 36h20l1 4H13zM15 40h18l6 20h-8c-1-6-4-10-7-10s-6 4-7 10H9z" fill="url(#gmEf)" stroke="#A86A0C" stroke-width="1.4" stroke-linejoin="round"/><circle cx="9" cy="58" r="3.4" fill="#F49AB8"/><circle cx="40" cy="56" r="3.4" fill="#F49AB8"/><circle cx="38" cy="50" r="2.4" fill="#FFC4D6"/></svg>';
  const galIcon = g => g.id === 'paris' ? `<span class="gm-ic">${EIFFEL}</span>` : `<span class="gm-ic ph"><img src="${g.img}" alt=""></span>`;
  function card() {""")

# coins fly to the coin on the balance pill (the old svg icon is hidden)
R("const gi0 = pill.querySelector('svg'), ir = gi0 ? gi0.getBoundingClientRect() : pr;", "const gi0 = pill.querySelector('.vx-coin') || pill.querySelector('svg'), ir0 = gi0 ? gi0.getBoundingClientRect() : null, ir = ir0 && ir0.width ? ir0 : pr;")
JS = r'''
// ---- Vote layout from the user's mock-up (vlayout.py) ----
(() => {
  const IC = { segJudge: '⚖️', segStudio: '🖼️' };
  function dress() { Object.keys(IC).forEach(id => { const b = document.getElementById(id); if (b && !b.querySelector('.vx-ic')) b.insertAdjacentHTML('afterbegin', `<span class="vx-ic" aria-hidden="true">${IC[id]}</span>`); });
    if (S.user && S.vgSeed2 !== 1 && (S.photos || []).some(p => p.s)) { S.vgJar = (S.vgJar || 0) + 2; S.vgSeed2 = 1; save(); }
    const ea = document.getElementById('eaCard'); if (ea) { const g = ea.querySelector('.ea-go'); const z = !!g && /\+0\b/.test(g.textContent); if (ea.classList.contains('ea-zero') !== z) { ea.classList.toggle('ea-zero', z); setTimeout(() => { try { window.dispatchEvent(new Event('resize')); } catch (e) {} }, 30); } }
    const c = document.getElementById('gemPill'); if (c && !c.querySelector('.vx-coin')) c.insertAdjacentHTML('afterbegin', '<i class="vx-coin" aria-hidden="true"></i>'); }
  dress(); setInterval(() => { try { dress(); } catch (e) {} }, 1000);
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]

P = "html body #shell#shell#shell"
CSS = f'''
/* header tray */
{P} > .top{{padding-top:calc(env(safe-area-inset-top,0px) + 10px)!important;padding-bottom:10px!important;align-items:center!important}}
{P} > .wallet{{top:calc(env(safe-area-inset-top,0px) + 6px)!important}}
{P} > .top .wm{{padding-top:0!important;padding-bottom:2px!important}}
{P} > .top{{background:#FBF3E2!important;border-radius:0 0 26px 26px;box-shadow:0 6px 14px -10px rgba(60,40,10,.35)}}
{P} > .top .wm{{font:900 2.05rem/1 Fraunces,serif!important;color:#C8232C!important;-webkit-text-stroke:2.5px #fff;paint-order:stroke fill;text-shadow:0 3px 0 #7E1218,0 4px 6px rgba(0,0,0,.25)!important;letter-spacing:-.02em}}
{P} > .wallet > .wb{{background:#FFF8E8!important;box-shadow:inset 0 0 0 2px #E8CF94,0 3px 0 #E0C58A!important;border-radius:999px!important;color:#1E2F55!important}}
{P} > .wallet > .wb b{{font:900 1.05rem "Nunito Sans",sans-serif!important;color:#1E2F55!important}}
{P} > .wallet > #gemPill > svg{{display:none!important}}
.vx-coin{{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;flex:0 0 auto;background:radial-gradient(circle at 35% 30%,#FFE9A0,#F4BE36 55%,#D08C12);box-shadow:inset 0 0 0 1.5px #E8A825,0 0 0 1px #B8780B;font-style:normal}}
.vx-coin::after{{content:"★";font-size:.7rem;line-height:1;color:#C9780E;font-family:sans-serif}}
{P} > .top #avatar{{background:#1E3A6E!important;color:#fff!important;box-shadow:0 0 0 3px #E9B949,0 3px 6px rgba(0,0,0,.25)!important}}
html body #shell #judge #eaCard{{position:relative}}
html body #shell:has(#judge #eaCard) > .top{{border-radius:0!important;box-shadow:none!important}}
html body #shell #judge #eaCard::before{{content:"";position:absolute;left:-16px;right:-16px;top:-46px;bottom:-12px;z-index:-1;background:#FBF3E2;border-radius:0 0 28px 28px;box-shadow:0 8px 16px -10px rgba(60,40,10,.35);pointer-events:none}}

/* earnings banner, as in the mock-up */
html body #shell #judge #eaCard{{display:flex!important;align-items:center!important;gap:12px!important;min-height:86px!important;padding:10px 10px 10px 12px!important;border:0!important;border-radius:22px!important;background:linear-gradient(#FFF7DE,#FBEBBB)!important;box-shadow:inset 0 0 0 3px #E8BE5C,0 4px 0 #D9A841!important;text-align:left!important}}
html body #shell #judge #eaCard .ea-fan{{flex:0 0 60px!important;width:60px!important;height:60px!important;position:relative!important;display:block!important}}
html body #shell #judge #eaCard .ea-fan > span{{position:absolute!important;inset:0!important;transform:rotate(-7deg)!important;border-radius:12px!important;overflow:hidden!important;box-shadow:0 0 0 4px #fff,0 6px 12px -4px rgba(0,0,0,.35)!important;margin:0!important;width:auto!important;height:auto!important}}
html body #shell #judge #eaCard .ea-fan > span:not(:last-child){{display:none!important}}
html body #shell #judge #eaCard .ea-fan img{{width:100%!important;height:100%!important;object-fit:cover!important}}
html body #shell #judge #eaCard .ea-tx{{flex:1 1 auto!important;min-width:0!important;display:flex!important;flex-direction:column!important;align-items:flex-start!important;text-align:left!important;gap:2px}}
html body #shell #judge #eaCard .ea-tx b{{font:900 1.12rem/1.12 Fraunces,serif!important;color:#1E2F55!important;white-space:normal!important;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;max-width:100%}}
html body #shell #judge #eaCard .ea-tx b *{{font:inherit!important}}
html body #shell #judge #eaCard .ea-fan > span img{{position:absolute!important;inset:0!important}}
html body #shell #judge #eaCard .ea-fan > span > :not(img){{position:absolute!important;left:2px!important;bottom:2px!important;transform:scale(.8);transform-origin:left bottom}}
html body #shell #judge #eaCard .ea-tx small,html body #shell #judge #eaCard .ea-tx small em{{font:900 1rem "Nunito Sans",sans-serif!important;color:#1E2F55!important;font-style:normal!important;display:inline-flex;align-items:center;gap:5px}}
html body #shell #judge #eaCard .ea-coin{{display:inline-block;width:20px;height:20px;border-radius:50%;font-size:0!important;vertical-align:-4px;background:radial-gradient(circle at 35% 30%,#FFE9A0,#F4BE36 55%,#D08C12);box-shadow:inset 0 0 0 1.5px #E8A825,0 0 0 1px #B8780B;position:relative}}
html body #shell #judge #eaCard .ea-coin::after{{content:"★";position:absolute;inset:0;display:grid;place-items:center;font-size:11px;line-height:20px;text-align:center;color:#C9780E}}
html body #shell #judge #eaCard .ea-go{{flex:0 0 100px!important;width:100px!important;min-height:62px!important;display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important;gap:2px;border-radius:18px!important;background:linear-gradient(#FBE28A,#F0BC45)!important;box-shadow:inset 0 0 0 1.5px #D9A02A,0 4px 0 #C0861E!important;color:#1E2F55!important;font:900 1.15rem/1 "Nunito Sans",sans-serif!important;padding:0!important;margin:0!important}}
html body #shell #judge #eaCard .ea-go small{{font:900 1rem/1 "Nunito Sans",sans-serif!important;color:#1E2F55!important;display:inline-flex;align-items:center;gap:4px}}
html body #shell #judge #eaCard .ea-go.navy{{background:#2D4E86!important;box-shadow:inset 0 0 0 1.5px #1E3A6E,0 4px 0 #1E3A6E!important;color:#fff!important}}
html body #shell #judge #eaCard.ea-zero .ea-go{{opacity:.55;filter:saturate(.6);animation:none!important}}
/* cash and coins pills the same width */
{P} > .wallet{{right:54px!important;gap:5px!important}}
{P} > .wallet > #wCash,{P} > .wallet > #gemPill{{position:relative!important;width:118px!important;min-width:118px!important;max-width:118px!important;justify-content:center!important;gap:5px!important;padding:0 8px!important;overflow:visible!important}}
{P} > .wallet > .wb b{{font-size:1rem!important;white-space:nowrap}}
{P} > .wallet > #wCash > svg{{width:22px!important;height:16px!important}}
{P} > .wallet > #wCash .gplus{{width:20px!important;height:20px!important;flex:0 0 20px!important}}
{P} > .top .wm{{font-size:1.8rem!important}}
/* 2× chips sit as a small badge on the coin pill's top-right corner */
{P} > .wallet > #gemPill > #x2pChip,{P} > .wallet > #gemPill > #x2Chip{{position:absolute!important;left:auto!important;right:8px!important;top:-10px!important;transform:none!important;box-shadow:0 0 0 2px #FBF3E2!important;border-radius:99px!important;margin:0!important;padding:1px 7px!important;font-size:.66rem!important;line-height:1.3!important;white-space:nowrap!important;z-index:3;display:inline-flex!important;gap:4px;align-items:center}}
/* bigger photos */
html body #shell #judge #jcard{{padding:0 6px!important;column-gap:16px!important}}
/* gallery strip icon */
html body .gm-ic{{flex:0 0 auto;display:grid;place-items:center;width:44px;height:52px;margin:-6px -2px -6px -4px}}
html body .gm-ic.ph{{width:42px;height:42px;margin:0;border-radius:50%;overflow:hidden;box-shadow:0 0 0 2px #F2C94C}}html body .gm-ic.ph img{{width:100%;height:100%;object-fit:cover}}
/* gallery tab: full-bleed map and banner, cleaner rows (matches the reference) */
html body #studio .gm-road{{margin:0 -28px;border-radius:0;padding:10px 14px 24px}}
html body #studio .gm-d .gm-ban{{margin:-8px -14px 0;border-radius:0;padding:16px 22px 30px}}
html body #studio .gm-d .gm-ban h2{{font-size:2.6rem}}
html body #studio .gm-path{{width:100%;height:150px;margin:-84px 0 -40px;z-index:0}}
html body #studio .gm-c{{z-index:1;width:60%}}html body #studio .gm-c.r{{margin-left:36%}}html body #studio .gm-ci{{height:112px}}
html body #studio .gm-r.gm-emp small{{white-space:normal}}
html body #studio .gm-rows{{margin:-14px -6px 16px;gap:10px}}
html body #studio .gm-r{{padding:12px 10px;gap:12px}}
html body #studio .gm-rm{{gap:5px}}
html body #studio .gm-rn{{font-size:1.2rem;line-height:1.1}}
html body #studio .gm-lv{{font-size:.76rem;padding:2px 9px}}
html body #studio .gm-pv{{font-size:.85rem;display:flex;align-items:center;gap:5px;white-space:nowrap}}
html body #studio .gm-pv .gm-coin{{width:17px!important;height:17px!important;flex:0 0 17px}}
html body #studio .gm-bar{{height:8px}}html body #studio .gm-bar i{{top:-4px;height:16px;width:2px}}
html body #studio .gm-rm small{{font-size:.72rem;white-space:nowrap;overflow:visible}}
html body #studio .gm-imp{{min-height:40px;padding:0 12px!important;font-size:.9rem}}
/* gallery strip 25% bigger */
html body #shell .gm-v{{gap:12px;padding:10px 10px 10px 16px;border-radius:24px}}
html body #shell .gm-v1{{min-width:80px}}html body #shell .gm-v1 b{{font-size:1.42rem}}html body #shell .gm-v1 em{{font-size:.95rem}}
html body #shell .gm-v2{{gap:8px}}html body #shell .gm-th{{height:55px;border-radius:11px}}html body #shell .gm-th img{{border-radius:11px}}
html body #shell .gm-th b{{min-width:28px;height:28px;font-size:.85rem}}html body #shell .gm-th.add{{font-size:1.7rem}}
html body #shell .gm-ic{{width:54px;height:64px;margin:-8px -2px -8px -4px}}html body #shell .gm-ic svg{{width:100%;height:100%}}
html body #shell .gm-ic.ph{{width:52px;height:52px;margin:0}}
html body #shell .gm-go{{transform:scale(1.2)}}
/* bottom menu: three equal tabs with colour icons */
{P} > .seg{{display:grid!important;grid-template-columns:repeat(3,1fr)!important;gap:8px!important;align-items:stretch!important;padding:6px 10px 8px!important;background:#FBF3E2!important;height:auto!important;border-radius:24px 24px 0 0;box-shadow:0 -6px 14px -10px rgba(60,40,10,.3)}}
{P} > .seg > #segJudge{{order:1}}{P} > .seg > #segGallery{{order:2}}{P} > .seg > #segStudio{{order:3}}
{P} > .seg > #segCompete,{P} > .seg > .segpair{{display:none!important}}
{P} > .seg > button,{P} > .seg > #segGallery{{position:relative!important;display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important;gap:2px!important;width:auto!important;height:68px!important;min-height:0!important;margin:0!important;padding:4px 0 8px!important;border:0!important;border-radius:22px!important;background:none!important;box-shadow:none!important;transform:none!important;flex:none!important;color:#1E2F55!important;font:900 1rem "Nunito Sans",sans-serif!important;animation:none!important}}
{P} > .seg > button > svg{{display:none!important}}
{P} > .seg > button .vx-ic,{P} > .seg > #segGallery .gb-ic{{display:block!important;font-size:30px!important;line-height:1!important;filter:drop-shadow(0 2px 2px rgba(0,0,0,.2));transform:none!important;margin:0!important;width:auto!important;height:auto!important;background:none!important}}
{P} > .seg > button span:not(.vx-ic):not(.gb-ic),{P} > .seg > #segGallery .gb-lb{{display:block!important;font:900 1rem/1.1 "Nunito Sans",sans-serif!important;color:#1E2F55!important;position:static!important;transform:none!important}}
{P} > .seg > button[aria-pressed="true"]{{background:#E4EDFB!important;box-shadow:inset 0 0 0 2px #C9D9F2,0 4px 0 #C9D9F2!important}}
{P} > .seg > button[aria-pressed="true"]::after{{content:"";position:absolute;left:22%;right:22%;bottom:5px;height:4px;border-radius:99px;background:#2D6BD0}}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('vlayout ok')
