# Skill preview: an animated "How Yofi works" tutorial for new players (user request).
#  6 full-screen cards, each with a short looping animation, Next / Skip, dots, swipe:
#   1 Fill a collection: 3 photos drop into a 3-slot shelf, "3/3 ✓"
#   2 Votes earn you coins: voters pick your photo, coins fly up "+4"
#   3 Judging earns coins too: a tap on the crowd's pick, "Right pick! +5"
#   4 Coins make your photo better: score counts 64 → 71 🥇 → 82 💎 → 91 🏆
#   5 Capture other players' photos: your 82 beats their 75, their photo slides into your gallery and pops "+4 coins"
#   6 Play for real money: a Photo Duel, real people's votes fill the bars, "$1 → $1.70"
#  Look (user feedback): a warm gold panel with slowly turning rays, a glow and falling confetti, sitting between the
#  balances and the bottom menu so both stay in view; each card lights up what it talks about (Gallery tab, coin
#  balance, cash balance and Compete). Scenes scale to the space on smaller phones.
#  Opens once, the first time a signed-in player reaches Vote (after their first photo), and from a
#  "How it works" link on the landing screen. Uses the player's own photo where there is one; every photo appears once
#  (your category for the shelf, vote, capture and duel; another category's pair for the judging card).
# Usage: python3 build-skill/tutorial.py in.html out.html  (run after newbjd.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)

