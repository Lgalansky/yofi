# Skill preview: the first-login-of-the-day pop (from the user's two mock-ups, Dec 14).
#  - Shows once a day, the first time the player opens the app on a new calendar day, on the Vote screen.
#  - Raided version (one of your photos is held by a rival): "<Rival> captured <Photo>!", the photo in a purple
#    frame with a gold lock and its level, a live "Free return in hh:mm:ss" timer, one navy "Win <Photo> back"
#    button (the existing free win-back battle) and a "Wait and keep voting" link. Overnight coins are added
#    automatically and shown on a small strip, so the pop keeps to two actions.
#  - Normal version: "While you were away", the top three photos fanned with the leader in a gold frame, a ribbon
#    "<Photo> led with N votes", a navy totals bar (votes | coins), one row per photo (votes x coins per vote = +coins)
#    and one gold "Collect N coins" button.
#  - Overnight votes are simulated for the prototype from hours away and each photo's score (stated in the README).
#  - Test hook: window.__dayTest(raided) shows the pop now (raided = true holds your best photo with Maya).
# Usage: python3 build-skill/dayback.py in.html out.html   (preview: after vlayout.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)

# the old "While you were away" celebrate pop gives way to the daily pop
R("setInterval(() => { try { awayPop(); } catch (e) {} }, 1500);",
  "setInterval(() => { try { if (window.__dayPop && window.__dayPop()) return; awayPop(); } catch (e) {} }, 1500);")

