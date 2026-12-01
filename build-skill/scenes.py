# Skill preview: themed vote scenes, unlocked per collection (user idea and art).
#  - Each category has a painted scene (assets/scene_<key>.jpg, the user's art): Pets = Dog Park, Travel = Riviera
#    Harbour, Nature = Alpine Lake, Family = Sunday Picnic, Garden = Rose Garden, Kitchen = Sunny Kitchen.
#    Home = Reading Corner.
#  - You start with the scene of the category you begin with (your first photo's category; kept once set). Every
#    other scene unlocks when that collection first reaches Gold (all three photos at 70+).
#  - On Vote, the pair you are judging shows in its category's scene if you have unlocked it; otherwise in your
#    starting scene. A soft cream wash at the top keeps the balances and "Which is better?" easy to read. Photos keep
#    their full size.
#  - The "Gold … Collection!" pop shows the new scene: "New vote scene! · Dog Park".
#  - The two vote photos look like prints (from the user's mock-up): a thick warm-white frame, a slight tilt in
#    opposite directions (-2° / +2°) and a soft drop shadow, on every Vote screen. Your pick gets a navy ring
#    outside the frame.
#  - Test hook: window.__scnAll = 1 shows every scene without unlocking.
# Usage: python3 build-skill/scenes.py in.html out.html  (run after jpfirst.py)
import sys, os, base64
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
b64 = lambda f: 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(A, f), 'rb').read()).decode()
KEYS = ['pets', 'travel', 'night', 'selfie', 'fitness', 'food', 'style']
IMGS = ',\n    '.join(f"{k}: '{b64('scene_' + k + '.jpg')}'" for k in KEYS)
JS = r'''
// ---- themed vote scenes, unlocked per collection ----
(() => {
  const SCN = {
    ''' + IMGS + r'''
  };
  const NM = { pets: 'Dog Park', travel: 'Riviera Harbour', night: 'Alpine Lake', selfie: 'Sunday Picnic', fitness: 'Rose Garden', food: 'Sunny Kitchen', style: 'Reading Corner' };
  const keyOf = cat => Object.keys(BATTLE_POOL).find(k => BATTLE_POOL[k] === cat && GAL.PATH.includes(k));
  // your starting scene: the category of your first photo (kept once set); before any photo, the first collection
  const home = () => { if (S.scnHome && SCN[S.scnHome]) return S.scnHome; const f = (S.photos || []).find(p => p.cat && SCN[p.cat]);
    if (f) { S.scnHome = f.cat; save(); return f.cat; } return GAL.PATH.find(k => SCN[k]); };
  const open = k => !!SCN[k] && (window.__scnAll || k === home() || galRank((S.galBest || {})[k]) >= 1);
  let cur = null;
  function paint() { const sh = $('#shell'); if (!sh) return; let k = null;
    if ($('#panes') && $('#panes').dataset.at === 'judge') { const im = document.querySelector('#judge .tot-c img'); const x = im && SEED.find(z => z.src === im.src);
      const own = im && S.photos.find(q => q.src === im.src); const cat = x ? x.cat : own ? BATTLE_POOL[own.cat] : null; const kk = cat && keyOf(cat); k = kk && open(kk) ? kk : home(); }
    if (k === cur) return; cur = k;
    if (k) { sh.style.setProperty('--scn', `url("${SCN[k]}")`); sh.classList.add('scn-on'); sh.dataset.scn = k; }
    else { sh.classList.toggle('scn-on', false); delete sh.dataset.scn; } }
  setInterval(() => { try { paint(); } catch (e) {} }, 400);
  // the vote photos always end above the bottom menu: shrink their height to the room left on small phones
  function fit() { const jc = document.getElementById('jcard'), nav = document.querySelector('#shell > nav.seg, #shell > .seg'); if (!jc || !nav || !jc.getClientRects().length) return;
    const c = jc.querySelector('.tot-c'); if (!c) return; jc.style.removeProperty('--tch');
    const natural = c.getBoundingClientRect().height, room = nav.getBoundingClientRect().top - jc.getBoundingClientRect().top - 22;
    if (room > 90 && natural > room) jc.style.setProperty('--tch', Math.floor(room) + 'px'); }
  setInterval(() => { try { fit(); } catch (e) {} }, 500);
  setInterval(() => { try { const g = document.querySelector('#eaCard .ea-go'); if (g) g.classList.toggle('go-on', /^Collect/.test(g.textContent.trim())); } catch (e) {} }, 300); addEventListener('resize', () => { try { fit(); } catch (e) {} });
  // the Gold collection pop shows the new scene
  const _gc = galCele;
  galCele = function (ev) { const r = _gc.apply(this, arguments);
    try { if (ev && ev.tier === 'Gold' && SCN[ev.c]) { const pp = document.querySelector('#coach .gl-pop p'); if (pp && !document.querySelector('#coach .scn-new'))
      pp.insertAdjacentHTML('afterend', `<div class="scn-new"><img src="${SCN[ev.c]}" alt=""><span><b>New vote scene!</b><small>${NM[ev.c]} · shows when you vote on ${esc(galNm(ev.c))}</small></span></div>`); } } catch (e) {}
    return r; };
  window.__scn = { SCN, NM, paint };
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
html body #shell.scn-on #judge .tot-h,html body #shell.scn-on #judge .tot-h *{text-shadow:0 0 10px rgba(255,250,240,.95),0 0 3px rgba(255,250,240,.9)}
html body #shell.scn-on #wCash,html body #shell.scn-on #gemPill{background:rgba(255,252,244,.8)!important;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);box-shadow:0 4px 14px -6px rgba(60,40,10,.35)}
html body #shell.scn-on #jcard{padding:0 24px;gap:18px!important}
html body #shell.scn-on #judge .tot-h{background:rgba(255,252,244,.86);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-radius:18px;box-shadow:0 6px 18px -8px rgba(60,40,10,.4);padding:4px 10px 7px;margin-left:4px;margin-right:4px}
html body #shell.scn-on #judge .tot-h,html body #shell.scn-on #judge .tot-h *{text-shadow:none!important}
html body #shell.scn-on #judge .tot-h h2{color:#1F2A44;white-space:nowrap;font-size:clamp(1.5rem,7.4vw,2rem)!important}
html body #shell.scn-on #judge .tot-h .vch{gap:6px;flex-wrap:nowrap}
html body #shell.scn-on #judge .tot-h .vcs{flex:none;transform:scale(.85);transform-origin:right center;margin-right:10px}
html body #shell.scn-on #judge .tot-h p{color:#3B3128}
html body #shell.scn-on #jcard .jrep{transform:scale(.8);opacity:.7}
html body #shell.scn-on #seg{background:rgba(250,246,238,.9)!important;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}
html body #shell.scn-on{background:linear-gradient(0deg,rgba(250,246,238,.97) calc(env(safe-area-inset-bottom,0px) + 1px),rgba(250,246,238,0) calc(env(safe-area-inset-bottom,0px) + 1px)),linear-gradient(180deg,rgba(255,252,244,.55) 0,rgba(255,252,244,.25) 14%,rgba(255,252,244,0) 24%),var(--scn) center bottom/cover no-repeat,#F8F3EB!important;transition:background .4s}
html body #shell.scn-on #panes,html body #shell.scn-on #judge{background:transparent!important}
html body #shell.scn-on::before{background:transparent!important;background-image:none!important}
html body #jcard .tot-vs{box-shadow:0 0 0 4px #FFFCF4,0 6px 14px -4px rgba(0,0,0,.45)!important}
html body #jcard .tot-c{border-radius:14px;box-shadow:0 0 0 9px #FFFDF7,0 0 0 10px rgba(150,120,70,.22),0 20px 28px -12px rgba(40,25,10,.55),0 6px 10px -4px rgba(40,25,10,.25)}
html body #jcard .tot-c[data-i="0"]{rotate:-2deg}html body #jcard .tot-c[data-i="1"]{rotate:2deg}
html body #jcard .tot-c img{filter:saturate(1.06) contrast(1.03)}
html body #jcard .tot-c::after{content:"";position:absolute;inset:0;pointer-events:none;border-radius:inherit;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08),inset 0 -40px 40px -30px rgba(0,0,0,.25)}
html body #jcard .tot-c.mine{box-shadow:0 0 0 9px #FFFDF7,0 0 0 13px #2E508A,0 20px 28px -12px rgba(40,25,10,.55),0 0 26px rgba(46,80,138,.45)}
html body #jcard{gap:16px}
html body #shell.scn-on header.top .a18-pill,html body #shell.scn-on #sFlame,html body #shell.scn-on #vfSh{background:#FFFCF4!important;opacity:1!important;box-shadow:inset 0 0 0 1.5px #E2C27A,0 3px 10px -3px rgba(40,25,10,.45)!important}
html body #shell.scn-on #jsStar{background:linear-gradient(180deg,#FFF6D6,#F3D27A)!important;opacity:1!important;box-shadow:inset 0 0 0 1.5px #D9A21E,0 3px 10px -3px rgba(40,25,10,.45)!important}
html body #eaCard .ea-go.go-on{position:relative;overflow:hidden;animation:eaPulse 1.6s ease-in-out infinite;box-shadow:0 0 0 0 rgba(242,190,60,.7),0 6px 14px -8px rgba(0,0,0,.5)}
html body #eaCard .ea-go.go-on::after{content:"";position:absolute;top:-20%;bottom:-20%;width:38%;left:-60%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.85),transparent);transform:skewX(-18deg);animation:eaShine 2.4s ease-in-out infinite}
@keyframes eaPulse{0%,100%{transform:scale(1);box-shadow:0 0 0 0 rgba(242,190,60,.75),0 6px 14px -8px rgba(0,0,0,.5)}50%{transform:scale(1.09);box-shadow:0 0 0 9px rgba(242,190,60,0),0 10px 18px -8px rgba(0,0,0,.55)}}
@keyframes eaShine{0%,55%{left:-60%}85%,100%{left:130%}}
@media (max-width:360px){html body #eaCard .ea-fan{transform:scale(.72);transform-origin:left center;margin-right:-29px}html body #judge .tot-h p{font-size:.88rem!important;white-space:nowrap}html body #eaCard .ea-tx b{font-size:1rem!important;line-height:1.1}html body #eaCard .ea-tx small{font-size:.75rem!important}html body #eaCard .ea-go{padding:8px 10px}
html body #judge .tot-h .vcs-sep{display:none}html body #judge .tot-h .vcs{transform:scale(.78)!important;margin-right:2px!important}html body #shell.scn-on #judge .tot-h h2{font-size:1.4rem!important}}
html body #jcard[style*="--tch"] .tot-c{aspect-ratio:auto!important;height:var(--tch)}
html body #shell.scn-on #judge .tot-h{padding:3px 10px 5px!important}
html body #shell.scn-on #judge .tot-h p{margin-top:0}
.scn-new{display:flex;align-items:center;gap:12px;margin:10px auto 4px;max-width:320px;padding:8px 12px 8px 8px;border-radius:16px;background:#FFFDF6;box-shadow:0 0 0 2px #E2B33C;text-align:left}
.scn-new img{width:46px;height:78px;object-fit:cover;border-radius:10px;flex:none}
.scn-new b{display:block;font:900 17px Fraunces,serif;color:#1F2A44}.scn-new small{display:block;font-weight:800;font-size:13px;color:#5A4B3D}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('scenes ok')
