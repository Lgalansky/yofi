# Skill preview: batch of user changes.
#  1. The daily jackpot game (your photo vs the category's ribbon holder, win jackpot stars) is called "Jackpot Duel"
#     everywhere: Live games tile ("💰 Jackpot Duel"), its game screen ("🍃 Nature Jackpot Duel"), its result
#     ("Nature Jackpot Duel"), the "beaten while away" pop ("@kim.selfies beat you in a Jackpot Duel") and Rematch.
#  2. Live voting has suspense: votes arrive slowly at first, then slower for the last three ("🔥 Final votes…"),
#     "⚖️ Neck and neck!" when it's close, and a long pause before the deciding vote. About 8 seconds instead of 3.
#     Applies to every live 1 v 1 vote screen (Jackpot Duel, Photo Duel, friend challenges, ribbon bounties).
#  3. Shields: the Shields sheet shows each protected photo as a card ("🛡 Falls is protected"); placing a shield
#     plays a short moment (the photo appears, a shield flies from the 🛡 pill and slams onto it); the shield badge on
#     Gallery photos is bigger.
# Usage: python3 build-skill/polish2.py in.html out.html  (run after awaypop.py)
import sys, re
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (a[:70], c); s = s.replace(a, b)
# 1. names
R("`💰 ${short(k)} challenge`", "'💰 Jackpot Duel'")
R("${LG_IC[k] || '⭐'} ${esc(cn)} challenge</span>", "${LG_IC[k] || '⭐'} ${esc(cn.split(' ')[0])} Jackpot Duel</span>")
R("nm: `${T(jp.querySelector('.pr3-k'))} jackpot`,", "nm: `${T(jp.querySelector('.pr3-k')).split(' ')[0]} Jackpot Duel`,")
R("title: `@${P.h} took your ${crownName(k)} blue ribbon`, text: `Their photo beat your <b>${me.s.total}</b> ${esc(crownName(k).toLowerCase())} photo <b>${a}–${15 - a}</b>. Their photo is on the card now. Win it back?`",
  "title: `@${P.h} beat you in a Jackpot Duel`, text: `Their photo beat your <b>${me.s.total}</b> ${esc(crownName(k).split(' ')[0].toLowerCase())} photo <b>${a}–${15 - a}</b> and took your ${esc(crownName(k).split(' ')[0])} ribbon. Win it back?`")
R("<p class=\"rm2-s\">The ${esc(crownName(k))} blue ribbon is still in play.</p>", "<p class=\"rm2-s\">Jackpot Duel · the ${esc(crownName(k).split(' ')[0])} ribbon is still up for grabs.</p>")
R("$('#shGo').onclick = () => { closeSheet(); shPut(t); };", "$('#shGo').onclick = () => { closeSheet(); window.__shPut(t); };")
R("shPut(S.photos.find(x => x.id === b.dataset.shput));", "window.__shPut(S.photos.find(x => x.id === b.dataset.shput));")
R("<b>${isKing ? 'Photo Duel' : wasHolder ? 'Blue ribbon defence' : rematch ? 'Rematch' : 'Challenge'}</b>", "<b>${rematch ? 'Jackpot Duel · rematch' : 'Jackpot Duel'}</b>")
# 2. suspense: every live vote counter ticks through suspInt
n = 0
for vid in ['fbV', 'lbV', 'cbV', 'gbV', 'duV', 'kgV']:
    i = s.find("if (!$('#%s')) { clearInterval(iv);" % vid); assert i > 0, vid
    j = s.rfind("const iv = setInterval(() => {", 0, i); assert i - j < 120, vid
    s = s[:j] + "const iv = suspInt(() => {" + s[j + len("const iv = setInterval(() => {"):]; n += 1