JS = r'''
// ---- first login of the day ----
(() => {
  const DB_LAST = S.lastSeen || 0, dayOf = t => new Date(t).toDateString(), TODAY = () => dayOf(Date.now());
  const COIN = '<i class="gm-coin" aria-hidden="true"></i>';
  const per = p => GAL.BASE * galMult(p.s.total);
  const LVL = v => v >= 90 ? 'Elite' : v >= 80 ? 'Diamond' : v >= 70 ? 'Gold' : 'Silver';
  const pn = p => `<i class="dp-pn">${esc(alName(p))}</i>`;
  const earners = () => (S.photos || []).filter(p => p.s && !p.heldBy).sort((a, b) => (a.at || 0) - (b.at || 0));
  // simulated overnight votes: more hours away and higher scores bring more votes (prototype only)
  function overnight(hrs) { const list = earners().map((p, i) => { const w = Math.pow(p.s.total / 75, 3), v = Math.max(1, Math.round(hrs * 1.1 * w * (0.7 + ((hsh(p.id + TODAY()) % 60) / 100))));
      return { p, v, c: v * per(p) }; }).sort((a, b) => b.v - a.v);
    return { list, votes: list.reduce((a, x) => a + x.v, 0), coins: list.reduce((a, x) => a + x.c, 0) }; }
  function box() { const sh = $('#shell'), pill = $('#gemPill'), nav = document.querySelector('#shell > nav.seg, #shell > .seg'); const sr = sh.getBoundingClientRect();
    const top = pill ? pill.getBoundingClientRect().bottom - sr.top + 10 : 60, bot = nav ? sr.bottom - nav.getBoundingClientRect().top : 80; return { top, bot }; }
  let TICK = null;
  function close(d) { clearInterval(TICK); d.classList.add('out'); setTimeout(() => d.remove(), 260); }
  function fly(n, from) { if (!n) return; S.gems = (S.gems || 0) + n; S.vgJar = 0; save(); try { gemExplosion(n, { mid: 1, from }); } catch (e) { try { paintGems(); } catch (e2) {} } }
  function show(raidedP, hrs) {
    const O = overnight(hrs); if (!O.list.length && !raidedP) return false;
    const d = document.createElement('div'); d.id = 'dp'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true');
    const b = box(); d.style.top = b.top + 'px'; d.style.bottom = b.bot + 'px';
    let bg = ''; try { bg = window.__GM.scene(); } catch (e) {} if (bg) d.style.setProperty('--dpbg', `url('${bg}')`);
    if (raidedP) { const p = raidedP, who = `<b class="dp-pl">${esc(rvName(p.heldBy))}</b>`;
      d.innerHTML = `<div class="dp-in"><h2 class="dp-h">${who} captured ${pn(p)}!</h2>
        <div class="dp-cap"><img src="${p.src}" alt=""><span class="dp-lock" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M7.5 10.5V8a4.5 4.5 0 0 1 9 0v2.5" fill="none" stroke="#B8780B" stroke-width="2.6"/><rect x="4.5" y="10" width="15" height="11" rx="3" fill="#F4BE36" stroke="#B8780B" stroke-width="1.4"/><circle cx="12" cy="14.6" r="1.7" fill="#7A4E00"/><path d="M12 15.6v2.6" stroke="#7A4E00" stroke-width="1.8" stroke-linecap="round"/></svg></span><em>${LVL(p.s.total)} · ${p.s.total}</em></div>
        <div class="dp-card"><div class="dp-tm"><span aria-hidden="true">⏱</span>Free return in <b data-tm>--:--:--</b></div>
          <p class="dp-tx">The coins ${pn(p)} earned are yours. ${esc(rvName(p.heldBy))} earns from it until it comes back.</p>
          <button class="dp-btn navy" data-win>Win ${esc(alName(p))} back</button><button class="dp-lk" data-wait>Wait and keep voting</button></div>
        ${O.coins ? `<div class="dp-strip"><div><b>Overnight earnings</b><small>${O.votes} vote${O.votes === 1 ? '' : 's'}</small></div><span class="dp-add" data-add>+${O.coins} ${COIN} added</span></div>` : ''}</div>`;
      document.getElementById('shell').appendChild(d);
      const tm = d.querySelector('[data-tm]'), end = (p.heldAt || Date.now()) + RH_MS;
      const tick = () => { const ms = Math.max(0, end - Date.now()), h = Math.floor(ms / 36e5), m = Math.floor(ms % 36e5 / 6e4), s2 = Math.floor(ms % 6e4 / 1e3); tm.textContent = [h, m, s2].map(x => String(x).padStart(2, '0')).join(':'); };
      tick(); TICK = setInterval(tick, 1000);
      setTimeout(() => fly(O.coins, d.querySelector('[data-add]')), 700);
      d.querySelector('[data-win]').onclick = () => { close(d); setTimeout(() => { try { stealSheet({ back: p.id }); } catch (e) {} }, 280); };
      d.querySelector('[data-wait]').onclick = () => close(d);
    } else { const top = O.list.slice(0, 3), lead = top[0], fan = [top[1], lead, top[2]].filter(Boolean);
      d.innerHTML = `<div class="dp-in"><h2 class="dp-h">While you<br>were away</h2>
        <div class="dp-fan n${fan.length}">${fan.map(x => `<span class="${x === lead ? 'lead' : ''}"><img src="${x.p.src}" alt=""></span>`).join('')}</div>
        <div class="dp-rib">${pn(lead.p)} led with ${lead.v} vote${lead.v === 1 ? '' : 's'}</div>
        <div class="dp-card"><div class="dp-tot"><div><b>${O.votes}</b><small>votes</small></div><i></i><div><b>${COIN}${O.coins}</b><small>coins</small></div></div>
          <div class="dp-rows">${O.list.slice(0, 4).map(x => `<div class="dp-r"><img src="${x.p.src}" alt=""><span><b>${esc(alName(x.p))}</b><small>${x.v} vote${x.v === 1 ? '' : 's'} × ${per(x.p)}</small></span><em>${COIN}+${x.c}</em></div>`).join('')}</div>
          <button class="dp-btn gold" data-col>Collect ${O.coins} coins</button></div></div>`;
      document.getElementById('shell').appendChild(d);
      d.querySelector('[data-col]').onclick = e => { fly(O.coins, e.currentTarget); close(d); };
    }
    return true; }
  // called by the app's away loop; returns true while it owns the moment
  window.__dayPop = () => { if (!S || !S.user || document.getElementById('dp')) return !!document.getElementById('dp');
    if (S.dayPop === TODAY()) return false; if (!DB_LAST || dayOf(DB_LAST) === TODAY()) { S.dayPop = TODAY(); save(); return false; }
    if (S.fvStage && S.fvStage !== 'done' && !S.fvLive) return false; if (document.getElementById('fv')) return false;
    const at = $('#panes'); if (!at || at.dataset.at !== 'judge' || $('#coach').classList.contains('on') || $('#sheet').classList.contains('on') || $('#flow').classList.contains('on')) return false;
    S.dayPop = TODAY(); if (S.awayNews) S.awayNews.shown = 1; save();
    const hrs = Math.min(12, Math.max(1, (Date.now() - DB_LAST) / 36e5)), held = (S.photos || []).find(p => p.heldBy && p.s);
    return show(held, hrs); };
  window.__dayTest = raided => { const old = document.getElementById('dp'); if (old) old.remove();
    if (raided && !(S.photos || []).some(p => p.heldBy)) { const ok = earners().sort((a, b) => b.s.total - a.s.total), tp = ok.find(p => p.s.total < RH_SAFE) || ok[0]; if (tp) { tp.heldBy = 'maya'; tp.heldAt = Date.now() - RH_MS + 2.24 * 36e5; save(); } }
    const held = (S.photos || []).find(p => p.heldBy && p.s); return show(raided ? held : null, 9); };
  // demo link: open straight into the pop (window.__DAY_DEMO = 'raided' or 'away', set in a demo copy's <head>)
  if (window.__DAY_DEMO) { try { if (!(S.photos || []).some(p => p.s)) { for (let i = 0; i < 3; i++) { const x = SEED[i % SEED.length]; S.photos.push({ id: uid(), src: x.src, orig: x.src, cat: 'pets', at: Date.now() + i, s: { total: [65, 75, 85][i], light: 75, comp: 75, colour: 75, subject: 75, tech: 75 }, start: 70, enh: 0, nmAsk: 1 }); } }
      S.dayPop = TODAY(); save(); } catch (e) {}
    const go1 = () => { if (!document.getElementById('panes') || $('#panes').dataset.at !== 'judge') { try { go('judge'); } catch (e) {} }
      if (document.getElementById('fv') || $('#coach').classList.contains('on')) { setTimeout(go1, 500); return; } window.__dayTest(window.__DAY_DEMO === 'raided'); };
    setTimeout(go1, 1800); }
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]

CSS = '''
/* first login of the day */
#dp{position:absolute;left:0;right:0;z-index:60;overflow:hidden auto;background:var(--dpbg,#CFE2F2) center/cover no-repeat;animation:dpIn .32s ease-out both;font-family:"Nunito Sans",sans-serif;color:#1E2F55}
#dp::before{content:"";position:absolute;inset:0;background:linear-gradient(rgba(255,255,255,.18),rgba(255,255,255,.05) 40%,rgba(251,243,226,.55));pointer-events:none}
#dp.out{animation:dpOut .26s ease-in both}
@keyframes dpIn{from{opacity:0;transform:translateY(16px)}}@keyframes dpOut{to{opacity:0;transform:translateY(12px)}}
#dp .dp-in{position:relative;min-height:100%;display:flex;flex-direction:column;align-items:center;padding:14px 16px 16px;box-sizing:border-box}
#dp .dp-h{margin:4px 0 12px;font:900 2.35rem/1.02 Fraunces,serif;text-align:center;color:#1E2F55;text-shadow:0 0 2px #fff,0 0 14px rgba(255,255,255,.95),0 3px 0 rgba(255,255,255,.9)}
#dp .dp-pn{font-style:italic;font-weight:900;color:#8E2530}#dp .dp-pl{color:#2D4E86}
html body #dp .dp-btn{display:flex;align-items:center;justify-content:center;width:100%;min-height:58px;margin:4px 0 0;border:0;border-radius:20px;font:900 1.3rem "Nunito Sans",sans-serif;cursor:pointer}
html body #dp .dp-btn.gold{background:linear-gradient(#FFE58A,#F0BC45);box-shadow:inset 0 0 0 2px #D9A02A,0 5px 0 #C0861E;color:#3A2600}
html body #dp .dp-btn.navy{background:#2D4E86;box-shadow:0 5px 0 #1E3A6E;color:#fff}
html body #dp .dp-lk{display:block;margin:10px auto 0;border:0;background:none;padding:4px;font:900 1rem "Nunito Sans",sans-serif;color:#2D5BB8;text-decoration:underline;cursor:pointer}
#dp .dp-card{width:100%;box-sizing:border-box;padding:14px 14px 16px;border-radius:24px;background:#FFFCF2;box-shadow:inset 0 0 0 3px #F2C94C,0 6px 0 #C89A3A,0 16px 26px -14px rgba(0,0,0,.45)}
/* raided */
#dp .dp-cap{position:relative;width:200px;height:196px;margin:0 0 26px;padding:9px;box-sizing:border-box;border-radius:26px;background:linear-gradient(150deg,#9C6BE0,#5E33A8);box-shadow:0 0 0 3px #fff,0 12px 24px -10px rgba(60,20,110,.6);transform:rotate(-3deg)}
#dp .dp-cap img{width:100%;height:100%;object-fit:cover;border-radius:18px;display:block}
#dp .dp-lock{position:absolute;right:-18px;bottom:6px;width:62px;height:62px;filter:drop-shadow(0 4px 4px rgba(0,0,0,.3))}#dp .dp-lock svg{width:100%;height:100%}
#dp .dp-cap em{position:absolute;left:50%;bottom:-17px;transform:translateX(-50%);padding:5px 16px;border-radius:14px;background:linear-gradient(#8A5AD6,#5E33A8);box-shadow:0 0 0 2px #fff;color:#fff;font:900 1.1rem Fraunces,serif;font-style:normal;white-space:nowrap}
#dp .dp-tm{display:flex;align-items:center;justify-content:center;gap:8px;padding:9px 12px;border-radius:99px;background:linear-gradient(#7E4FCB,#5A2FA0);color:#fff;font-weight:900;font-size:1rem}
#dp .dp-tm b{font:900 1.35rem Fraunces,serif;letter-spacing:.02em;font-variant-numeric:tabular-nums}
#dp .dp-tx{margin:12px 4px 12px;text-align:center;font-weight:800;font-size:1rem;line-height:1.3}
#dp .dp-strip{display:flex;align-items:center;justify-content:space-between;gap:10px;width:100%;box-sizing:border-box;margin-top:14px;padding:12px 14px;border-radius:20px;background:#FFFCF2;box-shadow:inset 0 0 0 3px #F2C94C,0 5px 0 #C89A3A}
#dp .dp-strip b{display:block;font:900 1.1rem Fraunces,serif}#dp .dp-strip small{font-weight:800;color:#2D4E86}
#dp .dp-add{display:inline-flex;align-items:center;gap:5px;padding:8px 12px;border-radius:14px;background:#FFF1C2;font-weight:900;font-size:1rem;color:#3A2600;white-space:nowrap}
/* while you were away */
#dp .dp-fan{position:relative;display:flex;justify-content:center;align-items:flex-end;height:150px;width:100%;margin:-2px 0 0}
#dp .dp-fan span{display:block;width:120px;height:108px;padding:5px;border-radius:16px;background:#fff;box-shadow:0 10px 18px -10px rgba(0,0,0,.5);margin:0 -16px 16px}
#dp .dp-fan span:first-child{transform:rotate(-9deg)}#dp .dp-fan span:last-child{transform:rotate(9deg)}
#dp .dp-fan span.lead{position:relative;z-index:1;width:150px;height:142px;margin-bottom:0;padding:6px;background:linear-gradient(#FFE58A,#E0A82E);transform:none}
#dp .dp-fan img{width:100%;height:100%;object-fit:cover;border-radius:11px;display:block}
#dp .dp-rib{position:relative;z-index:2;margin:-14px 0 10px;padding:8px 22px;border-radius:12px;background:linear-gradient(#3C64A8,#22447F);box-shadow:0 0 0 2px #fff,0 6px 12px -6px rgba(0,0,0,.5);color:#fff;font:900 1.2rem Fraunces,serif;white-space:nowrap}
#dp .dp-rib .dp-pn{color:#FFE58A}
#dp .dp-tot{display:flex;align-items:center;justify-content:space-around;padding:8px 10px;border-radius:18px;background:linear-gradient(#3C64A8,#22447F);color:#fff;text-align:center}
#dp .dp-tot b{display:flex;align-items:center;justify-content:center;gap:6px;font:900 1.7rem/1 Fraunces,serif}#dp .dp-tot small{font-weight:800;font-size:.9rem}#dp .dp-tot i{width:1.5px;height:38px;background:rgba(255,255,255,.4)}
html body #dp .dp-tot .gm-coin{width:24px!important;height:24px!important;opacity:1!important;filter:none!important;background:radial-gradient(circle at 35% 30%,#FFE9A0,#F4BE36 55%,#D08C12)!important;box-shadow:inset 0 0 0 1.5px #E8A825,0 0 0 1.5px #fff!important}
#dp .dp-rows{margin:6px 0 8px}
#dp .dp-r{display:flex;align-items:center;gap:12px;padding:7px 2px;border-bottom:1.5px solid #EFE4CC}#dp .dp-r:last-child{border-bottom:0}
#dp .dp-r img{width:52px;height:44px;object-fit:cover;border-radius:10px;box-shadow:0 0 0 2px #fff,0 3px 6px -3px rgba(0,0,0,.4)}
#dp .dp-r span{flex:1;min-width:0}#dp .dp-r b{display:block;font:italic 900 1.05rem "Nunito Sans",sans-serif;color:#8E2530}#dp .dp-r small{font-weight:800;color:#2D4E86}
#dp .dp-r em{display:flex;align-items:center;gap:6px;font-style:normal;font:900 1.25rem "Nunito Sans",sans-serif;color:#1E2F55}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('dayback ok')