JS = r'''
// ---- animated "How Yofi works" tutorial ----
function tutOpen(onDone) {
  if (document.getElementById('tut')) return;
  const mine = (S && S.photos && S.photos.find(p => p.s && !p.card)) || null, own = new Set(S && S.photos ? S.photos.flatMap(p => [p.src, p.orig]) : []);
  const all = (typeof SEED !== 'undefined' ? SEED : []), want = (typeof BATTLE_POOL !== 'undefined' && BATTLE_POOL[(mine && mine.cat) || 'pets']) || 'Pets';
  // every photo appears once: your category for the shelf, the vote, the capture and the duel; another category's pair for judging
  const free = all.filter(x => x.src && !own.has(x.src)), used = new Set(), take = list => { const x = list.find(z => !used.has(z.src)); if (x) used.add(x.src); return x ? x.src : ''; };
  const same = free.filter(x => x.cat === want), other = free.filter(x => x.cat !== want);
  const me = mine ? mine.src : take(same.length ? same : free), nm = mine ? esc(alName(mine)) : 'Your photo';
  const fromSame = () => take(same) || take(other), byCat = {}; other.forEach(x => { (byCat[x.cat] = byCat[x.cat] || []).push(x); });
  const jc = Object.values(byCat).sort((p, q) => q.length - p.length)[0] || other;
  const P = { 1: fromSame(), 2: fromSame(), 3: fromSame(), 6: fromSame(), 7: fromSame() }; P[4] = take(jc) || take(free); P[5] = take(jc) || take(free);
  const pick = i => P[i] || '';
  const C = typeof gemIcon === 'function' ? gemIcon('tu-ci') : '🪙';
  const slides = [
    { t: 'Fill a collection', s: 'Add 3 photos in a category to finish its collection', sc: `<div class="tu1"><div class="tu1-sh"><span class="tu1-lb">🐾 Pets</span><i class="tu1-sl"><img src="${me}" alt=""></i><i class="tu1-sl"><img src="${pick(1)}" alt=""></i><i class="tu1-sl"><img src="${pick(2)}" alt=""></i></div><b class="tu1-ok">3 / 3 ✓</b></div>` },
    { t: 'Votes earn you coins', s: `Every time voters pick ${nm}, it earns coins for you`, sc: `<div class="tu2"><span class="tu-ph tu2-a"><img src="${me}" alt=""><i class="tu2-tk">✓</i></span><span class="tu-vs">VS</span><span class="tu-ph tu2-b"><img src="${pick(3)}" alt=""></span><b class="tu2-c">+4 ${C}</b><i class="tu2-f f1">${C}</i><i class="tu2-f f2">${C}</i><i class="tu2-f f3">${C}</i></div>` },
    { t: 'Judging earns coins too', s: 'Pick the photo most people pick', sc: `<div class="tu3"><span class="tu-ph tu3-a"><img src="${pick(4)}" alt=""><i class="tu3-pc">72% picked this</i></span><span class="tu-vs">VS</span><span class="tu-ph tu3-b"><img src="${pick(5)}" alt=""></span><i class="tu3-h">👆</i><b class="tu3-ok">Right pick! +5 ${C}</b></div>` },
    { t: 'Coins make your photo better', s: 'Touch ups lift its score to Gold, Diamond and Platinum: higher levels earn more', sc: `<div class="tu4"><span class="tu-ph tu4-p"><img src="${me}" alt=""><i class="tu4-m"><em class="m1">🥇</em><em class="m2">💎</em><em class="m3">🏆</em></i></span><div class="tu4-r"><b class="tu4-n"><em class="n0">64</em><em class="n1">71</em><em class="n2">82</em><em class="n3">91</em></b><span class="tu4-l"><em class="l1">Gold</em><em class="l2">Diamond</em><em class="l3">Platinum</em></span><i class="tu4-bar"><i></i></i></div></div>` },
    { t: 'Capture other players’ photos', s: 'Beat their score and the photo earns coins for you', sc: `<div class="tu5"><span class="tu-ph tu5-a"><img src="${me}" alt=""><i class="tu5-s">82</i></span><span class="tu-vs">VS</span><span class="tu-ph tu5-b"><img src="${pick(6)}" alt=""><i class="tu5-s">75</i></span><div class="tu5-g"><span>Your gallery</span><i><img src="${me}" alt=""></i><i class="tu5-new"><img src="${pick(6)}" alt=""><b class="tu5-c">+4 ${C}</b></i></div></div>` },
    { t: 'Play for real money', s: 'Challenge other photos for cash · real people vote', sc: `<div class="tu6"><span class="tu-ph tu6-a"><img src="${me}" alt=""></span><span class="tu-vs">VS</span><span class="tu-ph tu6-b"><img src="${pick(7)}" alt=""></span><div class="tu6-bars"><i class="b1"><i></i></i><i class="b2"><i></i></i></div><p class="tu6-v">👥 Votes from real people</p><b class="tu6-w">$1 → $1.70</b></div>` }
  ];
  const el = document.createElement('div'); el.id = 'tut'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-modal', 'true'); el.setAttribute('aria-label', 'How Yofi works');
  const HL = [['#segStudio'], ['#gemPill'], ['#gemPill'], ['#segStudio'], ['#segStudio', '#gemPill'], ['#wCash', '#segGallery']];
  const conf = [...Array(16)].map((_, k) => `<i class="tu-cf" style="left:${(k * 37 + 11) % 100}%;background:${['#F3C94B', '#E86A8E', '#5B8DEF', '#3CB57A', '#F59E0B'][k % 5]};animation-delay:${(k * .55).toFixed(2)}s;animation-duration:${(6 + k % 5).toFixed(1)}s"></i>`).join('');
  el.innerHTML = `<div class="tu-in"><i class="tu-rays" aria-hidden="true"></i><i class="tu-glow" aria-hidden="true"></i><div class="tu-conf" aria-hidden="true">${conf}</div><div class="tu-top"><span class="tu-k">How Yofi works</span><button class="tu-skip" id="tuSkip">Skip</button></div>
    <div class="tu-stage">${slides.map((x, i) => `<section class="tu-sl" data-i="${i}"><div class="tu-sc">${x.sc}</div><h2>${x.t}</h2><p>${x.s}</p></section>`).join('')}</div>
    <div class="tu-dots">${slides.map((_, i) => `<i data-d="${i}"></i>`).join('')}</div>
    <button class="btn block tu-go" id="tuGo">Next</button></div>`;
  document.body.appendChild(el);
  // sit between the balances and the menu (they stay in view); scale the scene to the room left
  const fit = () => { const g = document.querySelector('#gemPill'), nav = document.querySelector('#segJudge') && document.querySelector('#segJudge').closest('nav');
    const on = g && g.getClientRects().length && nav && nav.getClientRects().length && S && S.user;
    const top = on ? Math.round(g.getBoundingClientRect().bottom + 8) : 0, bot = on ? Math.round(innerHeight - nav.getBoundingClientRect().top + 6) : 0;
    el.classList.toggle('tu-framed', !!on); el.style.setProperty('--tt', top + 'px'); el.style.setProperty('--tb', bot + 'px');
    el.style.setProperty('--tus', '1');
    // the scene gets whatever height the stage has left after the longest title and line
    requestAnimationFrame(() => { const st = el.querySelector('.tu-stage'); if (!st) return; let txt = 0;
      el.querySelectorAll('.tu-sl').forEach(x => { const h = x.querySelector('h2'), p = x.querySelector('p'); txt = Math.max(txt, (h ? h.offsetHeight : 0) + (p ? p.offsetHeight : 0)); });
      const k = Math.max(.45, Math.min(1, (st.clientHeight - txt - 28) / 245)); el.style.setProperty('--tus', k.toFixed(3)); }); };
  fit(); addEventListener('resize', fit);
  const hl = k => { document.querySelectorAll('.tu-hl').forEach(x => x.classList.remove('tu-hl')); (HL[k] || []).forEach(q => { const t = document.querySelector(q); if (t) t.classList.add('tu-hl'); }); };
  let i = 0;
  const show = k => { i = Math.max(0, Math.min(slides.length - 1, k));
    el.querySelectorAll('.tu-sl').forEach((x, j) => { x.classList.toggle('on', j === i); x.classList.toggle('past', j < i); if (j === i) { x.classList.remove('play'); void x.offsetWidth; x.classList.add('play'); } });
    el.querySelectorAll('[data-d]').forEach((d, j) => d.classList.toggle('on', j === i)); hl(i);
    $('#tuGo').textContent = i === slides.length - 1 ? (S && S.user ? 'Start voting' : 'Choose your photo') : 'Next'; };
  const close = () => { hl(-1); removeEventListener('resize', fit); el.classList.add('out'); try { if (S) { S.tutDone = 1; save(); } } catch (e) {} setTimeout(() => { el.remove(); if (onDone) onDone(); }, 280); };
  $('#tuGo').onclick = () => { if (i < slides.length - 1) show(i + 1); else close(); };
  $('#tuSkip').onclick = close;
  el.querySelectorAll('[data-d]').forEach(d => d.onclick = () => show(+d.dataset.d));
  el.querySelectorAll('.tu-sc').forEach(x => x.onclick = () => show(i));
  let x0 = null; el.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
  el.addEventListener('touchend', e => { if (x0 == null) return; const dx = e.changedTouches[0].clientX - x0; x0 = null; if (Math.abs(dx) > 50) show(i + (dx < 0 ? 1 : -1)); });
  requestAnimationFrame(() => { el.classList.add('in'); show(0); });
}
window.__tut = tutOpen;
// opens once, the first time a signed-in player reaches Vote with nothing else open
setInterval(() => { try { if (!S || !S.user || S.tutDone || document.getElementById('tut')) return;
  if (!$('#panes') || $('#panes').dataset.at !== 'judge') return;
  if (document.querySelector('#coach.on, #sheet.on, #flow.on, #raid, #vfTile')) return;
  if (!(S.votes >= 0)) return; tutOpen(); } catch (e) {} }, 1200);
// "How it works" link on the landing screen
setInterval(() => { try { const l = document.getElementById('landing'); if (!l || l.hidden || l.querySelector('#tutL')) return;
  const b = [...l.querySelectorAll('button')].find(x => /Choose your photo/.test(x.innerText)); if (!b) return;
  b.insertAdjacentHTML('afterend', '<button class="link tu-land" id="tutL">▶ How it works · 20 sec</button>');
  l.querySelector('#tutL').onclick = e => { e.preventDefault(); e.stopPropagation(); tutOpen(); }; } catch (e) {} }, 800);
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)

CSS = r'''
#tut{position:fixed;inset:0;z-index:99999;display:flex;justify-content:center;background:transparent;opacity:0;transition:opacity .28s}
#tut:not(.tu-framed){background:#F6EFE3}
#tut.in{opacity:1}#tut.out{opacity:0}
#tut .tu-in{position:absolute;left:50%;transform:translateX(-50%);top:var(--tt,0);bottom:var(--tb,0);display:flex;flex-direction:column;width:calc(100% - 16px);max-width:470px;padding:12px 18px 16px;box-sizing:border-box;overflow:hidden;border-radius:26px;
  background:radial-gradient(120% 70% at 50% 34%,#FFF8E6 0%,#FBE9C4 55%,#F4D9A6 100%);box-shadow:0 0 0 2px #E7C77F,0 18px 40px -16px rgba(60,40,10,.55)}
#tut:not(.tu-framed) .tu-in{width:100%;border-radius:0;box-shadow:none;padding-top:max(14px,env(safe-area-inset-top))}
#tut .tu-rays{position:absolute;left:50%;top:34%;width:900px;height:900px;margin:-450px 0 0 -450px;border-radius:50%;pointer-events:none;opacity:.55;
  background:repeating-conic-gradient(from 0deg,rgba(255,255,255,.75) 0deg 9deg,rgba(255,255,255,0) 9deg 22.5deg);animation:tuSpin 40s linear infinite}
