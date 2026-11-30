# Skill preview: an animated "How Yofi works" tutorial for new players (user request; 4-card layout from the user's design).
#  6 cards (user's design): 1 Build your Pets collection, 2 Milo got a vote!, then the 4 below.
#  Each card: a step chip (1/6), one title, one line, an animated scene, then the button. Skip is always there; swipe works.
#   1 Pick the crowd favourite: "Tap the photo you think will get more votes." A finger taps one, "64% picked this",
#     coins fly towards the coin balance. Footer: "Match the crowd to earn coins."
#   (card 4 is now "Your score went up!" with a "+3 points" pill and "Gold unlocked! Earn more coins per vote.";
#    card 5 is now "You captured Maya's photo!": Maya's dashed slot, arrow, Your gallery with the ribboned capture)
#   2 Give your photo a touch-up: your photo brightens as a sparkle sweeps across, the score counts 68 → 71 and a
#     "71 · Gold" laurel badge pops. "Higher scores earn more coins per vote."
#   3 Capture their photo: Yours 82 vs Rival 75; the rival photo flies into the empty slot in your gallery and pops
#     "+4 coins". "Beat their score. Their photo joins your gallery and earns you coins."
#   4 Play a cash duel (18+): real votes fill the bars; Entry $1.00 / Winner gets $1.70 (that row lights up).
#     "Real players vote. Most votes wins." Button: "Start voting for free".
#  Improvements on the design: "Capture" naming, "Next" on cards 2 and 3 (sending a new player into a feature
#  mid-tutorial would skip the cash card), no repeated photos, UK spelling.
#  Look: a warm gold panel with slowly turning rays, a glow and falling confetti, sitting between the balances and the
#  bottom menu so both stay in view; each card lights up what it talks about (coin balance; Gallery tab; cash balance
#  and Compete). Scenes size themselves to the room left after the text.
#  Opens once, the first time a signed-in player reaches Vote (after their first photo), and from a
#  "How it works" link on the landing screen. Uses the player's own photo where there is one.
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
  // every photo appears once, from the player's category first
  const free = all.filter(x => x.src && !own.has(x.src)), used = new Set(), take = list => { const x = list.find(z => !used.has(z.src)); if (x) used.add(x.src); return x ? x.src : ''; };
  const same = free.filter(x => x.cat === want), other = free.filter(x => x.cat !== want), one = () => take(same) || take(other);
  const me = mine ? mine.src : one(), s1 = one(), s2 = one(), vr = one(), pA = one(), pB = one(), rv = one(), du = one();
  const nm = mine ? esc(alName(mine)) : 'Your photo', cat = (mine && mine.cat && typeof galNm === 'function') ? esc(galNm(mine.cat)) : 'Pets';
  const C = typeof gemIcon === 'function' ? gemIcon('tu-ci') : '🪙';
  const slides = [
    { t: `Build your ${cat} collection`, s: 'Three photos complete a category.',
      sc: `<div class="tq0"><div class="tq0-sh"><i class="tq0-s"><img src="${s1}" alt=""></i><i class="tq0-s"><img src="${s2}" alt=""></i><i class="tq0-s tq0-e"><b>+</b><img src="${me}" alt=""></i></div><span class="tq0-me"><img src="${me}" alt=""><b>${nm}</b></span><b class="tq0-ok">3 / 3 ✓ ${cat} complete</b></div>` },
    { t: `${nm} got a vote!`, s: 'Each vote for your photo earns you coins.',
      sc: `<div class="tq5"><div class="tq5-vs"><span class="tu-ph a"><img src="${me}" alt=""><i class="tq5-tk">✓</i><b class="tq5-c">+4 ${C}</b></span><span class="tu-ph b"><img src="${vr}" alt=""></span></div><div class="tq5-w"><span>👛</span><b class="n0">0</b><i>→</i><b class="n1">4 coins</b></div></div>` },
    { t: 'Pick the crowd favourite', s: 'Tap the photo you think will get more votes.', foot: 'Match the crowd to earn coins.',
      sc: `<div class="tq1"><span class="tu-ph a"><img src="${pA}" alt=""><i class="tq1-pc">64% picked this</i></span><span class="tu-vs">VS</span><span class="tu-ph b"><img src="${pB}" alt=""></span><i class="tq1-h">👆</i><b class="tq1-c">+5 ${C}</b><i class="tq1-f f1">${C}</i><i class="tq1-f f2">${C}</i><i class="tq1-f f3">${C}</i></div>` },
    { t: 'Your score went up!', s: '',
      sc: `<div class="tq2"><span class="tq2-ph"><img src="${me}" alt=""><i class="tq2-sw"></i><b class="tq2-bd"><em>🌿</em> 71 · Gold <em class="r">🌿</em></b></span><span class="tq2-row"><span class="tq2-sc"><em class="n0">68</em><i>→</i><em class="n1">71</em></span><b class="tq2-pt">+3 points</b></span><span class="tq2-ln">Gold unlocked! Earn more coins per vote.</span></div>` },
    { t: 'You captured Maya’s photo!', s: '',
      sc: `<div class="tq6"><div class="tq6-their"><b>Maya’s gallery</b><i class="tq6-by">Captured by you</i><span class="tq6-fly"><img src="${rv}" alt=""></span></div>
        <svg class="tq6-arw" viewBox="0 0 60 70" aria-hidden="true"><path d="M8 4 C 52 10, 56 44, 30 60" fill="none" stroke="#E0A82E" stroke-width="7" stroke-linecap="round"/><path d="M18 52 L 30 64 L 40 48" fill="none" stroke="#E0A82E" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <div class="tq6-mine"><i class="tq6-ring l"></i><i class="tq6-ring r"></i><span class="tq6-lb">Your gallery</span><span class="tq6-ph a"><img src="${me}" alt=""><em>82</em></span><span class="tq6-ph b"><img src="${rv}" alt=""><em>75</em><i class="tq6-rib">Captured from Maya</i><i class="tq6-sp s1">✦</i><i class="tq6-sp s2">✦</i></span></div></div>` },
    { t: 'Win cash in Games', s: 'With your photos or your eye.', adult: 1,
      sc: `<div class="tq7">
        <div class="tq7-r r1"><span class="tq7-pr"><img src="${me}" alt=""><img src="${du}" alt=""></span><span class="tq7-t"><b>⚔️ Photo Duel</b><small>Your photo vs a rival’s</small></span><em>$1 → $1.70</em></div>
        <div class="tq7-r r2"><span class="tq7-ic">💰</span><span class="tq7-t"><b>Jackpot Duel</b><small>Win ⭐ · share the jackpot</small></span><em>$1,532</em></div>
        <div class="tq7-r r3"><span class="tq7-ic">🔥</span><span class="tq7-t"><b>Streak Championship</b><small>Pick the crowd’s choice</small></span><em>Beat 11</em></div>
        <div class="tq7-go">All in <b>🏆 Games</b><i>▼</i></div></div>` }
  ];
  const el = document.createElement('div'); el.id = 'tut'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-modal', 'true'); el.setAttribute('aria-label', 'How Yofi works');
  const HL = [['#segStudio'], ['#gemPill'], ['#gemPill'], ['#segStudio'], ['#segStudio', '#gemPill'], ['#wCash', '#segGallery']];
  const conf = [...Array(14)].map((_, k) => `<i class="tu-cf" style="left:${(k * 37 + 11) % 100}%;background:${['#F3C94B', '#E86A8E', '#5B8DEF', '#3CB57A', '#F59E0B'][k % 5]};animation-delay:${(k * .55).toFixed(2)}s;animation-duration:${(6 + k % 5).toFixed(1)}s"></i>`).join('');
  el.innerHTML = `<div class="tu-in"><i class="tu-rays" aria-hidden="true"></i><i class="tu-glow" aria-hidden="true"></i><div class="tu-conf" aria-hidden="true">${conf}</div>
    <div class="tu-top"><button class="tu-skip" id="tuSkip">Skip</button><span class="tu-chips"><i class="tu-18" hidden>18+</i><i class="tu-n" id="tuN">1/6</i></span></div>
    <div class="tu-stage">${slides.map((x, i) => `<section class="tu-sl" data-i="${i}"><h2>${x.t}</h2>${x.s ? `<p>${x.s}</p>` : ''}<div class="tu-sc">${x.sc}</div>${x.foot ? `<div class="tu-foot"><i></i><span>🐾</span><i></i></div><p class="tu-fl">${x.foot}</p>` : ''}</section>`).join('')}</div>
    <button class="btn block tu-go" id="tuGo">Next</button></div>`;
  document.body.appendChild(el);
  // sit between the balances and the menu (they stay in view); scale the scene to the room left
  const fit = () => { const g = document.querySelector('#gemPill'), nav = document.querySelector('#segJudge') && document.querySelector('#segJudge').closest('nav');
    const on = g && g.getClientRects().length && nav && nav.getClientRects().length && S && S.user;
    const top = on ? Math.round(g.getBoundingClientRect().bottom + 8) : 0, bot = on ? Math.round(innerHeight - nav.getBoundingClientRect().top + 6) : 0;
    el.classList.toggle('tu-framed', !!on); el.style.setProperty('--tt', top + 'px'); el.style.setProperty('--tb', bot + 'px'); el.style.setProperty('--tus', '1');
    requestAnimationFrame(() => { const st = el.querySelector('.tu-stage'); if (!st) return; el.classList.toggle('tu-small', st.clientHeight < 430);
      requestAnimationFrame(() => el.querySelectorAll('.tu-sl').forEach(x => { let h = 0; x.querySelectorAll('h2, p, .tu-foot').forEach(e => { h += e.offsetHeight + 8; });
        const inner = x.querySelector('.tu-sc>div'), nat = Math.max(120, inner ? inner.offsetHeight + 24 : 290);
        const k = Math.max(.4, Math.min(1.1, (st.clientHeight - h - 12) / nat)); x.style.setProperty('--tus', k.toFixed(3)); x.querySelector('.tu-sc').style.height = Math.round(nat * k) + 'px'; })); }); };
  fit(); addEventListener('resize', fit);
  const hl = k => { document.querySelectorAll('.tu-hl').forEach(x => x.classList.remove('tu-hl')); (HL[k] || []).forEach(q => { const t = document.querySelector(q); if (t) t.classList.add('tu-hl'); }); };
  let i = 0;
  const show = k => { i = Math.max(0, Math.min(slides.length - 1, k));
    el.querySelectorAll('.tu-sl').forEach((x, j) => { x.classList.toggle('on', j === i); x.classList.toggle('past', j < i); if (j === i) { x.classList.remove('play'); void x.offsetWidth; x.classList.add('play'); } });
    $('#tuN').textContent = `${i + 1}/${slides.length}`; el.querySelector('.tu-18').hidden = !slides[i].adult; hl(i);
    $('#tuGo').textContent = i === slides.length - 1 ? 'Start voting for free' : 'Next'; };
  const close = () => { hl(-1); removeEventListener('resize', fit); el.classList.add('out'); try { if (S) { S.tutDone = 1; save(); } } catch (e) {} setTimeout(() => { el.remove(); if (onDone) onDone(); }, 280); };
  $('#tuGo').onclick = () => { if (i < slides.length - 1) show(i + 1); else close(); };
  $('#tuSkip').onclick = close;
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
#tut .tq7{display:flex;flex-direction:column;gap:10px;width:min(340px,100%);margin:0 auto;padding-top:4px}
#tut .tq7-r{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:16px;background:linear-gradient(160deg,#24407A,#14254A);box-shadow:0 0 0 2px #D9B46A,0 10px 20px -12px rgba(0,0,0,.6);color:#fff;opacity:0;transform:translateY(14px) scale(.96)}
#tut .tu-sl.play .tq7-r{animation:tq7In .5s cubic-bezier(.2,.9,.3,1.3) forwards}
#tut .tu-sl.play .tq7-r.r2{animation-delay:.45s}#tut .tu-sl.play .tq7-r.r3{animation-delay:.9s}
@keyframes tq7In{to{opacity:1;transform:none}}
#tut .tq7-pr{display:flex;flex:none}#tut .tq7-pr img{width:30px;height:42px;object-fit:cover;border-radius:7px;box-shadow:0 0 0 2px #fff}#tut .tq7-pr img+img{margin-left:-8px}
#tut .tq7-ic{flex:none;width:52px;height:42px;display:grid;place-items:center;font-size:28px}
#tut .tq7-t{flex:1;min-width:0;display:flex;flex-direction:column;text-align:left}#tut .tq7-t b{font:800 15px 'Nunito Sans',sans-serif;white-space:nowrap}#tut .tq7-t small{font-weight:700;font-size:12px;color:#C9D6EE;white-space:nowrap}
#tut .tq7-r em{flex:none;font:900 17px Fraunces,serif;font-style:normal;color:#F2CD6B;white-space:nowrap}
#tut .tq7-go{margin-top:4px;text-align:center;font-weight:800;color:#5A4B3D;font-size:15px;opacity:0}#tut .tq7-go b{color:#7A4E00}
#tut .tq7-go i{display:block;font-style:normal;color:#E0A82E;font-size:18px;animation:tq7B 1s ease-in-out infinite}
#tut .tu-sl.play .tq7-go{animation:tq7In .5s 1.4s forwards}
@keyframes tq7B{50%{transform:translateY(5px)}}
#tut{position:fixed;inset:0;z-index:99999;display:flex;justify-content:center;background:transparent;opacity:0;transition:opacity .28s}
#tut:not(.tu-framed){background:#F6EFE3}
#tut.in{opacity:1}#tut.out{opacity:0}
#tut .tu-in{position:absolute;left:50%;transform:translateX(-50%);top:var(--tt,0);bottom:var(--tb,0);display:flex;flex-direction:column;width:calc(100% - 16px);max-width:470px;padding:10px 18px 16px;box-sizing:border-box;overflow:hidden;border-radius:26px;
  background:radial-gradient(120% 70% at 50% 50%,#FFF9EA 0%,#FBEACB 58%,#F4DAA8 100%);box-shadow:0 0 0 2px #E2BE6E,0 18px 40px -16px rgba(60,40,10,.55)}
#tut:not(.tu-framed) .tu-in{width:100%;border-radius:0;box-shadow:none;padding-top:max(14px,env(safe-area-inset-top))}
#tut .tu-rays{position:absolute;left:50%;top:52%;width:900px;height:900px;margin:-450px 0 0 -450px;border-radius:50%;pointer-events:none;opacity:.5;
  background:repeating-conic-gradient(from 0deg,rgba(255,255,255,.75) 0deg 9deg,rgba(255,255,255,0) 9deg 22.5deg);animation:tuSpin 40s linear infinite}