JS = r'''
// ---- live voting with suspense ----
(() => { const SUSP = new Set(); let sn = 0; const _ci = window.clearInterval.bind(window);
  window.clearInterval = id => { if (typeof id === 'string' && SUSP.has(id)) SUSP.delete(id); else _ci(id); };
  const st = () => { const t = (document.querySelector('#sheetBody .kg2-n[id]') || {}).textContent || '', m = t.match(/(\d+) of (\d+)/); return m ? { v: +m[1], n: +m[2] } : null; };
  function fx() { const x = st(), lv = document.querySelector('#sheetBody .kg2-live'); if (!x || !lv) return; const left = x.n - x.v, bars = [...document.querySelectorAll('#sheetBody .kg2-bar:not(.res) i')].map(i => parseFloat(i.style.width) || 50);
    const close = bars.length === 2 && Math.abs(bars[0] - bars[1]) <= 14 && x.v >= 4;
    lv.innerHTML = left === 1 ? '<i></i>⚡ Deciding vote…' : left <= 3 ? '<i></i>🔥 Final votes…' : close ? '<i></i>⚖️ Neck and neck!' : '<i></i>Live voting';
    lv.classList.toggle('sus', left <= 3 || close); const bar = document.querySelector('#sheetBody .kg2-bar:not(.res)'); if (bar) { bar.classList.remove('bump'); void bar.offsetWidth; bar.classList.add('bump'); } }
  const delay = ms => { const x = st(); if (!x) return ms * 2; const left = x.n - x.v; return left <= 1 ? 1700 : left <= 3 ? 1000 : x.v < 3 ? 650 : 420; };
  window.suspInt = (fn, ms) => { const id = 'susp' + (++sn); SUSP.add(id);
    const step = () => { if (!SUSP.has(id)) return; try { fn(); } catch (e) { SUSP.delete(id); return; } if (!SUSP.has(id)) return; fx(); setTimeout(step, delay(ms)); };
    setTimeout(step, 900); return id; };
})();
// ---- shields: show the protected photo ----
(() => { const _put = window.__shPut;
  if (_put) window.__shPut = p => { _put(p); try { if (!p || !p.shield) return; const sh = $('#shell'), o = sh.getBoundingClientRect(), pill = $('#vfSh'), el = document.createElement('div'); el.className = 'shm';
      el.innerHTML = `<div class="shm-in"><span class="shm-ph"><img src="${p.src}" alt=""></span><b>🛡 ${esc(alName(p))} is protected</b><small>Blocks one steal while you’re away</small></div>`; sh.appendChild(el);
      const f = document.createElement('i'); f.className = 'shf-fly'; f.textContent = '🛡'; const a = pill ? pill.getBoundingClientRect() : { left: o.left + 40, top: o.top + 40, width: 0, height: 0 };
      f.style.left = (a.left + a.width / 2 - o.left) + 'px'; f.style.top = (a.top + a.height / 2 - o.top) + 'px'; sh.appendChild(f);
      setTimeout(() => { const ph = el.querySelector('.shm-ph').getBoundingClientRect(); f.style.transform = `translate(${ph.left + ph.width / 2 - a.left - a.width / 2}px, ${ph.top + ph.height / 2 - a.top - a.height / 2}px) scale(1.4)`; }, 350);
      setTimeout(() => { f.remove(); el.querySelector('.shm-ph').insertAdjacentHTML('beforeend', '<i class="shm-b">🛡</i>'); }, 1250);
      setTimeout(() => { el.classList.add('out'); setTimeout(() => el.remove(), 400); }, 2600); } catch (e) {} };
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]
# shields sheet: protected photos as cards
R("${on.length ? `<div class=\"shs-on\">${on.map(p => `<span><img src=\"${p.src}\" alt=\"\">🛡 ${esc(alName(p))}</span>`).join('')}</div>` : ''}",
  "${on.length ? `<div class=\"shs-on\">${on.map(p => `<span><img src=\"${p.src}\" alt=\"\"><b>🛡 ${esc(alName(p))} is protected</b></span>`).join('')}</div>` : ''}")
CSS = r'''
html body #sheetBody .kg2-live.sus{background:#B3261E!important;color:#fff!important;animation:susP .8s ease-in-out infinite}@keyframes susP{50%{transform:scale(1.08)}}
html body #sheetBody .kg2-bar.bump{animation:susB .35s ease-out}@keyframes susB{40%{transform:scaleY(1.5)}}
html body #sheetBody .shs-on{display:flex;flex-direction:column;gap:8px}html body #sheetBody .shs-on span{display:flex;align-items:center;gap:12px;padding:8px 14px 8px 8px;border-radius:16px;background:#EEF2FA;box-shadow:inset 0 0 0 1.5px #8FB6EE}
html body #sheetBody .shs-on img{width:54px;height:54px;border-radius:12px;object-fit:cover}html body #sheetBody .shs-on b{font:800 1rem "Nunito Sans",sans-serif;color:#24406F}
.shm{position:absolute;inset:0;z-index:85;display:grid;place-items:center;background:rgba(20,33,61,.55);animation:shmIn .3s}.shm.out{opacity:0;transition:opacity .4s}@keyframes shmIn{from{opacity:0}}
.shm-in{display:flex;flex-direction:column;align-items:center;gap:6px;padding:18px 22px;border-radius:22px;background:#FBF6EC;box-shadow:0 0 0 3px #D9AE4F,0 14px 30px rgba(0,0,0,.4)}
.shm-ph{position:relative;width:150px;height:150px;border-radius:18px;overflow:visible}.shm-ph img{width:100%;height:100%;border-radius:18px;object-fit:cover;box-shadow:0 0 0 3px #8FB6EE}
.shm-b{position:absolute;left:50%;top:50%;width:70px;height:70px;margin:-35px 0 0 -35px;display:grid;place-items:center;border-radius:50%;background:#14213D;font-style:normal;font-size:2.2rem;box-shadow:0 0 0 3px #D9AE4F,0 0 24px rgba(143,182,238,.9);animation:rdSlam .5s cubic-bezier(.2,1.6,.4,1)}
.shm-in b{font:900 1.2rem Fraunces,Georgia,serif;color:#14213D}.shm-in small{font:700 .85rem "Nunito Sans",sans-serif;color:#6B5B4B}
@keyframes rdSlam{from{transform:scale(3);opacity:0}}
html body .sh-bdg{width:36px!important;height:36px!important;font-size:1.2rem!important;top:8px!important;left:8px!important}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('polish2 ok', n)
