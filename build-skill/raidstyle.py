# Skill preview: the raid in the user's "Photo Raid" design (both steps titled PHOTO RAID; it is a raid, not a Photo Duel).
#  Step 1 "PHOTO RAID" (1 CHOOSE • 2 RAID): your photo framed at the top, the rival's gallery row
#  ("Leo's gallery · @leo_snaps · 🪙 558 · up to 112 to take"), "Choose 1 photo to raid", three framed photos with
#  a tick circle (tap selects, it doesn't start), gold "START RAID", "Your photo vs the photo you choose".
#  Step 2 "PHOTO RAID" (✓ CHOOSE • 2 RAID): the score reveal, then your photo vs theirs side by side, a WINNER ribbon on
#  the winner, "Your photo won the duel!" + "RAID WON!" + "+92 🪙", gold "COLLECT REWARD", "The photos stay with their
#  owners." Lost: "Leo's photo won the duel" + "So close!" with the touch-up button.
#  Royal-blue arch look built in CSS (the painted background can be swapped in later).
# Usage: python3 build-skill/raidstyle.py in.html out.html  (run after raidcoins.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
JS = r'''
// ---- raid screens in the "Photo Raid / Photo Duel" design ----
(() => {
  const steps = n => `<div class="rp-steps"><span class="${n === 1 ? 'on' : 'done'}"><i>${n === 1 ? '1' : '✓'}</i>CHOOSE</span><b>•</b><span class="${n === 2 ? 'on' : ''}"><i>2</i>RAID</span></div>`;
  const best = () => S.photos.filter(p => p.s && !p.heldBy).sort((a, b) => b.s.total - a.s.total)[0];
  // step 1: rebuild the wall
  function wall(el) { const inn = el.querySelector('.rd-in'), cards = [...el.querySelectorAll('.rd-card[data-rd]')]; if (!inn || cards.length < 3 || el.dataset.rp) return; el.dataset.rp = 1;
    const W = window.__rdWall || [], h = (W[0] && W[0].h) || 'leo_snaps', nm = rvName(h), me = best(), jar = el.querySelector('.rd-jar');
    const top = document.createElement('div'); top.className = 'rp';
    top.innerHTML = `<h1 class="rp-t">PHOTO RAID</h1>${steps(1)}<p class="rp-l">Your photo</p><div class="rp-me"><img src="${me ? me.src : ''}" alt=""><i>${me ? me.s.total : ''}</i></div>
      <div class="rp-rv"><span class="rp-av">${esc(nm[0] || 'L')}</span><span class="rp-rn"><b>${esc(nm)}’s gallery</b><small>@${esc(h)}</small></span></div>${jar ? `<p class="rp-jar">${jar.innerHTML}</p>` : ''}
      <h2 class="rp-h">Choose 1 photo to raid</h2><p class="rp-s">Pick the one you think scores lowest · beat it with your ${me ? me.s.total : ''}</p><div class="rp-w"></div>
      <button class="rp-go" disabled>START RAID</button><p class="rp-f">Your photo vs the photo you choose · nothing to lose</p>`;
    const w = top.querySelector('.rp-w'); cards.forEach(c => { c.classList.add('rp-c'); c.insertAdjacentHTML('beforeend', '<span class="rp-tick"></span>'); w.appendChild(c); });
    inn.innerHTML = ''; inn.appendChild(top);
    let sel = null; const go = top.querySelector('.rp-go');
    el.addEventListener('click', e => { const c = e.target.closest('.rp-c'); if (!c || window.__rdGo || el.dataset.pick) return; e.stopImmediatePropagation(); e.preventDefault();
      sel = c; w.querySelectorAll('.rp-c').forEach(x => x.classList.toggle('sel', x === c)); go.disabled = false; }, true);
    go.onclick = () => { if (!sel) return; window.__rdGo = 1; go.disabled = true; top.classList.add('going'); try { sel.click(); } finally { setTimeout(() => { window.__rdGo = 0; }, 50); } }; }
  new MutationObserver(() => { try { const el = document.getElementById('raid'); if (el) wall(el); } catch (e) {} }).observe(document.body, { childList: true, subtree: true });
  // step 2: the duel and its result
  const _rf = raidFight;
  raidFight = function (el, me, them, rv) { const r = _rf.apply(this, arguments);
    try { el.classList.add('rp-duel'); const st = rdStage(el); st.insertAdjacentHTML('afterbegin', `<h1 class="rp-t">PHOTO RAID</h1>${steps(2)}`); const b = st.querySelector('.rd-ban'); if (b) b.remove(); } catch (e) {} return r; };
  const _rd = raidDone;
  raidDone = function (el, me, them, rv, won, m, t) { const r = _rd.apply(this, arguments);
    try { const st = rdStage(el), go = st.querySelector('.rd-go'), back = st.querySelector('.rd-back'), conf = st.querySelector('.rd-conf'), a = window.__rdAmt, nm = rv.n;
      const card = (src, who, lab, sc, w) => `<figure class="rp-f2 ${w ? 'win' : ''}">${w ? '<span class="rp-rib">WINNER</span>' : ''}<span class="rp-who">${who}</span><span class="rp-ph"><img src="${src}" alt=""><i>${sc}</i></span><span class="rp-lab">${lab}</span></figure>`;
      const box = document.createElement('div'); box.className = 'rp rp-res';
      box.innerHTML = `<h1 class="rp-t">PHOTO RAID</h1>${steps(2)}<div class="rp-rv sm"><span class="rp-av">${esc(nm[0])}</span><span class="rp-rn"><b>${esc(nm)}’s gallery</b></span></div>
        <p class="rp-vsl">Your photo vs ${esc(nm)}’s photo</p><div class="rp-pair">${card(me.src, 'YOU', 'Your photo', m, won)}<span class="rp-vs">VS</span>${card(them.src, esc(nm.toUpperCase()), `${esc(nm)}’s photo`, t, !won)}</div>
        <p class="rp-msg">${won ? 'Your photo beat theirs!' : `${esc(nm)}’s photo scored higher`}</p><div class="rp-big">${won ? 'RAID WON!' : 'SO CLOSE!'}</div>
        ${won ? `<div class="rp-coins"><span>🪙</span><span>🪙</span><span>🪙</span><b>+${a} 🪙</b></div>` : `<p class="rp-s">${t} beat your ${m} · nothing lost · another raid is coming</p>`}
        <div class="rp-acts"></div><p class="rp-f">The photos stay with their owners.</p>`;
      const acts = box.querySelector('.rp-acts'); if (go) { if (won) go.textContent = 'COLLECT REWARD'; go.classList.add('rp-gold'); acts.appendChild(go); } if (back) acts.appendChild(back);
      st.innerHTML = ''; if (conf) st.appendChild(conf); st.appendChild(box); el.classList.add('rp-done'); } catch (e) {}
    return r; };
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
html body #raid{background:radial-gradient(130% 55% at 50% 0%,#3D52C9 0%,#1F37A8 38%,#14238A 70%,#0D1764 100%)!important}
html body #raid::before{content:"";position:absolute;left:6%;right:6%;top:3%;bottom:16%;border-radius:999px 999px 28px 28px;background:linear-gradient(180deg,#2C45B8,#2238A6 55%,#1B2E93);box-shadow:inset 0 0 0 3px rgba(255,255,255,.08),0 18px 40px -16px rgba(0,0,0,.6);pointer-events:none}
html body #raid::after{content:"";position:absolute;left:0;right:0;bottom:0;height:18%;background:linear-gradient(180deg,#3A3F8F,#2A2C6A);box-shadow:inset 0 3px 0 rgba(255,255,255,.12);pointer-events:none}
html body #raid .rd-rays,html body #raid .rd-sparks{opacity:.35}
html body #raid .rd-in{position:relative;z-index:2;padding:16px 14px 18px!important;justify-content:flex-start!important;overflow-y:auto;height:100%;box-sizing:border-box}
.rp{display:flex;flex-direction:column;align-items:center;width:100%;max-width:400px;margin:0 auto;text-align:center}
.rp-t{margin:0 0 6px;font:900 2.05rem/1 Fraunces,serif;letter-spacing:.01em;color:#FFD54A;background:linear-gradient(180deg,#FFF3B0 0%,#FFD54A 45%,#F0A81C 100%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;filter:drop-shadow(0 3px 0 #8A4B00) drop-shadow(0 6px 10px rgba(0,0,0,.45))}
.rp-steps{display:flex;align-items:center;gap:8px;margin-bottom:8px;font:900 .8rem 'Nunito Sans',sans-serif;letter-spacing:.05em}
.rp-steps span{display:flex;align-items:center;gap:6px;padding:4px 12px 4px 5px;border-radius:99px;background:rgba(10,20,80,.45);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.25);color:#B9C6F5}
.rp-steps span i{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-style:normal;background:rgba(255,255,255,.2);color:#fff;font-size:.75rem}
.rp-steps span.on{box-shadow:inset 0 0 0 2px #F2C23C;color:#FFE08A}.rp-steps span.on i{background:linear-gradient(#FFE58A,#E0A82E);color:#3A2600}
.rp-steps span.done i{background:#2E9A5B}.rp-steps b{color:#B9C6F5}
.rp-l{margin:0 0 4px;font:800 1.05rem 'Nunito Sans',sans-serif;color:#fff}
.rp-me{position:relative;width:104px;height:132px;border-radius:12px;padding:6px;background:linear-gradient(#FFF8E8,#E9D7B6);box-shadow:0 12px 24px -10px rgba(0,0,0,.6)}
.rp-me img{width:100%;height:100%;object-fit:cover;border-radius:8px;display:block}.rp-me i{position:absolute;right:-8px;top:-8px;min-width:30px;height:30px;padding:0 6px;border-radius:99px;display:grid;place-items:center;font:900 .95rem Fraunces,serif;font-style:normal;background:linear-gradient(#FFE58A,#E0A82E);color:#3A2600;box-shadow:0 0 0 2px #fff}
.rp-rv{display:flex;align-items:center;gap:10px;margin:8px 0 2px}.rp-rv.sm{margin:2px 0 4px}
.rp-av{width:40px;height:40px;border-radius:50%;display:grid;place-items:center;font:900 1.3rem 'Nunito Sans',sans-serif;color:#fff;background:#E86A8E;box-shadow:0 0 0 3px #F2C23C,0 4px 10px rgba(0,0,0,.4)}
.rp-rv.sm .rp-av{width:34px;height:34px;font-size:1rem}
.rp-rn{display:flex;flex-direction:column;align-items:flex-start;border-left:2px solid rgba(242,194,60,.7);padding-left:10px}.rp-rn b{font:900 1.2rem Fraunces,serif;color:#fff}.rp-rn small{font-weight:800;color:#B9C6F5}
.rp-jar{margin:2px 0 6px;padding:3px 12px;border-radius:99px;background:rgba(10,20,80,.45);box-shadow:inset 0 0 0 1.5px #F2C23C;font:800 .85rem 'Nunito Sans',sans-serif;color:#fff}.rp-jar b{color:#FFD54A}
.rp-h{margin:4px 0 0;font:900 1.35rem Fraunces,serif;color:#FFD54A;filter:drop-shadow(0 2px 0 #7A4200)}
.rp-s{margin:1px 0 6px;font:800 .85rem 'Nunito Sans',sans-serif;color:#E3E9FF}
.rp-w{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;width:100%;padding:8px 6px 14px;border-radius:14px;background:linear-gradient(180deg,transparent 70%,rgba(160,170,230,.35) 70%)}
html body #raid .rp-c{animation:none!important;border-radius:12px!important;padding:6px 6px 22px!important;background:linear-gradient(#FFF8E8,#E9D7B6)!important;box-shadow:0 10px 18px -8px rgba(0,0,0,.6)!important;transition:transform .15s}
html body #raid .rp-c .rd-tg,html body #raid .rp-c .rd-lamp,html body #raid .rp-c>b,html body #raid .rp-c>small,html body #raid .rp-c .rd-sc{display:none!important}
html body #raid .rp-c .rd-fr{height:96px!important;border-radius:8px!important;box-shadow:none!important;padding:0!important;background:none!important}
html body #raid .rp-c .rd-fr img{width:100%;height:100%;object-fit:cover;border-radius:8px}
.rp-tick{position:absolute;left:50%;bottom:-12px;transform:translateX(-50%);width:28px;height:28px;border-radius:50%;background:#FFFCF4;box-shadow:inset 0 0 0 3px #E0A82E,0 3px 6px rgba(0,0,0,.35)}
html body #raid .rp-c.sel{transform:translateY(-6px);background:linear-gradient(#FFE58A,#E0A82E)!important;box-shadow:0 0 0 3px #FFD54A,0 0 24px rgba(255,213,74,.7)!important}
html body #raid .rp-c.sel .rp-tick{background:#2D4E86;box-shadow:0 0 0 3px #FFD54A}html body #raid .rp-c.sel .rp-tick::after{content:"✓";display:grid;place-items:center;height:100%;color:#fff;font-weight:900}
.rp-go,html body #raid .rp-gold{display:block;width:100%;max-width:360px;margin:14px auto 0;padding:13px 0!important;border:0!important;border-radius:999px!important;background:linear-gradient(180deg,#FFF0A0 0%,#FFD54A 45%,#EFA516 100%)!important;color:#14238A!important;font:900 1.2rem 'Nunito Sans',sans-serif!important;letter-spacing:.03em;box-shadow:inset 0 -4px 0 rgba(150,80,0,.35),0 0 0 3px #FFE9A0,0 10px 22px -8px rgba(0,0,0,.6)!important;cursor:pointer;animation:none!important;min-height:0!important}
.rp-go[disabled]{opacity:.55;filter:saturate(.6)}
.rp-f{margin:10px 0 0;font:800 .85rem 'Nunito Sans',sans-serif;color:#E3E9FF}
.rp.going{opacity:.0;transition:opacity .4s}
html body #raid.rp-duel .rd-vs figure img{border-radius:10px}
.rp-vsl{margin:4px 0 8px;font:900 1.05rem 'Nunito Sans',sans-serif;color:#fff}
.rp-pair{display:flex;align-items:center;gap:6px;width:100%;justify-content:center}
.rp-f2{position:relative;margin:0;width:46%;display:flex;flex-direction:column;align-items:center}
.rp-who{padding:3px 16px;border-radius:99px;background:linear-gradient(#FFF6D6,#F3D27A);color:#3A2600;font:900 .85rem 'Nunito Sans',sans-serif;margin-bottom:8px}
.rp-ph{position:relative;display:block;width:100%;aspect-ratio:3/4;padding:7px;border-radius:14px;background:linear-gradient(#FFF8E8,#E9D7B6);box-sizing:border-box;box-shadow:0 10px 20px -8px rgba(0,0,0,.6)}
.rp-f2.win .rp-ph{background:linear-gradient(#FFE58A,#E0A82E);box-shadow:0 0 0 3px #FFD54A,0 0 26px rgba(255,213,74,.75)}
.rp-ph img{width:100%;height:100%;object-fit:cover;border-radius:8px;display:block}.rp-ph i{position:absolute;right:10px;bottom:26px;padding:1px 7px;border-radius:99px;background:rgba(15,25,90,.8);color:#fff;font:900 .85rem Fraunces,serif;font-style:normal}
.rp-lab{margin-top:-14px;position:relative;padding:3px 14px;border-radius:99px;background:linear-gradient(#FFF6D6,#F3D27A);color:#3A2600;font:900 .8rem 'Nunito Sans',sans-serif}
.rp-rib{position:absolute;top:34px;left:50%;transform:translateX(-50%);z-index:2;padding:4px 18px;background:linear-gradient(#FFE58A,#E0A82E);color:#5A2E00;font:900 1rem Fraunces,serif;border-radius:6px;box-shadow:0 4px 8px rgba(0,0,0,.35);white-space:nowrap}
.rp-vs{flex:none;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;font:900 1rem Fraunces,serif;color:#3A2600;background:linear-gradient(#FFE58A,#E0A82E);box-shadow:0 0 0 3px #FFF3C4,0 4px 10px rgba(0,0,0,.4);margin-top:20px}
.rp-msg{margin:10px 0 0;font:900 1.25rem 'Nunito Sans',sans-serif;color:#fff}
.rp-big{font:900 2.3rem/1.05 Fraunces,serif;color:#FFD54A;background:linear-gradient(180deg,#FFF3B0,#FFD54A 45%,#F0A81C);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;filter:drop-shadow(0 3px 0 #8A4B00) drop-shadow(0 6px 10px rgba(0,0,0,.45))}
.rp-coins{display:flex;align-items:center;gap:2px;margin-top:4px}.rp-coins span{font-size:1.6rem;filter:drop-shadow(0 3px 4px rgba(0,0,0,.4))}.rp-coins b{margin-left:8px;font:900 1.6rem Fraunces,serif;color:#fff}
.rp-acts{width:100%;display:flex;flex-direction:column;align-items:center}
html body #raid .rp-lab *,html body #raid .rp-who *{color:#2D4E86!important}
html body #raid .rp-res .rd-back{color:#E3E9FF!important}
html body #raid .rp-res .rd-go:not(.rp-gold){background:#FFFDF9!important}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('raidstyle ok')