#tut .tu-glow{position:absolute;left:50%;top:52%;width:340px;height:340px;margin:-170px 0 0 -170px;border-radius:50%;pointer-events:none;background:radial-gradient(circle,rgba(255,224,122,.7),rgba(255,224,122,0) 70%)}
#tut .tu-conf{position:absolute;inset:0;pointer-events:none;overflow:hidden}
#tut .tu-cf{position:absolute;top:-12px;width:8px;height:12px;border-radius:2px;opacity:.7;animation:tuFall linear infinite}
@keyframes tuSpin{to{transform:rotate(360deg)}}
@keyframes tuFall{0%{transform:translateY(-20px) rotate(0)}100%{transform:translateY(900px) rotate(540deg)}}
#tut .tu-top,#tut .tu-stage,#tut .tu-go{position:relative;z-index:1}
#tut .tu-top{display:flex;align-items:center;justify-content:space-between;margin-bottom:2px}
#tut .tu-skip{border:0;background:none;font:800 .95rem 'Nunito Sans',sans-serif;color:#2D4E86;padding:6px 2px;cursor:pointer}
#tut .tu-chips{display:flex;gap:6px}
#tut .tu-chips i{font:800 .82rem 'Nunito Sans',sans-serif;font-style:normal;color:#6B4A12;padding:4px 11px;border-radius:99px;background:#FFF7E4;box-shadow:inset 0 0 0 1.5px #D9AE52}
#tut .tu-chips i[hidden]{display:none}
#tut .tu-stage{position:relative;flex:1;min-height:0}
#tut .tu-sl{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;opacity:0;transform:translateX(40px);transition:opacity .35s,transform .35s;pointer-events:none}
#tut .tu-sl.past{transform:translateX(-40px)}
#tut .tu-sl.on{opacity:1;transform:none;pointer-events:auto}
#tut .tu-sl h2{margin:2px 0 6px;font:800 1.75rem/1.08 Fraunces,serif;color:#1F2A44}
#tut.tu-small .tu-sl h2{font-size:1.45rem}
#tut.tu-small .tu-sl>p{font-size:.9rem}
#tut.tu-small .tu-foot{margin-top:0}
#tut .tu-sl>p{margin:0 0 6px;max-width:320px;font:700 .98rem/1.35 'Nunito Sans',sans-serif;color:#5A4B3D}
#tut .tu-sc{position:relative;width:100%;max-width:340px;height:calc(290px * var(--tus,1));display:flex;align-items:center;justify-content:center;cursor:pointer}
#tut .tu-sc>div{transform:scale(var(--tus,1));transform-origin:50% 50%}
#tut .tu-foot{display:flex;align-items:center;gap:10px;width:80%;margin-top:4px;color:#B8862E}
#tut .tu-foot i{flex:1;height:1.5px;background:#D9AE52}
#tut .tu-sl>p.tu-fl{margin:4px 0 0;font:italic 700 .95rem 'Nunito Sans',sans-serif;color:#5A4B3D}
#tut .tu-go{margin-top:8px;background:#2D4E86!important;color:#fff!important;font-family:'Nunito Sans',sans-serif!important}
html body .tu-hl{outline:3px solid #E9B52E!important;outline-offset:3px!important;border-radius:14px;animation:tuHl 1.1s ease-in-out infinite!important}
@keyframes tuHl{0%,100%{outline-offset:2px;outline-color:#E9B52E}50%{outline-offset:6px;outline-color:rgba(233,181,46,.55)}}
#tut .tu-ph{position:relative;display:block;width:124px;height:156px;border-radius:18px;overflow:hidden;background:#E9DFCC;box-shadow:0 0 0 3px #FFFDF9,0 10px 22px -10px rgba(40,30,20,.55)}
#tut .tu-ph img{width:100%;height:100%;object-fit:cover;display:block}
#tut .tu-vs{position:relative;z-index:2;margin:0 -12px;width:42px;height:42px;flex:none;border-radius:50%;display:grid;place-items:center;background:#2D4E86;color:#fff;font:900 .92rem Fraunces,serif;box-shadow:0 0 0 3px #FFFDF9}
#tut .tu-ci{width:1.05em;height:1.05em;vertical-align:-.16em}
.tu-land{display:block;margin:10px auto 0;font:800 .95rem 'Nunito Sans',sans-serif!important;color:#2D4E86!important}
@keyframes tuPop{0%{opacity:0;transform:scale(.3)}100%{opacity:1;transform:none}}
@keyframes tuFade{to{opacity:1}}
@keyframes tuWin{50%{transform:scale(1.07)}100%{transform:scale(1.04);box-shadow:0 0 0 4px #2E6B42,0 10px 22px -10px rgba(40,30,20,.55)}}
/* 1 pick */
#tut .tq1,#tut .tq3-vs,#tut .tq4-vs{position:relative;display:flex;align-items:center;justify-content:center}
#tut .tq1-pc{position:absolute;left:8px;right:8px;bottom:8px;padding:4px 0;border-radius:99px;font:800 .74rem 'Nunito Sans',sans-serif;font-style:normal;color:#fff;background:rgba(46,107,66,.92);opacity:0}
#tut .tq1-h{position:absolute;left:60px;top:40px;z-index:3;font-size:2.6rem;font-style:normal;opacity:0}
#tut .play .tq1-h{animation:tuTap 1.1s .3s ease-in-out both}
#tut .play .tq1 .a{animation:tuWin .5s 1.2s ease-out both}
#tut .play .tq1-pc{animation:tuFade .4s 1.4s both}
#tut .tq1-c{position:absolute;left:50%;top:-40px;transform:translateX(-50%);white-space:nowrap;font:900 1.4rem Fraunces,serif;color:#8A6410;opacity:0}
#tut .play .tq1-c{animation:tuPop .5s 1.8s cubic-bezier(.3,1.8,.5,1) both}
#tut .tq1-f{position:absolute;left:64px;top:60px;width:24px;height:24px;font-style:normal;opacity:0}
#tut .tq1-f svg{width:24px;height:24px}
#tut .play .tq1-f.f1{animation:tuFly 1s 1.9s ease-out both}#tut .play .tq1-f.f2{animation:tuFly 1s 2.05s ease-out both}#tut .play .tq1-f.f3{animation:tuFly 1s 2.2s ease-out both}
@keyframes tuTap{0%{opacity:0;transform:translate(60px,40px)}40%{opacity:1;transform:none}60%{transform:scale(.85)}80%,100%{opacity:1;transform:none}}
@keyframes tuFly{0%{opacity:1;transform:none}100%{opacity:0;transform:translate(110px,-190px) scale(.5)}}
/* 2 touch-up */
#tut .tq2{display:flex;flex-direction:column;align-items:center;gap:14px;padding-top:22px}
#tut .tq2-ph{position:relative;display:block;width:190px;height:196px;border-radius:20px;overflow:visible;box-shadow:0 0 0 4px #E7B94A,0 12px 26px -12px rgba(40,30,20,.55)}
#tut .tq2-ph img{width:100%;height:100%;object-fit:cover;border-radius:20px;filter:saturate(.35) brightness(.88) contrast(.9)}
#tut .play .tq2-ph img{animation:tuVivid 1.3s .5s ease-out both}
@keyframes tuVivid{to{filter:saturate(1.15) brightness(1.04) contrast(1.05)}}
#tut .tq2-sw{position:absolute;inset:0;border-radius:20px;overflow:hidden;pointer-events:none;background:linear-gradient(105deg,transparent 30%,rgba(255,255,255,.85) 50%,transparent 70%) no-repeat;background-size:220% 100%;background-position:180% 0;opacity:0}
#tut .play .tq2-sw{animation:tuSweep 1.1s .5s ease-in-out both}
@keyframes tuSweep{0%{opacity:1;background-position:180% 0}100%{opacity:1;background-position:-80% 0}}
#tut .tq2-bd{position:absolute;left:50%;top:-20px;transform:translateX(-50%);white-space:nowrap;padding:5px 14px;border-radius:99px;background:linear-gradient(#FFF3C4,#F3D27A);box-shadow:inset 0 0 0 2px #D9A21E,0 4px 10px -4px rgba(0,0,0,.35);font:900 1.15rem Fraunces,serif;color:#3A2A00;opacity:0}
#tut .tq2-bd em{font-style:normal;font-size:.9rem;display:inline-block}#tut .tq2-bd em.r{transform:scaleX(-1)}
#tut .play .tq2-bd{animation:tuBadge .6s 2.1s cubic-bezier(.3,1.8,.5,1) both}
@keyframes tuBadge{0%{opacity:0;transform:translateX(-50%) scale(.3)}100%{opacity:1;transform:translateX(-50%) scale(1)}}
#tut .tq2-sc{position:relative;display:flex;align-items:center;gap:10px;padding:5px 20px;border-radius:99px;background:#FFF9EC;box-shadow:inset 0 0 0 1.5px #E2D5BE;font:900 1.7rem Fraunces,serif}
#tut .tq2-sc em{font-style:normal}#tut .tq2-sc .n0{color:#6B5B4B}#tut .tq2-sc .n1{color:#2E6B42;opacity:.25}
#tut .tq2-sc i{font-style:normal;color:#6B5B4B;font-size:1.3rem}
#tut .play .tq2-sc .n1{animation:tuCount .4s 1.7s ease-out both}
@keyframes tuCount{0%{opacity:.25;transform:scale(.8)}60%{opacity:1;transform:scale(1.25)}100%{opacity:1;transform:none}}
/* 3 capture */
#tut .tq3{display:flex;flex-direction:column;align-items:center;gap:14px}
#tut .tq3 .tg{position:absolute;left:7px;top:7px;padding:2px 9px;border-radius:99px;background:#FFFDF9;font:800 .74rem 'Nunito Sans',sans-serif;font-style:normal;color:#2B2420}
#tut .tq3 .ts{position:absolute;right:7px;top:7px;padding:1px 9px;border-radius:99px;background:#FFFDF9;font:900 1.05rem Fraunces,serif;font-style:normal;color:#2B2420}
#tut .play .tq3-vs .a{animation:tuWin .5s .6s ease-out both}
#tut .play .tq3-vs .b{animation:tuLose .7s 1.1s ease-in both}
@keyframes tuLose{0%{opacity:1}100%{opacity:.35;transform:scale(.9) rotate(4deg);filter:grayscale(1)}}
#tut .tq3-g{display:flex;align-items:center;gap:12px;padding:10px 16px;border-radius:16px;background:#FFFDF9;box-shadow:inset 0 0 0 2px #E2D5BE}
#tut .tq3-s{position:relative;display:block;width:52px;height:64px;border-radius:10px;font-style:normal}
#tut .tq3-s img{width:100%;height:100%;object-fit:cover;border-radius:10px}
#tut .tq3-new{box-shadow:inset 0 0 0 2px #C9B48C;background:repeating-linear-gradient(45deg,transparent 0 6px,rgba(201,180,140,.25) 6px 9px)}
#tut .tq3-new img{opacity:0}
#tut .play .tq3-new img{animation:tuIn .6s 1.7s cubic-bezier(.3,1.6,.5,1) both}
#tut .play .tq3-new{animation:tuRing .1s 2.2s both}
@keyframes tuRing{to{box-shadow:0 0 0 3px #E0A82E;background:none}}
@keyframes tuIn{0%{opacity:0;transform:translateY(-110px) scale(1.8)}100%{opacity:1;transform:none}}
#tut .tq3-ar{font-style:normal;font-size:1.5rem;color:#D9A21E}
#tut .play .tq3-ar{animation:tuNudge .8s .9s ease-in-out 2 both}
@keyframes tuNudge{50%{transform:translateX(6px)}}
#tut .tq3-c{position:absolute;left:50%;top:-6px;transform:translate(-50%,0);white-space:nowrap;font:900 1.35rem Fraunces,serif;color:#8A6410;text-shadow:0 1px 0 #FFF6DE,0 0 6px #FFF6DE;opacity:0}
#tut .tq3-c svg{width:18px;height:18px;vertical-align:-3px}
#tut .play .tq3-c{animation:tuCoin 1.1s 2.4s ease-out both}
@keyframes tuCoin{0%{opacity:0;transform:translate(-50%,6px) scale(.5)}35%{opacity:1;transform:translate(-50%,-24px) scale(1.15)}100%{opacity:1;transform:translate(-50%,-28px) scale(1)}}
/* 4 cash duel */
#tut .tq4{display:flex;flex-direction:column;align-items:center;gap:9px}
#tut .tq4-bars{display:flex;gap:40px}
#tut .tq4-bars>i{display:block;width:120px;height:10px;border-radius:99px;background:#E9DFCC;overflow:hidden}
#tut .tq4-bars>i>i{display:block;height:100%;width:0;border-radius:99px}
#tut .tq4-bars .b1>i{background:#2E6B42}#tut .tq4-bars .b2>i{background:#B9A98E}
#tut .play .tq4-bars .b1>i{animation:tuB1 1.8s .3s ease-out both}#tut .play .tq4-bars .b2>i{animation:tuB2 1.8s .3s ease-out both}
@keyframes tuB1{to{width:64%}}@keyframes tuB2{to{width:36%}}
#tut .play .tq4-vs .a{animation:tuWin .5s 2.1s ease-out both}
#tut .tq4-r{display:flex;justify-content:space-between;align-items:center;width:280px;box-sizing:border-box;padding:7px 18px;border-radius:99px;background:#FFF9EC;box-shadow:inset 0 0 0 1.5px #D9C49A}
#tut .tq4-r span{font:800 1rem 'Nunito Sans',sans-serif;color:#5A3A00}
#tut .tq4-r b{font:900 1.2rem Fraunces,serif;color:#2E6B42}
#tut .play .tq4-r.w{animation:tuCash .7s 2.4s ease-out both}
@keyframes tuCash{0%{transform:scale(1)}50%{transform:scale(1.07)}100%{transform:scale(1.03);background:#E6F4EA;box-shadow:inset 0 0 0 2px #2E6B42}}

/* 0 collection */
#tut .tq0{display:flex;flex-direction:column;align-items:center;gap:12px}
#tut .tq0-sh{display:flex;gap:10px}
#tut .tq0-s{position:relative;display:block;width:84px;height:100px;border-radius:14px;overflow:hidden;font-style:normal;box-shadow:0 0 0 3px #FFFDF9,0 8px 18px -10px rgba(40,30,20,.5)}
#tut .tq0-s img{width:100%;height:100%;object-fit:cover;display:block}
#tut .tq0-e{box-shadow:none;border:2px dashed #C9A45E;box-sizing:border-box;background:rgba(255,253,249,.6)}
#tut .tq0-e b{position:absolute;inset:0;display:grid;place-items:center;font:700 2.2rem 'Nunito Sans',sans-serif;color:#B8862E}
#tut .tq0-e img{opacity:0}
#tut .tq0-me{position:relative;display:block;width:96px;height:100px;border-radius:18px;overflow:hidden;box-shadow:0 0 0 4px #E7B94A,0 12px 24px -12px rgba(40,30,20,.55)}
#tut .tq0-me img{width:100%;height:100%;object-fit:cover}
#tut .tq0-me b{position:absolute;left:50%;bottom:6px;transform:translateX(-50%);padding:2px 12px;border-radius:99px;background:#FFF7E4;font:800 .85rem 'Nunito Sans',sans-serif;color:#3A2A00}
#tut .play .tq0-me{animation:tuUp .7s 1s cubic-bezier(.5,0,.7,.4) both}
@keyframes tuUp{0%{opacity:1;transform:none}100%{opacity:0;transform:translate(94px,-112px) scale(.85)}}
#tut .play .tq0-e img{animation:tuFade .25s 1.6s both}
#tut .play .tq0-e{animation:tuSet .5s 1.6s cubic-bezier(.3,1.8,.5,1) both}
@keyframes tuSet{0%{transform:scale(1.2)}100%{transform:none;border:0;box-shadow:0 0 0 3px #E0A82E}}
#tut .play .tq0-e b{animation:tuOut .2s 1.5s both}
@keyframes tuOut{to{opacity:0}}
#tut .tq0-ok{margin-top:-100px;font:900 1.15rem 'Nunito Sans',sans-serif;color:#2E6B42;opacity:0;white-space:nowrap}
#tut .play .tq0-ok{animation:tuPop .5s 2.2s cubic-bezier(.3,1.8,.5,1) both}
/* 1 your photo got a vote */
#tut .tq5{display:flex;flex-direction:column;align-items:center;gap:16px}
#tut .tq5-vs{display:flex;gap:12px}
#tut .tq5-tk{position:absolute;right:6px;top:6px;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:#2E6B42;color:#fff;font:900 1.2rem 'Nunito Sans',sans-serif;font-style:normal;box-shadow:0 0 0 3px #FFFDF9;opacity:0}
#tut .play .tq5 .a{animation:tuWin .5s .5s ease-out both}
#tut .play .tq5-tk{animation:tuPop .45s .6s cubic-bezier(.3,1.8,.5,1) both}
#tut .tq5-c{position:absolute;left:8px;bottom:8px;padding:3px 11px;border-radius:99px;background:linear-gradient(#FFF3C4,#F3D27A);box-shadow:inset 0 0 0 1.5px #D9A21E;font:900 1.1rem Fraunces,serif;color:#3A2A00;opacity:0}
#tut .tq5-c svg{width:16px;height:16px;vertical-align:-2px}
#tut .play .tq5-c{animation:tuPop .5s 1.1s cubic-bezier(.3,1.8,.5,1) both}
#tut .tq5-w{display:flex;align-items:center;gap:10px;padding:6px 20px;border-radius:99px;background:#FFF9EC;box-shadow:inset 0 0 0 1.5px #E2D5BE;font:900 1.4rem Fraunces,serif}
#tut .tq5-w span{font-size:1.3rem}#tut .tq5-w i{font-style:normal;color:#6B5B4B}
#tut .tq5-w .n0{color:#6B5B4B}#tut .tq5-w .n1{color:#2E6B42;opacity:.25}
#tut .play .tq5-w .n1{animation:tuCount .4s 1.6s ease-out both}

#tut .tq2-row{display:flex;align-items:center;gap:12px}
#tut .tq2-pt{padding:5px 14px;border-radius:99px;background:#2E6B42;color:#EBF9F3;font:900 1.15rem 'Nunito Sans',sans-serif;opacity:0}
#tut .play .tq2-pt{animation:tuPop .45s 1.9s cubic-bezier(.3,1.8,.5,1) both}
#tut .tq2-ln{font:800 1rem 'Nunito Sans',sans-serif;color:#3A2E24;opacity:0}
#tut .play .tq2-ln{animation:tuFade .4s 2.4s both}
/* 5 you captured */
#tut .tq6{display:flex;flex-direction:column;align-items:center}
#tut .tq6-their{position:relative;width:140px;height:132px;border-radius:18px;border:3px dashed #B9A988;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;background:rgba(255,253,249,.55)}
#tut .tq6-their b{font:800 1.1rem/1.1 Fraunces,serif;color:#1F2A44}
#tut .tq6-by{padding:3px 11px;border-radius:99px;background:#FFF3D6;font:italic 800 .8rem 'Nunito Sans',sans-serif;color:#5A3A00;opacity:0}
#tut .play .tq6-by{animation:tuPop .4s 1.5s cubic-bezier(.3,1.8,.5,1) both}
#tut .tq6-fly{position:absolute;inset:6px;border-radius:12px;overflow:hidden}
#tut .tq6-fly img{width:100%;height:100%;object-fit:cover}
#tut .play .tq6-fly{animation:tq6Fly 1.1s .5s cubic-bezier(.6,0,.4,1) both}
@keyframes tq6Fly{0%{opacity:1;transform:none}100%{opacity:0;transform:translate(60px,190px) scale(.8)}}
#tut .tq6-arw{width:48px;height:56px;margin:-22px 0 0 160px}
#tut .tq6-mine{position:relative;display:flex;gap:14px;justify-content:center;padding:26px 16px 18px;margin-top:6px;border-radius:20px;background:#FFFDF6;box-shadow:inset 0 0 0 3px #E2BE6E,0 10px 24px -12px rgba(60,40,10,.5)}
#tut .tq6-ring{position:absolute;top:-12px;width:14px;height:28px;border-radius:8px;border:4px solid #C9962E;border-bottom-color:transparent;box-sizing:border-box}
#tut .tq6-ring.l{left:34px}#tut .tq6-ring.r{right:34px}
#tut .tq6-lb{position:absolute;left:50%;top:-16px;transform:translateX(-50%);white-space:nowrap;padding:4px 16px;border-radius:99px;background:#FFF3D6;box-shadow:inset 0 0 0 2px #E2BE6E;font:800 1rem 'Nunito Sans',sans-serif;color:#1F2A44}
#tut .tq6-ph{position:relative;display:block;width:118px;height:118px;border-radius:16px}
#tut .tq6-ph img{width:100%;height:100%;object-fit:cover;border-radius:16px;display:block}
#tut .tq6-ph.a img{box-shadow:0 0 0 4px #2E6B42}#tut .tq6-ph.b img{box-shadow:0 0 0 4px #E0A82E}
#tut .tq6-ph em{position:absolute;right:6px;top:6px;padding:1px 9px;border-radius:99px;background:#FFFDF9;font:900 1.05rem Fraunces,serif;font-style:normal;color:#1F2A44;box-shadow:0 2px 6px rgba(0,0,0,.25)}
#tut .tq6-ph.b{opacity:0}
#tut .play .tq6-ph.b{animation:tq6Land .6s 1.4s cubic-bezier(.3,1.6,.5,1) both}
@keyframes tq6Land{0%{opacity:0;transform:translateY(-120px) scale(1.25)}100%{opacity:1;transform:none}}
#tut .tq6-rib{position:absolute;left:-10px;right:-10px;bottom:-12px;padding:4px 0;transform:rotate(-4deg);background:#8E2530;color:#fff;font:800 .8rem Fraunces,serif;font-style:normal;text-align:center;box-shadow:0 3px 8px rgba(0,0,0,.3);opacity:0}
#tut .play .tq6-rib{animation:tq6Slap .35s 2s cubic-bezier(.3,1.8,.5,1) both}
@keyframes tq6Slap{0%{opacity:0;transform:rotate(-4deg) scale(1.6)}100%{opacity:1;transform:rotate(-4deg)}}
#tut .tq6-sp{position:absolute;font-style:normal;color:#F3C94B;font-size:1.4rem;opacity:0}
#tut .tq6-sp.s1{left:-18px;top:42%}#tut .tq6-sp.s2{right:-18px;top:36%}
#tut .play .tq6-sp{animation:tq6Tw 1.4s 2.1s ease-in-out infinite}
@keyframes tq6Tw{0%,100%{opacity:0;transform:scale(.4)}50%{opacity:1;transform:scale(1.15)}}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('tutorial ok')