#tut .tu-glow{position:absolute;left:50%;top:34%;width:340px;height:340px;margin:-170px 0 0 -170px;border-radius:50%;pointer-events:none;background:radial-gradient(circle,rgba(255,224,122,.75),rgba(255,224,122,0) 70%)}
#tut .tu-conf{position:absolute;inset:0;pointer-events:none;overflow:hidden}
#tut .tu-cf{position:absolute;top:-12px;width:8px;height:12px;border-radius:2px;opacity:.75;animation:tuFall linear infinite}
@keyframes tuSpin{to{transform:rotate(360deg)}}
@keyframes tuFall{0%{transform:translateY(-20px) rotate(0)}100%{transform:translateY(900px) rotate(540deg)}}
#tut .tu-top,#tut .tu-stage,#tut .tu-dots,#tut .tu-go{position:relative;z-index:1}
#tut .tu-sc{height:calc(245px * var(--tus,1))!important}
#tut .tu-sc>div{transform:scale(var(--tus,1));transform-origin:50% 50%}
#tut.tu-framed .tu-sl h2{font-size:1.6rem!important;margin-top:8px!important}
#tut.tu-framed .tu-top{margin-bottom:0}
#tut.tu-framed .tu-dots{margin:8px 0 10px}
#tut.tu-framed .tu-sl p{font-size:.95rem!important}
html body .tu-hl{outline:3px solid #E9B52E!important;outline-offset:3px!important;border-radius:14px;animation:tuHl 1.1s ease-in-out infinite!important}
@keyframes tuHl{0%,100%{outline-offset:2px;outline-color:#E9B52E}50%{outline-offset:6px;outline-color:rgba(233,181,46,.55)}}
#tut .tu-top{display:flex;align-items:center;justify-content:space-between;margin-bottom:6px}
#tut .tu-k{font:800 .76rem 'Nunito Sans',sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#8A6410}
#tut .tu-skip{border:0;background:none;font:800 .95rem 'Nunito Sans',sans-serif;color:#2D4E86;padding:8px 4px;cursor:pointer}
#tut .tu-stage{position:relative;flex:1;min-height:0}
#tut .tu-sl{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;opacity:0;transform:translateX(40px);transition:opacity .35s,transform .35s;pointer-events:none}
#tut .tu-sl.past{transform:translateX(-40px)}
#tut .tu-sl.on{opacity:1;transform:none;pointer-events:auto}
#tut .tu-sl h2{margin:22px 0 8px;font:800 1.9rem/1.1 Fraunces,serif;color:#1F2A44}
#tut .tu-sl p{margin:0;max-width:320px;font:700 1.02rem/1.4 'Nunito Sans',sans-serif;color:#5A4B3D}
#tut .tu-sc{position:relative;width:100%;max-width:340px;height:300px;display:flex;align-items:center;justify-content:center;cursor:pointer}
#tut .tu-dots{display:flex;justify-content:center;gap:8px;margin:14px 0}
#tut .tu-dots i{width:8px;height:8px;border-radius:99px;background:#D9CBB2;transition:width .25s,background .25s;cursor:pointer}
#tut .tu-dots i.on{width:22px;background:#2D4E86}
#tut .tu-go{background:#2D4E86!important;color:#fff!important;font-family:'Nunito Sans',sans-serif!important}
#tut .tu-ph{position:relative;display:block;width:118px;height:150px;border-radius:16px;overflow:hidden;background:#E9DFCC;box-shadow:0 0 0 3px #FFFDF9,0 10px 22px -10px rgba(40,30,20,.55)}
#tut .tu-ph img{width:100%;height:100%;object-fit:cover;display:block}
#tut .tu-vs{position:relative;z-index:2;margin:0 -10px;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:#2D4E86;color:#fff;font:900 .9rem Fraunces,serif;box-shadow:0 0 0 3px #FFFDF9}
#tut .tu-ci{width:1.1em;height:1.1em;vertical-align:-.18em}
.tu-land{display:block;margin:10px auto 0;font:800 .95rem 'Nunito Sans',sans-serif!important;color:#2D4E86!important}
/* 1 collection */
#tut .tu1{display:flex;flex-direction:column;align-items:center;gap:14px}
#tut .tu1-sh{position:relative;display:flex;gap:8px;padding:30px 12px 12px;border-radius:18px;background:#FFFDF9;box-shadow:inset 0 0 0 2px #E2D5BE}
#tut .tu1-lb{position:absolute;left:12px;top:8px;font:800 .8rem 'Nunito Sans',sans-serif;color:#8A6410}
#tut .tu1-sl{display:block;width:88px;height:112px;border-radius:12px;background:#EFE6D6;box-shadow:inset 0 0 0 2px #D9CBB2;overflow:hidden}
#tut .tu1-sl img{width:100%;height:100%;object-fit:cover;opacity:0}
#tut .play .tu1-sl:nth-child(2) img{animation:tuDrop .6s .3s cubic-bezier(.3,1.5,.5,1) both}
#tut .play .tu1-sl:nth-child(3) img{animation:tuDrop .6s .9s cubic-bezier(.3,1.5,.5,1) both}
#tut .play .tu1-sl:nth-child(4) img{animation:tuDrop .6s 1.5s cubic-bezier(.3,1.5,.5,1) both}
#tut .tu1-ok{font:900 1.2rem 'Nunito Sans',sans-serif;color:#2E6B42;opacity:0}
#tut .play .tu1-ok{animation:tuPop .5s 2.2s cubic-bezier(.3,1.8,.5,1) both}
@keyframes tuDrop{0%{opacity:0;transform:translateY(-80px) rotate(-8deg)}100%{opacity:1;transform:none}}
@keyframes tuPop{0%{opacity:0;transform:scale(.3)}100%{opacity:1;transform:none}}
/* 2 votes earn */
#tut .tu2,#tut .tu3,#tut .tu5,#tut .tu6{position:relative;display:flex;align-items:center;justify-content:center}
#tut .tu2-tk{position:absolute;inset:0;display:grid;place-items:center;font-style:normal;font:900 3rem 'Nunito Sans',sans-serif;color:#fff;background:rgba(46,107,66,.55);opacity:0}
#tut .play .tu2-a{animation:tuWin .5s .7s ease-out both}
#tut .play .tu2-tk{animation:tuFade .4s .7s both}
#tut .tu2-c{position:absolute;left:50%;top:-34px;transform:translateX(-50%);font:900 1.5rem Fraunces,serif;color:#8A6410;opacity:0}
#tut .play .tu2-c{animation:tuPop .5s 1.5s cubic-bezier(.3,1.8,.5,1) both}
#tut .tu2-f{position:absolute;left:58px;top:70px;width:24px;height:24px;font-style:normal;opacity:0}
#tut .tu2-f svg{width:24px;height:24px}
#tut .play .tu2-f.f1{animation:tuFly 1s 1.1s ease-out both}#tut .play .tu2-f.f2{animation:tuFly 1s 1.25s ease-out both}#tut .play .tu2-f.f3{animation:tuFly 1s 1.4s ease-out both}
@keyframes tuWin{50%{transform:scale(1.08)}100%{transform:scale(1.04);box-shadow:0 0 0 4px #2E6B42,0 10px 22px -10px rgba(40,30,20,.55)}}
@keyframes tuFade{to{opacity:1}}
@keyframes tuFly{0%{opacity:1;transform:none}100%{opacity:0;transform:translate(60px,-120px) scale(.6)}}
/* 3 judging */
#tut .tu3-pc{position:absolute;left:6px;right:6px;bottom:6px;padding:3px 0;border-radius:99px;font:800 .7rem 'Nunito Sans',sans-serif;font-style:normal;color:#fff;background:rgba(31,42,68,.85);opacity:0}
#tut .tu3-h{position:absolute;left:52px;top:96px;z-index:3;font-size:2.4rem;font-style:normal;opacity:0}
#tut .play .tu3-h{animation:tuTap 1.1s .3s ease-in-out both}
#tut .play .tu3-a{animation:tuWin .5s 1.2s ease-out both}
#tut .play .tu3-pc{animation:tuFade .4s 1.4s both}
#tut .tu3-ok{position:absolute;left:50%;top:-38px;transform:translateX(-50%);white-space:nowrap;font:900 1.2rem 'Nunito Sans',sans-serif;color:#2E6B42;opacity:0}
#tut .play .tu3-ok{animation:tuPop .5s 1.8s cubic-bezier(.3,1.8,.5,1) both}
@keyframes tuTap{0%{opacity:0;transform:translate(60px,40px)}40%{opacity:1;transform:none}60%{transform:scale(.85)}80%,100%{opacity:1;transform:none}}
/* 4 levels */
#tut .tu4{display:flex;align-items:center;gap:18px}
#tut .tu4-m{position:absolute;right:6px;top:6px;width:40px;height:40px;font-style:normal}
#tut .tu4-m em{position:absolute;inset:0;display:grid;place-items:center;font-size:2rem;font-style:normal;opacity:0}
#tut .tu4-r{display:flex;flex-direction:column;align-items:flex-start;gap:6px;width:130px}
#tut .tu4-n,#tut .tu4-l{position:relative;display:block;height:3.2rem;width:100%}
#tut .tu4-l{height:1.4rem}
#tut .tu4-n em{position:absolute;left:0;top:0;font:900 3rem/1 Fraunces,serif;font-style:normal;color:#2E6B42;opacity:0}
#tut .tu4-l em{position:absolute;left:0;top:0;font:900 1.05rem 'Nunito Sans',sans-serif;font-style:normal;color:#8A6410;opacity:0}
#tut .tu4-bar{display:block;width:100%;height:10px;border-radius:99px;background:#E9DFCC;overflow:hidden}
#tut .tu4-bar i{display:block;height:100%;width:64%;border-radius:99px;background:linear-gradient(90deg,#E0A82E,#2E6B42)}
#tut .play .tu4-bar i{animation:tuBar 3.2s .2s ease-in-out both}
#tut .play .n0{animation:tuStep 3.6s 0s both}#tut .play .n1,#tut .play .l1,#tut .play .m1{animation:tuStep 3.6s .9s both}
#tut .play .n2,#tut .play .l2,#tut .play .m2{animation:tuStep 3.6s 1.8s both}#tut .play .n3,#tut .play .l3,#tut .play .m3{animation:tuLast .6s 2.7s cubic-bezier(.3,1.8,.5,1) both}
@keyframes tuStep{0%{opacity:0;transform:translateY(10px)}5%,22%{opacity:1;transform:none}27%,100%{opacity:0;transform:translateY(-10px)}}
@keyframes tuLast{0%{opacity:0;transform:scale(.4)}100%{opacity:1;transform:none}}
@keyframes tuBar{0%{width:64%}25%{width:71%}50%{width:82%}75%,100%{width:91%}}
/* 5 higher score wins */
#tut .tu5{flex-wrap:wrap;align-content:center;row-gap:16px}
#tut .tu5-s{position:absolute;right:6px;top:6px;padding:3px 9px;border-radius:99px;font:900 1rem Fraunces,serif;font-style:normal;background:#FFFDF9;color:#2D2521;box-shadow:0 2px 6px rgba(0,0,0,.3)}
#tut .play .tu5-a{animation:tuWin .5s .6s ease-out both}
#tut .play .tu5-b{animation:tuLose .7s 1.1s ease-in both}
#tut .tu5-g{display:flex;align-items:center;gap:8px;width:100%;justify-content:center;padding:10px;border-radius:16px;background:#FFFDF9;box-shadow:inset 0 0 0 2px #E2D5BE}
#tut .tu5-g span{font:800 .8rem 'Nunito Sans',sans-serif;color:#8A6410;margin-right:4px}
#tut .tu5-g i{display:block;width:46px;height:58px;border-radius:9px;overflow:hidden}
#tut .tu5-g img{width:100%;height:100%;object-fit:cover;border-radius:9px}
#tut .tu5-new{opacity:0;position:relative;overflow:visible!important}
#tut .tu5-c{position:absolute;left:50%;top:-6px;transform:translate(-50%,0);white-space:nowrap;font:900 1.35rem Fraunces,serif;color:#8A6410;text-shadow:0 1px 0 #FFF6DE,0 0 6px #FFF6DE;opacity:0}
#tut .tu5-c svg{width:18px;height:18px;vertical-align:-3px}
#tut .play .tu5-c{animation:tuCoin 1.1s 2.4s ease-out both}
@keyframes tuCoin{0%{opacity:0;transform:translate(-50%,6px) scale(.5)}35%{opacity:1;transform:translate(-50%,-22px) scale(1.15)}100%{opacity:1;transform:translate(-50%,-26px) scale(1)}}
#tut .play .tu5-new{animation:tuIn .6s 1.7s cubic-bezier(.3,1.6,.5,1) both}
@keyframes tuLose{0%{opacity:1}100%{opacity:.35;transform:scale(.9) rotate(4deg);filter:grayscale(1)}}
@keyframes tuIn{0%{opacity:0;transform:translateY(-90px) scale(1.6)}100%{opacity:1;transform:none;box-shadow:0 0 0 3px #E0A82E}}
/* 6 real money */
#tut .tu6{flex-wrap:wrap;align-content:center;row-gap:12px}
#tut .tu6-bars{display:flex;gap:44px;width:100%;justify-content:center}
#tut .tu6-bars>i{display:block;width:118px;height:10px;border-radius:99px;background:#E9DFCC;overflow:hidden}
#tut .tu6-bars>i>i{display:block;height:100%;width:0;border-radius:99px}
#tut .tu6-bars .b1>i{background:#2E6B42}#tut .tu6-bars .b2>i{background:#B9A98E}
#tut .play .tu6-bars .b1>i{animation:tuB1 2s .4s ease-out both}#tut .play .tu6-bars .b2>i{animation:tuB2 2s .4s ease-out both}
@keyframes tuB1{to{width:64%}}@keyframes tuB2{to{width:36%}}
#tut .tu6-v{width:100%;margin:0;font:800 .86rem 'Nunito Sans',sans-serif!important;color:#5A4B3D!important}
#tut .tu6-w{padding:8px 18px;border-radius:12px;background:#2E6B42;color:#EBF9F3;font:900 1.15rem 'Nunito Sans',sans-serif;opacity:0}
#tut .play .tu6-w{animation:tuPop .5s 2.4s cubic-bezier(.3,1.8,.5,1) both}
@media (max-height:700px){#tut .tu-sc{height:250px}#tut .tu-ph{width:104px;height:132px}#tut .tu-sl h2{margin-top:14px;font-size:1.65rem}}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('tutorial ok')
