# Skill preview: duel restyle from the user's Pet Jackpot Duel mock-ups (Dec 16), rolled out to every duel.
#  - Start screens (Photo, Judge, Pairs duels via DX, and the Jackpot Duel sheet): blue banner-ribbon title over the
#    current destination's painted scene, question in a white pill, gold VS coin, "How to play/win" with a gold pill
#    tab and icon rows instead of numbers, gold-rimmed green price button, framed "Tonight's jackpot" plaque.
#  - Live voting page (Photo Duel and Jackpot Duel, the .kg2 screen): banner title, rosette with rays (gold trophy for
#    Photo Duel, blue paw rosette for Jackpot), "Who takes the ribbon?" / "Whose photo wins?", pink LIVE VOTING pill,
#    pink/blue photo frames with name ribbons, holder rosette, big pink/blue counts with gold bursts and "vote/votes",
#    a vote card "N of 15 votes" with 15 squares (pink rival, blue you, grey left) and "N votes left",
#    footer rows from the old subtitle. Removes the PET chip, medal, score/rival labels and "Members are voting" box.
#  - The Jackpot sheet look applies only to the Jackpot Duel start sheet (marked data-dsj), not to the Crowd
#    Championship sheets that share its classes.
#  - Squares fill rival votes first, then yours (vote order is not recorded).
# Usage: python3 build-skill/duelstyle.py in.html out.html   (preview: after improve3.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '__dsTick' in s: sys.exit('duelstyle already applied')
JS = r'''
/* duelstyle: decorate duel screens */
(() => {
  const ROS = g => `<div class="mk-ros${g ? ' gold' : ''}"><i class="t l"></i><i class="t r"></i><i class="p"></i><i class="c">${g ? '🏆' : '🐾'}</i></div>`;
  const scn = () => { try { return window.__GM ? window.__GM.scene() : ''; } catch (e) { return ''; } };
  const bare = t => (t || '').replace(/[\u{1F300}-\u{1FAFF}☀-➿]/gu, '').trim();
  function kg(k) {
    const top = k.querySelector('.kg2-top b'); if (!top) return;
    const jack = /jackpot/i.test(top.textContent);
    k.classList.add('mk'); k.style.setProperty('--sc', `url('${scn()}')`);
    top.textContent = (jack ? '🐾 ' : '🏆 ') + bare(top.textContent);
    const h = k.querySelector('.kg2-h');
    if (h) { h.insertAdjacentHTML('beforebegin', ROS(!jack)); h.textContent = jack ? 'Who takes the ribbon?' : 'Whose photo wins?'; }
    const kw = k.querySelector('.kg2-who .king'), K = k.querySelector('.kg2-ph.king'), M = k.querySelector('.kg2-ph.me');
    let nm = kw ? ((kw.querySelector('.unm') || {}).textContent || (jack ? kw.querySelector('small') : kw.querySelector('b') || {}).textContent) : '';
    nm = bare(nm); if (nm && nm[0] === '@') nm = nm.toLowerCase();
    if (K) { K.insertAdjacentHTML('beforeend', `<div class="mk-rib">${nm || 'Rival'}</div><div class="mk-cap2">${jack ? 'Ribbon holder' : 'Rival'}</div>`); if (jack) K.insertAdjacentHTML('beforeend', ROS(0).replace('mk-ros', 'mk-ros mk-hold')); }
    if (M) M.insertAdjacentHTML('beforeend', '<div class="mk-rib">You</div>');
    const sub = ((k.querySelector('.kg2-sub') || {}).textContent || '').replace(/\.$/, '');
    const rows = sub.split(' · ').filter(Boolean);
    const foot = jack ? `<div class="mk-foot">${ROS(0)}<p>${rows.map(r => '⭐ ' + r.charAt(0).toUpperCase() + r.slice(1)).join('<br>')}</p></div>` : (sub ? `<div class="mk-foot"><p>🏆 ${sub}</p></div>` : '');
    const back = k.querySelector('.kg2-back'); const at = back ? back.parentElement : null;
    if (at) at.insertAdjacentHTML('beforebegin', foot); else k.insertAdjacentHTML('beforeend', foot);
  }
  function count(k) {
    k.querySelectorAll('.kg2-who strong').forEach(st => { const sp = st.nextElementSibling; if (sp) { const t = st.textContent.trim() === '1' ? 'vote' : 'votes'; if (sp.textContent !== t) sp.textContent = t; } });
    const n = k.querySelector('.kg2-n'); if (!n) return;
    let c = n.closest('.mk-card');
    if (!c) { c = document.createElement('div'); c.className = 'mk-card'; n.parentNode.insertBefore(c, n); c.appendChild(n); c.insertAdjacentHTML('beforeend', '<div class="mk-seg"></div><span class="mk-left"></span>'); }
    const tot = +((n.textContent.match(/of (\d+)/) || [])[1] || 15);
    const ss = k.querySelectorAll('.kg2-who strong'); const r = +(ss[0] && ss[0].textContent) || 0, m = +(ss[1] && ss[1].textContent) || 0;
    const h = Array.from({ length: tot }, (_, i) => `<i class="${i < r ? 'r' : i < r + m ? 'm' : ''}"></i>`).join('');
    const sg = c.querySelector('.mk-seg'); if (sg.innerHTML !== h) sg.innerHTML = h;
    const left = Math.max(0, tot - r - m), lt = left ? `${left} vote${left === 1 ? '' : 's'} left` : 'Counting the last vote…';
    const L = c.querySelector('.mk-left'); if (L.textContent !== lt) L.textContent = lt;
  }
  window.__dsTick = () => {
    document.querySelectorAll('.dx:not([data-ds]), #sheetBody .pj:not([data-ds])').forEach(e => { e.setAttribute('data-ds', '1'); if (e.classList.contains('pj') && (!e.querySelector('.pj-vs') || e.classList.contains('gr'))) return; if (e.classList.contains('pj')) e.setAttribute('data-dsj', '1'); e.style.setProperty('--sc', `url('${scn()}')`); });
    document.querySelectorAll('.dx-how p span:not([data-ic])').forEach(sp => { const t = sp.parentElement.textContent.toLowerCase(); const ic = [[/refund/, '↩️'], [/study|peek|memor/, '👀'], [/tie|turn|faster/, '⏱️'], [/match|pairs? to/, '🃏'], [/friend|accept|link|send/, '💬'], [/judge|same 10|right pick/, '🎯'], [/enter|photo each|picks? a/, '📷'], [/voter|crowd|favourite/, '👥'], [/win|prize|most/, '🏆']].find(([r]) => r.test(t)); sp.setAttribute('data-ic', ic ? ic[1] : '⭐'); });
    document.querySelectorAll('.kg2').forEach(k => { if (!k.classList.contains('mk')) kg(k); count(k); });
  };
  setInterval(window.__dsTick, 250);
})();
'''
CSS = r'''
/* duelstyle */
html body #sheetBody .pj:not([data-dsj]) .pj-t{font-size:1.35rem !important;white-space:nowrap !important;overflow:visible !important;text-overflow:clip !important;max-width:none !important}
/* AFTER (mock): banner header, painted scene, gold VS coin, icon rows, gold-rim green button */
html body .dx,html body #sheetBody .pj[data-dsj]{position:relative !important;background:#FBF4E8 !important;overflow:hidden}
html body .dx::before,html body #sheetBody .pj[data-dsj]::before{content:"";position:absolute;left:-20px;right:-20px;top:-10px;height:330px;background:var(--sc) center 30%/cover;-webkit-mask-image:linear-gradient(#000 55%,transparent);mask-image:linear-gradient(#000 55%,transparent);z-index:0;pointer-events:none}
html body .dx > *,html body #sheetBody .pj[data-dsj] > *{position:relative;z-index:1}
html body .dx-top h2,html body #sheetBody .pj[data-dsj] .pj-t{position:relative;display:inline-flex !important;align-items:center;gap:8px;margin:6px auto 4px !important;padding:8px 34px 12px !important;color:#fff !important;font:900 1.6rem/1 Fraunces,serif !important;text-shadow:0 2px 0 #12306E;background:linear-gradient(180deg,#4A86EE,#2346A8) !important;clip-path:polygon(0 0,100% 0,95% 50%,100% 100%,0 100%,5% 50%);filter:drop-shadow(0 4px 0 #142F6E)}
html body .dx-x,html body #sheetBody .pj[data-dsj] .pj-x{background:#fff !important;border:3px solid #2D5FC4 !important;color:#14213D !important;z-index:3 !important}
html body .dx-q,html body #sheetBody .pj[data-dsj] .gs-what{display:inline-block !important;margin:8px auto 10px !important;padding:6px 14px !important;border-radius:99px !important;background:rgba(255,255,255,.9) !important;box-shadow:0 3px 10px rgba(20,33,61,.15) !important;align-self:center}
html body .dx{text-align:center}
html body .dx-how p,html body .dx-rules{text-align:left !important}
html body .dx-mid .dx-bolt{display:none !important}
html body .dx-mid b,html body #sheetBody .pj[data-dsj] .pj-x2{width:62px !important;height:62px !important;border-radius:50% !important;display:grid !important;place-items:center !important;background:radial-gradient(circle at 32% 26%,#FFF6C2,#FFD54A 45%,#E8A300 90%) !important;border:4px solid #fff !important;box-shadow:0 6px 12px -4px rgba(0,0,0,.45) !important;color:#14213D !important;-webkit-text-stroke:0 !important;text-shadow:none !important;font:900 1.4rem 'Nunito Sans',sans-serif !important;font-style:normal !important}
html body .dx-fr,html body #sheetBody .pj[data-dsj] .pj-ph{box-shadow:0 0 0 4px #fff,0 10px 20px rgba(20,33,61,.25) !important}
html body .dx-how,html body #sheetBody .pj[data-dsj] .hw{position:relative;margin-top:22px !important;padding-top:26px !important;border:2px solid #F1D88F !important;background:#FFF9EC !important}
html body .dx-hh{position:absolute !important;left:50%;top:-18px;transform:translateX(-50%);border:0 !important;padding:6px 18px !important;border-radius:99px;background:linear-gradient(#FFF0B8,#FBD86A);box-shadow:0 3px 0 #D9A841}
html body .dx-hh i,html body .dx-hh em{display:none !important}
html body .dx-hh b{font-size:1.15rem !important}
html body .dx-hh{display:flex !important;align-items:center;gap:6px;white-space:nowrap}
html body .dx-hh .dx-hic{display:inline-flex !important;flex-direction:row !important;font-size:1.2rem !important;line-height:1 !important;width:auto !important;height:auto !important}
html body #sheetBody .pj[data-dsj] .hw b{position:absolute !important;left:50%;top:-18px;transform:translateX(-50%);border:0 !important;padding:6px 18px !important;border-radius:99px;background:linear-gradient(#FFF0B8,#FBD86A);box-shadow:0 3px 0 #D9A841;white-space:nowrap;font-size:1.15rem !important}
html body .dx-how p span,html body #sheetBody .pj[data-dsj] .hw li::before{background:none !important;color:transparent !important;font-size:0 !important;width:30px !important}
html body .dx-how p span::after,html body #sheetBody .pj[data-dsj] .hw li::after{font-size:1.4rem;color:initial}
html body .dx-how p span::after{content:attr(data-ic)}
html body #sheetBody .pj[data-dsj] .hw li{position:relative;padding-left:40px !important}
html body #sheetBody .pj[data-dsj] .hw li::before{content:"" !important}
html body #sheetBody .pj[data-dsj] .hw li::after{position:absolute;left:4px}
html body #sheetBody .pj[data-dsj] .hw li:nth-child(1)::after{content:"👥"}html body #sheetBody .pj[data-dsj] .hw li:nth-child(2)::after{content:"⭐"}html body #sheetBody .pj[data-dsj] .hw li:nth-child(3)::after{content:"🪙"}
html body .dx-go,html body #sheetBody .pj[data-dsj] .pj-go{border:4px solid #F2C14E !important;background:linear-gradient(180deg,#7EE39A,#2FA055 50%,#1B7A3D) !important;box-shadow:inset 0 3px 0 rgba(255,255,255,.45),0 5px 0 #C98A12 !important;font-family:Fraunces,serif !important;font-size:1.45rem !important}
html body #sheetBody .pj[data-dsj] .pj-pot{border:5px solid #F2C14E !important;border-radius:30px 30px 22px 22px !important;box-shadow:0 0 0 3px #C98A12,0 10px 20px -8px rgba(0,0,0,.4) !important}
html body #sheetBody .pj[data-dsj] .pj-pot::before{content:"🪙";position:absolute;left:8px;bottom:6px;top:auto;font-size:2.1rem;letter-spacing:0;opacity:1}
html body #sheetBody .pj[data-dsj] .pj-pot::after{content:"🪙";position:absolute;right:8px;bottom:6px;top:auto;font-size:2.1rem;animation:none}
html body #sheetBody .pj[data-dsj] .pj-pot small::before{content:"TONIGHT’S ";}
html body #sheetBody .pj[data-dsj] .pj-rib{transform:scale(1.5);transform-origin:top left}
html body #sheetBody .pj[data-dsj] .pj-stars{order:0}
html body .kg2.mk .kg2-who{position:relative;gap:10px !important}
html body .kg2.mk .kg2-who > div{position:relative;text-align:center}
html body .kg2.mk .kg2-who strong{display:block !important;position:relative;font:900 3.6rem/1 Fraunces,serif !important;margin:6px auto 0 !important;width:max-content;padding:0 26px;-webkit-text-stroke:0 !important}
html body .kg2.mk .kg2-who .king strong{color:#D9346B !important;text-shadow:0 3px 0 #9E1E4A}
html body .kg2.mk .kg2-who .me strong{color:#2D5FC4 !important;text-shadow:0 3px 0 #173A86}
html body .kg2.mk .kg2-who strong::before,html body .kg2.mk .kg2-who strong::after{content:"";position:absolute;top:50%;width:18px;height:22px;transform:translateY(-55%);background:
 linear-gradient(#F2B632,#F2B632) 50% 0/4px 7px no-repeat,
 linear-gradient(#F2B632,#F2B632) 0 50%/7px 4px no-repeat,
 linear-gradient(#F2B632,#F2B632) 50% 100%/4px 7px no-repeat;opacity:.95}
html body .kg2.mk .kg2-who strong::before{left:0;transform:translateY(-55%) scaleX(-1) rotate(0deg);background:
 linear-gradient(35deg,transparent 42%,#F2B632 42% 58%,transparent 58%) 0 0/18px 9px no-repeat,
 linear-gradient(#F2B632,#F2B632) 0 50%/12px 4px no-repeat,
 linear-gradient(-35deg,transparent 42%,#F2B632 42% 58%,transparent 58%) 0 100%/18px 9px no-repeat}
html body .kg2.mk .kg2-who strong::after{right:0;background:
 linear-gradient(35deg,transparent 42%,#F2B632 42% 58%,transparent 58%) 0 0/18px 9px no-repeat,
 linear-gradient(#F2B632,#F2B632) 0 50%/12px 4px no-repeat,
 linear-gradient(-35deg,transparent 42%,#F2B632 42% 58%,transparent 58%) 0 100%/18px 9px no-repeat}
html body .kg2.mk .kg2-who strong + span{display:block;font:900 1.15rem 'Nunito Sans',sans-serif !important;margin-top:2px}
html body .kg2.mk .kg2-who .king strong + span{color:#D9346B !important}
html body .kg2.mk .kg2-who .me strong + span{color:#2D5FC4 !important}
html body .kg2.mk .kg2-bar{display:none !important}
html body .kg2.mk .mk-card{margin:14px 4px 6px;padding:14px 14px 10px;border-radius:20px;background:#FFF9EC;border:2px solid #F1D88F;box-shadow:0 6px 14px -8px rgba(20,33,61,.3);text-align:center}
html body .kg2.mk .mk-card .kg2-n{font:900 1.35rem Fraunces,serif !important;color:#14213D !important;margin:0 0 10px !important}
html body .kg2.mk .mk-seg{display:grid;grid-template-columns:repeat(15,1fr);gap:4px}
html body .kg2.mk .mk-seg i{height:18px;border-radius:5px;background:#E6E1D6;box-shadow:inset 0 2px 0 rgba(0,0,0,.06)}
html body .kg2.mk .mk-seg i.r{background:linear-gradient(#F0628F,#D9346B);box-shadow:inset 0 2px 0 rgba(255,255,255,.4)}
html body .kg2.mk .mk-seg i.m{background:linear-gradient(#5C8EF0,#2D5FC4);box-shadow:inset 0 2px 0 rgba(255,255,255,.4)}
html body .kg2.mk .mk-left{display:block;margin-top:8px;font:800 .95rem 'Nunito Sans',sans-serif;color:#5A6B8C}

html body .kg2.mk .kg2-wait{display:none !important}
html body .kg2.mk .kg2-vs .kg2-ph.king,html body .kg2.mk .kg2-vs .kg2-ph.king img{border-color:#E0507E !important;outline-color:#E0507E !important}
html body .kg2.mk .kg2-vs .kg2-ph.king{box-shadow:0 0 0 4px #E0507E,0 8px 16px rgba(20,33,61,.2) !important}
html body .kg2.mk .kg2-vs .kg2-ph.me{box-shadow:0 0 0 4px #2D5FC4,0 8px 16px rgba(20,33,61,.2) !important}
html body .kg2.mk .kg2-vs .kg2-ph{border:0 !important}
html body .kg2.mk .kg2-who .king small{color:#D9346B !important}
html body .kg2.mk .kg2-who .me small{color:#2D5FC4 !important}
html body .kg2.mk{position:relative;overflow:hidden;background:#FBF4E8 !important}
html body .kg2.mk::before{content:"";position:absolute;left:-20px;right:-20px;top:-10px;height:300px;background:var(--sc) center 35%/cover;-webkit-mask-image:linear-gradient(#000 45%,transparent);mask-image:linear-gradient(#000 45%,transparent);z-index:0;pointer-events:none}
html body .kg2.mk > *{position:relative;z-index:1}
html body .kg2.mk .kg2-top{justify-content:center !important;position:relative}
html body .kg2.mk .kg2-top .kg2-ic:first-child{display:none !important}
html body .kg2.mk .kg2-top .kg2-ic:last-child{position:absolute !important;right:2px;top:4px;width:36px;height:36px;border-radius:50%;background:#fff !important;border:3px solid #2D5FC4 !important;color:#14213D !important;display:grid;place-items:center;z-index:3}
html body .kg2.mk .kg2-top .kg2-ic svg{width:18px;height:18px}
html body .kg2.mk .kg2-top b{display:inline-flex;align-items:center;gap:8px;padding:8px 36px 12px !important;color:#fff !important;font:900 1.55rem/1 Fraunces,serif !important;text-shadow:0 2px 0 #12306E;background:linear-gradient(180deg,#4A86EE,#2346A8);clip-path:polygon(0 0,100% 0,95% 50%,100% 100%,0 100%,5% 50%);filter:drop-shadow(0 4px 0 #142F6E)}
html body .kg2.mk .kg2-cat,html body .kg2.mk .kg2-crown,html body .kg2.mk .kg2-sub,html body .kg2.mk .kg2-wait,html body .kg2.mk .kg2-bar{display:none !important}
html body .kg2.mk .mk-ros{position:relative;width:96px;height:120px;margin:6px auto 2px}
html body .kg2.mk .mk-ros::before{content:"";position:absolute;left:50%;top:44px;width:190px;height:190px;transform:translate(-50%,-50%);border-radius:50%;background:repeating-conic-gradient(rgba(255,213,74,.95) 0 5deg,transparent 5deg 22deg);-webkit-mask-image:radial-gradient(circle,transparent 46px,#000 48px,#000 70px,transparent 92px);mask-image:radial-gradient(circle,transparent 46px,#000 48px,#000 70px,transparent 92px)}
html body .kg2.mk .mk-ros .t{position:absolute;top:58px;width:30px;height:58px;background:linear-gradient(#3B6FE0,#1E46A6);clip-path:polygon(0 0,100% 0,100% 100%,50% 82%,0 100%)}
html body .kg2.mk .mk-ros .t.l{left:18px;transform:rotate(18deg)}html body .kg2.mk .mk-ros .t.r{right:18px;transform:rotate(-18deg)}
html body .kg2.mk .mk-ros .p{position:absolute;left:4px;top:-4px;width:88px;height:88px;border-radius:50%;background:radial-gradient(circle,#2F63D8 52%,transparent 53%),repeating-conic-gradient(#3C72E8 0 12deg,#1E46A6 12deg 24deg);-webkit-mask-image:radial-gradient(circle,#000 62%,transparent 63%),repeating-conic-gradient(#000 0 7deg,transparent 7deg 12deg);-webkit-mask-composite:source-over;filter:drop-shadow(0 4px 4px rgba(0,0,0,.3))}
html body .kg2.mk .mk-ros .c{position:absolute;left:26px;top:18px;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;font-size:1.45rem;background:radial-gradient(circle at 35% 30%,#FFF4B8,#FFD54A 50%,#E3A100);box-shadow:0 0 0 3px #FFE58A,inset 0 -3px 0 rgba(0,0,0,.12)}
html body .kg2.mk .kg2-h{font:900 1.85rem/1.1 Fraunces,serif !important;color:#14213D !important;margin:4px 0 8px !important}
html body .kg2.mk .kg2-live{position:relative;display:inline-flex !important;align-items:center;gap:8px;padding:6px 18px !important;border-radius:99px !important;background:linear-gradient(#F0628F,#D9346B) !important;color:#fff !important;font:900 .95rem 'Nunito Sans',sans-serif !important;letter-spacing:.04em;box-shadow:0 3px 0 #A21F4D !important;margin-bottom:16px !important}
html body .kg2.mk .kg2-live i{background:#fff !important;width:10px !important;height:10px !important}
html body .kg2.mk .kg2-live::before,html body .kg2.mk .kg2-live::after{content:"";position:absolute;top:50%;width:22px;height:22px;transform:translateY(-50%);background:linear-gradient(28deg,transparent 42%,#F2B632 42% 58%,transparent 58%) 0 0/22px 8px no-repeat,linear-gradient(#F2B632,#F2B632) 0 50%/16px 4px no-repeat,linear-gradient(-28deg,transparent 42%,#F2B632 42% 58%,transparent 58%) 0 100%/22px 8px no-repeat}
html body .kg2.mk .kg2-live::before{left:-30px;transform:translateY(-50%) scaleX(-1)}html body .kg2.mk .kg2-live::after{right:-30px}
html body .kg2.mk .kg2-vs{gap:18px !important;overflow:visible !important}
html body .kg2.mk .kg2-vs .kg2-ph{border:0 !important;border-radius:20px !important;overflow:visible !important;position:relative}
html body .kg2.mk .kg2-vs .kg2-ph img{border-radius:16px !important}
html body .kg2.mk .kg2-vs .kg2-ph.king{box-shadow:0 0 0 5px #E0507E,0 10px 18px rgba(20,33,61,.22) !important}
html body .kg2.mk .kg2-vs .kg2-ph.me{box-shadow:0 0 0 5px #2D5FC4,0 10px 18px rgba(20,33,61,.22) !important}
html body .kg2.mk .kg2-vs .dp-chg{display:none !important}
html body .kg2.mk .mk-rib{position:absolute;left:-10px;right:-10px;bottom:-14px;height:34px;display:grid;place-items:center;color:#fff;font:900 1.05rem 'Nunito Sans',sans-serif;clip-path:polygon(0 0,100% 0,94% 50%,100% 100%,0 100%,6% 50%);z-index:2}
html body .kg2.mk .king .mk-rib{background:linear-gradient(#F0628F,#C92A5E)}html body .kg2.mk .me .mk-rib{background:linear-gradient(#4A86EE,#2346A8)}
html body .kg2.mk .mk-hold{position:absolute;left:-12px;top:-14px;transform:scale(.52);transform-origin:top left;z-index:3}
html body .kg2.mk .mk-hold.mk-ros{margin:0}
html body .kg2.mk .kg2-vs > b, html body .kg2.mk .kg2-vs .kg2-x, html body .kg2.mk .kg2-vs > span{z-index:4}
html body .kg2.mk .kg2-who{margin-top:26px !important}
html body .kg2.mk .kg2-who small, html body .kg2.mk .kg2-who b{display:none !important}
html body .kg2.mk .kg2-who .mk-cap{display:block;font:900 .95rem 'Nunito Sans',sans-serif;color:#14213D;margin-top:-18px;margin-bottom:6px}
html body .kg2.mk .kg2-who strong + span{color:#14213D !important}
html body .kg2.mk .mk-foot{display:flex;align-items:center;justify-content:center;gap:10px;margin:14px 0 4px}
html body .kg2.mk .mk-foot .mk-ros{transform:scale(.6);margin:-24px -18px -28px -14px}
html body .kg2.mk .mk-foot p{margin:0;text-align:left;font:900 1rem/1.7 'Nunito Sans',sans-serif;color:#14213D}
html body .kg2.mk .mk-ros::before{width:150px;height:150px;-webkit-mask-image:radial-gradient(circle,transparent 46px,#000 48px,#000 58px,transparent 74px);mask-image:radial-gradient(circle,transparent 46px,#000 48px,#000 58px,transparent 74px)}
html body .kg2.mk .mk-hold::before,html body .kg2.mk .mk-foot .mk-ros::before{display:none}
html body .kg2.mk .kg2-vs{margin:0 12px !important}
html body .kg2.mk .mk-rib{left:6px;right:6px;bottom:-16px}
html body .kg2.mk .kg2-who{margin-top:30px !important}
html body .kg2.mk .kg2-who .mk-cap{margin-top:0;margin-bottom:2px}
html body .kg2.mk .kg2-vs > :not(.kg2-ph){width:58px !important;height:58px !important;border-radius:50% !important;display:grid !important;place-items:center !important;background:radial-gradient(circle at 32% 26%,#FFF6C2,#FFD54A 45%,#E8A300 90%) !important;border:4px solid #fff !important;box-shadow:0 6px 12px -4px rgba(0,0,0,.45) !important;color:#14213D !important;font:900 1.3rem 'Nunito Sans',sans-serif !important}
html body .kg2.mk .kg2-who .king strong + span,html body .kg2.mk .kg2-who .me strong + span{color:#14213D !important}
html body .kg2.mk .kg2-who .mk-cap{display:none}
html body .kg2.mk .mk-cap2{position:absolute;left:0;right:0;bottom:-40px;text-align:center;font:900 .95rem 'Nunito Sans',sans-serif;color:#14213D}
html body .kg2.mk .kg2-who{margin-top:40px !important}

html body .kg2.mk .mk-ros.gold .p{background:radial-gradient(circle,#F2B632 52%,transparent 53%),repeating-conic-gradient(#FFD54A 0 12deg,#E3A100 12deg 24deg)}
html body .kg2.mk .mk-ros.gold .t{background:linear-gradient(#F2B632,#C98A12)}
html body .kg2.mk .mk-ros.gold .c{background:radial-gradient(circle at 35% 30%,#fff,#FFF2C4);box-shadow:0 0 0 3px #fff}
'''

def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)

R("Win stars, share tonight’s pot · voters pick", "Win stars, share tonight’s prize")
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('duelstyle ok')
