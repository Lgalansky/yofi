# Skill preview: the Rivals concept (user's four screens, Dec 14), with the agreed fixes.
#  - Gallery gets three tabs at the top: My photos (the gallery map), Rivals, History.
#  - Rivals: when one of your photos is held, a hero card "<Rival> raided <Photo>!" (photo with a gold lock + rival
#    avatar), "You 1-2 Maya", a live "Free return in" timer, a navy "Win <Photo> back" (the free win-back battle)
#    and a "Raid <Rival>'s gallery" link (two actions). Below it, every rival with the running score and a short line
#    (Has Milo / You lead / They lead / Tied / New rival).
#  - Tapping a rival opens "Raid <Rival>": their four photos with level, coins per vote and "Your chance N%" (harder
#    photos pay more per vote). Elite (90+) photos are protected. Tapping a photo opens the existing raid battle.
#  - History: every raid, win back and free return, newest first, with the score after it.
#  - One set of words and times: raid / win back; a photo you win earns for you for 4 hours; your own raided photo
#    comes back free after 24 hours (was 48). The Vote banner's "Buy back" (1,000 coins) becomes a navy "Win back".
#  - The daily raided pop's "Win <Photo> back" now opens the Rivals tab.
#  - Scores and history are kept in S.rv / S.rvLog; a demo history is seeded the first time (simulated).
# Usage: python3 build-skill/rivals.py in.html out.html   (preview: after dayback.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)

R("const RH_MS = 48 * 36e5", "const RH_MS = 24 * 36e5")
R("go: 'Buy back', gc: '', act: () => { try { window.__bbBuy(held.id); } catch (e) {} } };",
  "go: 'Win back', gc: 'navy', act: () => { try { window.__rvOpen('rivals'); } catch (e) {} } };")
# daily pop: Win back goes to the Rivals tab
R("d.querySelector('[data-win]').onclick = () => { close(d); setTimeout(() => { try { stealSheet({ back: p.id }); } catch (e) {} }, 280); };",
  "d.querySelector('[data-win]').onclick = () => { close(d); setTimeout(() => { try { window.__rvOpen('rivals'); } catch (e) {} }, 280); };")

# one set of hold times in every message: a photo you win is yours for 4 hours, your raided photo comes home in 24
s = s.replace("<b>📸 ${esc(them.nm)} is yours for 48 hours</b>", "<b>${them.back ? `📸 ${esc(them.nm)} is back for good` : `📸 ${esc(them.nm)} is yours for 4 hours`}</b>")
for a_, b_ in [("until: Date.now() + RH_MS", "until: Date.now() + 4 * 36e5"), ("YOURS FOR 48 HOURS", "YOURS FOR 4 HOURS"), ("yours for 48 hours", "yours for 4 hours"),
               ("earns for you for 48 hours", "earns for you for 4 hours"), ("📸 48h", "📸 4h"), ("come home in 48h", "come home in 24h"), ("’s 48 hours are up", "’s 24 hours are up"),
               ("// ---- raids hold a photo for 48 hours ----", "// ---- raids hold a photo for 24 hours ----")]:
    s = s.replace(a_, b_)

JS = r'''
// ---- rivals ----
(() => {
  const WIN_MS = 4 * 36e5, RV = { tab: 'photos', h: null };
  const AV = { maya: ['#9C6BE0', '#5E33A8'], emma: ['#F28DB2', '#C2457A'], leo: ['#4FC1C6', '#1F7F8A'], zara: ['#F6A15A', '#C8611E'] };
  const av = (h, big) => { const c = AV[h] || ['#6E8FC7', '#2D4E86']; return `<span class="rv-av${big ? ' big' : ''}" style="background:linear-gradient(150deg,${c[0]},${c[1]})">${esc(rvName(h).charAt(0))}</span>`; };
  const COIN = '<i class="gm-coin" aria-hidden="true"></i>';
  const LVL = v => v >= 90 ? 'Elite' : v >= 80 ? 'Diamond' : v >= 70 ? 'Gold' : 'Silver';
  const ago = t => { const m = Math.max(1, Math.round((Date.now() - t) / 6e4)); return m < 60 ? `${m}m ago` : m < 1440 ? `${Math.round(m / 60)}h ago` : `${Math.round(m / 1440)}d ago`; };
  const pn = nm => `<i class="rv-pn">${esc(nm)}</i>`, pl = h => `<b class="rv-pl">${esc(rvName(h))}</b>`;
  function sc(h) { S.rv = S.rv || {}; return S.rv[h] = S.rv[h] || { me: 0, them: 0 }; }
  function log(h, k, nm, meWin) { const r = sc(h); if (meWin === true) r.me++; else if (meWin === false) r.them++; S.rvLog = [{ t: Date.now(), h, k, nm, me: r.me, them: r.them }].concat(S.rvLog || []).slice(0, 40); save(); }
  function seed() { if (S.rvLog) return; const H = 36e5, now = Date.now();
    S.rv = { maya: { me: 1, them: 1 }, leo: { me: 3, them: 1 }, emma: { me: 2, them: 2 }, zara: { me: 0, them: 0 } };
    S.rvLog = [{ t: now - 26 * H, h: 'leo', k: 'raidWon', nm: 'Sunny', me: 3, them: 1 }, { t: now - 30 * H, h: 'emma', k: 'raidLost', nm: 'Poppy', me: 2, them: 2 }, { t: now - 50 * H, h: 'maya', k: 'raidWon', nm: 'Biscuit', me: 1, them: 1 }];
    const held = (S.photos || []).find(p => p.heldBy); if (held) log(held.heldBy, 'raidedMe', alName(held), false); else save(); }
  // watch your photos: one taken by a rival, or back for free after 24 hours
  let HELD = null;
  function watch() { if (!S || !S.user) return; seed(); const now = (S.photos || []).filter(p => p.heldBy).map(p => p.id + ':' + p.heldBy);
    if (HELD) { now.filter(x => !HELD.includes(x)).forEach(x => { const [id, h] = x.split(':'), p = S.photos.find(q => q.id === id); if (p && !(S.rvLog || []).some(l => l.k === 'raidedMe' && l.pid === id && Date.now() - l.t < 6e4)) { log(h, 'raidedMe', alName(p), false); S.rvLog[0].pid = id; save(); } });
      HELD.filter(x => !now.includes(x)).forEach(x => { const [id, h] = x.split(':'), p = S.photos.find(q => q.id === id); if (p && !(S.rvLog || []).some(l => l.k === 'wonBack' && l.pid === id && Date.now() - l.t < 6e4)) log(h, 'freeBack', alName(p)); }); }
    HELD = now; }
  setInterval(() => { try { watch(); } catch (e) {} }, 1500);
  // raid results keep score; a photo you win earns for you for 4 hours
  const _sd = stealDone;
  stealDone = function (me, them, back, won) { const r = _sd.apply(this, arguments);
    try { if (back) { if (won) { log(them.h, 'wonBack', them.nm, true); S.rvLog[0].pid = back.id; } else log(them.h, 'backLost', them.nm, false); }
      else { log(them.h, won ? 'raidWon' : 'raidLost', them.nm, !!won); if (won) { const c = S.photos.filter(p => p.card && p.src === them.src).pop(); if (c) { c.card.until = Date.now() + WIN_MS; save(); } } }
      HELD = (S.photos || []).filter(p => p.heldBy).map(p => p.id + ':' + p.heldBy); } catch (e) {}
    return r; };
  const _rdn = raidDone;
  raidDone = function (el, me, them, rv, won) { const r = _rdn.apply(this, arguments);
    try { if (them.back) { if (won) { log(them.h, 'wonBack', them.nm, true); S.rvLog[0].pid = them.back.id; } else log(them.h, 'backLost', them.nm, false); }
      else if (them.rvT) { log(them.h, won ? 'raidWon' : 'raidLost', them.nm, !!won); if (won) { const c = S.photos.filter(p => p.card && p.src === them.src).pop(); if (c) { c.card.until = Date.now() + WIN_MS; save(); } } }
      HELD = (S.photos || []).filter(p => p.heldBy).map(p => p.id + ':' + p.heldBy); } catch (e) {}
    return r; };
  // the reveal shows their score today: within 8 points of the listed score
  const SPREAD = 8;
  function raid(t, me0) { if (!left()) { toast('No raids left today · back tomorrow'); return; } const me = me0 || best(); if (!me) { toast('Add a photo first'); return; }
    stlDay().n++; save(); const roll = Math.max(40, Math.min(99, t.sc + Math.floor(Math.random() * (2 * SPREAD + 1)) - SPREAD));
    const rv = RIVALS.find(r => r.h === t.h) || { h: t.h, n: rvName(t.h) }, el = raidShell(); raidFight(el, me, { src: t.src, sc: roll, nm: t.nm, cat: t.cat, h: t.h, key: t.key, rvT: 1 }, rv); }
  // a rival's four photos
  function photosOf(h) { const mine = new Set(S.photos.flatMap(x => [x.src, x.orig, x.seedSrc])), pool = SEED.filter(x => x.src && !mine.has(x.src)); if (!pool.length) return [];
    const base = [64, 74, 84, 91], out = [], used = new Set(); let k = hsh(h);
    for (let i = 0; i < 4 && used.size < pool.length; i++) { let x; do { x = pool[k++ % pool.length]; } while (used.has(x.id)); used.add(x.id);
      out.push({ key: h + ':' + x.id, src: x.src, nm: x.title || 'Photo', cat: x.cat, sc: base[i] + hsh(h + i) % 5, h }); }
    return out; }
  const best = () => (S.photos || []).filter(p => p.s && !p.card && !p.heldBy).sort((a, b) => b.s.total - a.s.total)[0];
  const chance = (t, m0) => { const m = m0 || best(), v = m ? m.s.total : 60, n = Math.max(0, Math.min(2 * SPREAD + 1, v - (t.sc - SPREAD) + 1)); return Math.max(5, Math.min(95, Math.round(100 * n / (2 * SPREAD + 1)))); };
  const left = () => { try { return stlLeft(); } catch (e) { return 0; } };
  const pill = h => { const r = sc(h); return `<span class="rv-sc">${r.me}–${r.them}</span>`; };
  const line = h => { const held = (S.photos || []).find(p => p.heldBy === h), r = sc(h);
    return held ? `Has ${pn(alName(held))}` : !r.me && !r.them ? 'New rival' : r.me > r.them ? 'You lead' : r.me < r.them ? 'They lead' : 'Tied'; };
  const order = () => RIVALS.map(r => r.h).sort((a, b) => (+!!(S.photos || []).find(p => p.heldBy === b) - +!!(S.photos || []).find(p => p.heldBy === a)));
  function tabs() { return `<div class="rv-tabs">${[['photos', 'My photos'], ['rivals', 'Rivals'], ['history', 'History']].map(([k, t]) => `<button class="${RV.tab === k || (k === 'rivals' && (RV.tab === 'target' || RV.tab === 'pick')) ? 'on' : ''}" data-rvt="${k}">${t}</button>`).join('')}</div>`; }
  function rivalsView() { const held = (S.photos || []).find(p => p.heldBy && p.s), n = left();
    const hero = held ? `<div class="rv-hero"><h2 class="rv-h">${pl(held.heldBy)} raided ${pn(alName(held))}!</h2>
        <div class="rv-duo"><span class="rv-ph"><img src="${held.src}" alt=""><i class="rv-lock" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M7.5 10.5V8a4.5 4.5 0 0 1 9 0v2.5" fill="none" stroke="#7A4E00" stroke-width="2.4"/><rect x="5" y="10" width="14" height="10.5" rx="3" fill="none" stroke="#7A4E00" stroke-width="2.2"/><circle cx="12" cy="15" r="1.6" fill="#7A4E00"/></svg></i></span>${av(held.heldBy, 1)}</div>
        <div class="rv-card"><div class="rv-vs">You <b>${sc(held.heldBy).me}–${sc(held.heldBy).them}</b> ${esc(rvName(held.heldBy))}</div>
          <div class="rv-tm">Free return in <b data-rvtm="${(held.heldAt || Date.now()) + RH_MS}">--:--:--</b></div>
          <button class="rv-btn navy" data-back="${held.id}">Win ${esc(alName(held))} back</button>
          <button class="rv-lk" data-raid="${held.heldBy}">Raid ${esc(rvName(held.heldBy))}’s gallery</button></div></div>` :
      `<h2 class="rv-h top">Your rivals</h2><p class="rv-sub">${n ? `${n} raid${n === 1 ? '' : 's'} ready today` : 'No raids left today · back tomorrow'} · your score first</p>`;
    return `${hero}${held ? `<h3 class="rv-h3">Your rivals <small>${n} raid${n === 1 ? '' : 's'} ready</small></h3>` : ''}<div class="rv-list">${order().map(h => `<button class="rv-row${(S.photos || []).some(p => p.heldBy === h) ? ' has' : ''}" data-rv="${h}">${av(h)}<span class="rv-nm"><b>${esc(rvName(h))}</b><small>${line(h)}</small></span>${pill(h)}</button>`).join('')}</div>`; }
  function targetView(h) { const list = photosOf(h), taken = S.stlTaken || [];
    return `<button class="rv-backlk" data-rvt="rivals">‹ Rivals</button><h2 class="rv-h top">Raid ${esc(rvName(h))}</h2><div class="rv-vs solo">${av(h)} You <b>${sc(h).me}–${sc(h).them}</b> ${esc(rvName(h))}</div>
      <div class="rv-list">${list.map(t => { const safe = t.sc >= 90, mine = taken.includes(t.key);
        return `<button class="rv-t${safe ? ' safe' : ''}" ${safe || mine ? 'disabled' : `data-tk="${t.key}"`}><img src="${t.src}" alt=""><span class="rv-tm2"><b>${esc(t.nm)}</b><em class="gm-lv ${LVL(t.sc).toLowerCase()}">${LVL(t.sc)} ${t.sc}</em><small>${COIN} ${cardRate(t.sc)} coin${cardRate(t.sc) > 1 ? 's' : ''} per vote</small></span>
          ${safe ? '<span class="rv-ch safe"><svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true"><path d="M12 2.5 4.5 5.5v6c0 4.6 3.2 8.4 7.5 10 4.3-1.6 7.5-5.4 7.5-10v-6z" fill="none" stroke="#2D4E86" stroke-width="2"/><path d="m8.5 12 2.5 2.5 4.5-5" fill="none" stroke="#2D4E86" stroke-width="2.2" stroke-linecap="round"/></svg><small>Protected</small></span>' : mine ? '<span class="rv-ch"><small>Yours now</small></span>' : `<span class="rv-ch"><b>${chance(t)}%</b><small>Best chance</small></span>`}</button>`; }).join('')}</div>
      <p class="rv-note">Beat their score on the day to win. Harder photos pay more per vote, and a photo you win earns for you for 4 hours.</p>`; }
  const mineFor = t => (S.photos || []).filter(p => p.s && !p.card && !p.heldBy).sort((a, b) => (+(b.cat === t.cat) - +(a.cat === t.cat)) || b.s.total - a.s.total).slice(0, 4);
  function pickView(h) { const t = photosOf(h).find(x => x.key === RV.t); if (!t) { RV.tab = 'target'; return targetView(h); }
    const list = mineFor(t); if (!list.length) return `<button class="rv-backlk" data-rv="${h}">‹ Raid ${esc(rvName(h))}</button><p class="rv-sub">Add a photo to raid with.</p>`;
    const me = list.find(p => p.id === RV.me) || list.slice().sort((a, b) => chance(t, b) - chance(t, a))[0]; RV.me = me.id; const n = left();
    return `<button class="rv-backlk" data-rv="${h}">‹ Raid ${esc(rvName(h))}</button><h2 class="rv-h top sm">Pick your photo</h2><div class="rv-vs solo">${av(h)} You <b>${sc(h).me}–${sc(h).them}</b> ${esc(rvName(h))}</div>
      <div class="rv-pair"><span class="rv-pp me"><img src="${me.src}" alt=""><em>${esc(alName(me))}</em></span><span class="rv-x">VS</span><span class="rv-pp them"><img src="${t.src}" alt=""><em>${esc(t.nm)}</em></span></div>
      <div class="rv-card pk"><p class="rv-pkh">Your photos · your chance</p><div class="rv-mine">${list.map(p => `<button class="rv-m${p.id === me.id ? ' on' : ''}" data-me="${p.id}"><img src="${p.src}" alt=""><b>${esc(alName(p))}</b><small>${chance(t, p)}%</small></button>`).join('')}</div>
        <p class="rv-pz">Win ${pn(t.nm)} for 4h · ${COIN} ${cardRate(t.sc)} per vote</p>
        <button class="rv-btn navy" data-start ${n ? '' : 'disabled'}>${n ? 'Start raid' : 'No raids left today'}</button></div>
      <p class="rv-note">Uses 1 of ${n} raid${n === 1 ? '' : 's'} left today · votes are simulated</p>`; }
  const KIND = { raidedMe: l => `${pl(l.h)} raided ${pn(l.nm)}`, wonBack: l => `You won ${pn(l.nm)} back`, backLost: l => `${pl(l.h)} kept ${pn(l.nm)}`, freeBack: l => `${pn(l.nm)} came back for free`, raidWon: l => `You raided ${pn(l.nm)}`, raidLost: l => `Your raid on ${pn(l.nm)} failed` };
  function historyView() { const L = S.rvLog || [];
    return `<h2 class="rv-h top">History</h2><p class="rv-sub">Your score shown first</p><div class="rv-list">${L.length ? L.map(l => `<div class="rv-row hist">${av(l.h)}<span class="rv-nm"><b>${(KIND[l.k] || (() => ''))(l)}</b><small>${esc(rvName(l.h))} · ${ago(l.t)}</small></span><span class="rv-sc">${l.me}–${l.them}</span></div>`).join('') : '<p class="rv-sub">No raids yet.</p>'}</div>
      <button class="rv-lk" data-rvt="rivals">See rivals</button>`; }
  let TM = null;
  function tick() { document.querySelectorAll('[data-rvtm]').forEach(e => { const ms = Math.max(0, +e.dataset.rvtm - Date.now()), h = Math.floor(ms / 36e5), m = Math.floor(ms % 36e5 / 6e4), s2 = Math.floor(ms % 6e4 / 1e3); e.textContent = [h, m, s2].map(x => String(x).padStart(2, '0')).join(':'); }); }
  function bind(g) { g.querySelectorAll('[data-rvt]').forEach(b => b.onclick = () => { RV.tab = b.dataset.rvt; renderGalleries(); g.scrollTop = 0; });
    g.querySelectorAll('[data-rv],[data-raid]').forEach(b => b.onclick = () => { RV.tab = 'target'; RV.h = b.dataset.rv || b.dataset.raid; renderGalleries(); g.scrollTop = 0; });
    g.querySelectorAll('[data-back]').forEach(b => b.onclick = () => { const p = S.photos.find(x => x.id === b.dataset.back && x.heldBy); if (p) try { raidBack(p); } catch (e) {} });
    g.querySelectorAll('[data-tk]').forEach(b => b.onclick = () => { if (!left()) { toast('No raids left today · back tomorrow'); return; } const t = photosOf(RV.h).find(x => x.key === b.dataset.tk); if (t) { RV.tab = 'pick'; RV.t = t.key; RV.me = null; renderGalleries(); g.scrollTop = 0; } });
    g.querySelectorAll('[data-me]').forEach(b => b.onclick = () => { RV.me = b.dataset.me; renderGalleries(); });
    g.querySelectorAll('[data-start]').forEach(b => b.onclick = () => { const t = photosOf(RV.h).find(x => x.key === RV.t), me = S.photos.find(x => x.id === RV.me); if (t && me) { RV.tab = 'target'; raid(t, me); setTimeout(() => { try { renderGalleries(); } catch (e) {} }, 300); } });
    clearInterval(TM); tick(); TM = setInterval(tick, 1000); }
  const _rg = renderGalleries;
  renderGalleries = function () { seed(); const g = $('#studio');
    if (RV.tab === 'photos') { const r = _rg.apply(this, arguments); const m = g.querySelector('.gm:not(.gm-d)'); if (m && !m.querySelector('.rv-tabs')) { m.insertAdjacentHTML('afterbegin', tabs()); bind(g); } return r; }
    WALL = false; g.innerHTML = `<div class="gm rv">${tabs()}${RV.tab === 'history' ? historyView() : RV.tab === 'pick' && RV.h ? pickView(RV.h) : RV.tab === 'target' && RV.h ? targetView(RV.h) : rivalsView()}</div>`; bind(g); };
  window.__rvOpen = tab => { RV.tab = tab || 'rivals'; AL_OPEN = null; TU_GAL = true; save(); go('studio'); try { renderGalleries(); } catch (e) {} };
  // leaving the Gallery resets it to My photos
  setInterval(() => { try { const at = $('#panes').dataset.at; if (at !== 'studio' && RV.tab !== 'photos') RV.tab = 'photos'; } catch (e) {} }, 700);
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]

CSS = '''
/* rivals */
html body .rv-tabs{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;margin:0 0 14px;padding:4px;border-radius:99px;background:linear-gradient(#2F5294,#1E3A6E);box-shadow:0 0 0 2px #F2C94C,0 5px 0 #C89A3A}
html body .rv-tabs button{min-height:42px;border:0;border-radius:99px;background:none;color:#fff;font:900 1rem "Nunito Sans",sans-serif;cursor:pointer}
html body .rv-tabs button.on{background:linear-gradient(#FFE58A,#F0BC45);color:#1E2F55;box-shadow:inset 0 0 0 1.5px #D9A02A}
html body .gm.rv{text-align:center}
html body .rv-h{text-align:center!important;margin:0 0 4px;font:900 2.1rem/1.05 Fraunces,serif;color:#1E2F55}html body .rv-h.top{margin-top:4px}
html body .rv-pn{font-style:italic;font-weight:900;color:#8E2530}html body .rv-pl{color:#2D4E86}
html body .rv-sub{margin:0 0 14px;font-weight:800;color:#2D4E86}
html body .rv-h3{display:flex;align-items:baseline;justify-content:space-between;margin:18px 4px 8px;font:900 1.25rem Fraunces,serif;color:#1E2F55;text-align:left}html body .rv-h3 small{font:800 .85rem "Nunito Sans",sans-serif;color:#2D4E86}
html body .rv-av{flex:0 0 auto;display:grid;place-items:center;width:52px;height:52px;border-radius:50%;box-shadow:0 0 0 3px #F2C94C,0 0 0 5px #fff;color:#fff;font:900 1.5rem Fraunces,serif}
html body .rv-av.big{width:118px;height:118px;font-size:3.4rem;margin-left:-26px;position:relative;z-index:1;box-shadow:0 0 0 5px #F2C94C,0 0 0 8px #fff,0 12px 22px -10px rgba(0,0,0,.5)}
html body .rv-duo{display:flex;align-items:center;justify-content:center;margin:8px 0 -6px}
html body .rv-ph{position:relative;display:block;width:168px;height:150px;padding:7px;border-radius:22px;background:linear-gradient(150deg,#9C6BE0,#5E33A8);box-shadow:0 0 0 3px #fff,0 10px 20px -10px rgba(60,20,110,.6);transform:rotate(-4deg)}
html body .rv-ph img{width:100%;height:100%;object-fit:cover;border-radius:16px;display:block}
html body .rv-lock{position:absolute;left:-12px;bottom:-12px;display:grid;place-items:center;width:50px;height:50px;border-radius:50%;background:linear-gradient(#FFE58A,#E0A82E);box-shadow:0 0 0 3px #fff}html body .rv-lock svg{width:28px;height:28px}
html body .rv-card{margin-top:18px;padding:0 14px 14px;border-radius:24px;background:#FFFCF2;box-shadow:inset 0 0 0 3px #F2C94C,0 6px 0 #C89A3A}
html body .rv-vs{display:inline-flex;align-items:center;gap:12px;margin:-16px auto 12px;padding:8px 26px;border-radius:16px;background:linear-gradient(#3C64A8,#22447F);box-shadow:0 0 0 2px #F2C94C;color:#fff;font:900 1.15rem "Nunito Sans",sans-serif}
html body .rv-vs b{font:900 1.7rem/1 Fraunces,serif;color:#FFE58A}html body .rv-vs.solo{margin:6px auto 16px;padding:6px 20px 6px 6px}html body .rv-vs.solo .rv-av{width:40px;height:40px;font-size:1.2rem;box-shadow:0 0 0 2px #F2C94C}
html body .rv-tm{display:flex;align-items:center;justify-content:center;gap:10px;padding:10px;border-radius:16px;background:#EFE8FB;color:#4A2A86;font-weight:900}html body .rv-tm b{font:900 1.5rem Fraunces,serif;font-variant-numeric:tabular-nums}
html body .rv-btn{display:flex;align-items:center;justify-content:center;width:100%;min-height:56px;margin:12px 0 0;border:0;border-radius:18px;font:900 1.25rem "Nunito Sans",sans-serif;cursor:pointer}
html body .rv-btn.navy{background:#2D4E86;box-shadow:0 5px 0 #1E3A6E;color:#fff}
html body .rv-lk,html body .rv-backlk{display:block;margin:10px auto 0;border:0;background:none;padding:4px;font:900 1rem "Nunito Sans",sans-serif;color:#2D5BB8;text-decoration:underline;cursor:pointer}
html body .rv-backlk{margin:0 0 6px;text-decoration:none;text-align:left}
html body .rv-list{display:flex;flex-direction:column;gap:10px;text-align:left}
html body .rv-row,html body .rv-t{display:flex;align-items:center;gap:12px;width:100%;padding:12px;border:0;border-radius:20px;background:#FFFCF5;box-shadow:inset 0 0 0 2px #F2DFA6,0 5px 0 #DCC48A;text-align:left;cursor:pointer;font-family:"Nunito Sans",sans-serif;color:#1E2F55}
html body .rv-row.has{background:#F6F0FF;box-shadow:inset 0 0 0 2.5px #9C6BE0,0 5px 0 #6E45B5}
html body .rv-row.hist{cursor:default}
html body .rv-nm{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}html body .rv-nm b{font:900 1.15rem/1.15 Fraunces,serif;color:#1E2F55}html body .rv-nm small{font-weight:800;font-size:.9rem;color:#2D4E86}
html body .rv-row.hist .rv-nm b{font:900 1rem/1.2 "Nunito Sans",sans-serif}
html body .rv-sc{flex:0 0 auto;padding:6px 14px;border-radius:14px;background:linear-gradient(#3C64A8,#22447F);box-shadow:0 0 0 2px #F2C94C;color:#fff;font:900 1.25rem/1 Fraunces,serif}
html body .rv-row[data-rv]::after,html body .rv-t[data-tk]::after{content:"›";flex:0 0 auto;font:900 1.6rem/1 "Nunito Sans",sans-serif;color:#2D4E86}
html body .rv-go{flex:0 0 auto;background:none!important;box-shadow:none!important;width:auto!important;height:auto!important;font-style:normal;font-weight:900;font-size:1.5rem;color:#2D4E86}
html body .rv-t img{flex:0 0 72px;width:72px;height:72px;object-fit:cover;border-radius:14px;box-shadow:0 0 0 3px #fff,0 3px 8px -4px rgba(0,0,0,.4)}
html body .rv-tm2{flex:1;min-width:0;display:flex;flex-direction:column;align-items:flex-start;gap:3px}html body .rv-tm2 b{font:900 1.15rem Fraunces,serif;color:#1E2F55}html body .rv-tm2 small{display:flex;align-items:center;gap:4px;font-weight:800;font-size:.85rem;color:#2D4E86}html body .rv-tm2 .gm-coin{width:16px;height:16px}
html body .rv-tm2 .gm-lv{font-style:normal}
html body .rv-ch{flex:0 0 auto;display:flex;flex-direction:column;align-items:center;min-width:70px}html body .rv-ch b{font:900 1.5rem/1 Fraunces,serif;color:#1E2F55}html body .rv-ch small{font-weight:800;font-size:.75rem;color:#2D4E86}
html body .rv-t.safe{background:#EEF3FB;box-shadow:inset 0 0 0 2px #B9CBE8,0 5px 0 #9DB2D6;cursor:default}
html body .rv-t[disabled]{opacity:1}
html body .rv-h.sm{font-size:1.8rem;margin-bottom:2px}
html body .rv-pair{display:flex;align-items:center;justify-content:center;margin:2px 0 -4px}
html body .rv-pp{position:relative;display:block;width:124px;height:118px;padding:6px;border-radius:22px;box-shadow:0 0 0 3px #fff,0 10px 18px -10px rgba(0,0,0,.5)}
html body .rv-pp.me{background:linear-gradient(150deg,#5C86D0,#2D4E86);transform:rotate(-3deg)}html body .rv-pp.them{background:linear-gradient(150deg,#9C6BE0,#5E33A8);transform:rotate(3deg)}
html body .rv-pp img{width:100%;height:100%;object-fit:cover;border-radius:16px;display:block}
html body .rv-pp em{position:absolute;left:50%;bottom:-14px;transform:translateX(-50%);max-width:130px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;padding:4px 14px;border-radius:12px;background:inherit;box-shadow:0 0 0 2px #fff;color:#fff;font:900 1rem Fraunces,serif;font-style:normal}
html body .rv-x{position:relative;z-index:1;display:grid;place-items:center;width:52px;height:52px;margin:0 -14px;border-radius:50%;background:linear-gradient(#FFE58A,#E0A82E);box-shadow:0 0 0 3px #fff;color:#1E2F55;font:italic 900 1.2rem Fraunces,serif}
html body .rv-card.pk{margin-top:22px;padding-top:10px}html body .rv-pkh{margin:0 0 10px;font-weight:900;color:#1E2F55}
html body .rv-mine{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
html body .rv-m{display:flex;flex-direction:column;align-items:center;gap:2px;padding:6px 4px 8px;border:0;border-radius:16px;background:none;cursor:pointer;font-family:"Nunito Sans",sans-serif;color:#1E2F55;position:relative}
html body .rv-m img{width:100%;aspect-ratio:1.15;object-fit:cover;border-radius:12px;box-shadow:0 0 0 2px #fff,0 3px 6px -3px rgba(0,0,0,.4)}
html body .rv-m b{max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:900;font-size:.85rem}html body .rv-m small{font-weight:900;font-size:.95rem}
html body .rv-m.on{background:#FFF1C2;box-shadow:inset 0 0 0 3px #F2C94C}
html body .rv-m.on::after{content:"✓";position:absolute;right:-4px;top:-6px;width:24px;height:24px;border-radius:50%;display:grid;place-items:center;background:#2D4E86;box-shadow:0 0 0 2px #fff;color:#fff;font-weight:900;font-size:.85rem}
html body .rv-pz{display:flex;align-items:center;justify-content:center;gap:5px;flex-wrap:wrap;margin:12px 0 0;font-weight:800;color:#2D4E86}html body .rv-pz .gm-coin{width:17px;height:17px}
html body .rv-btn[disabled]{background:#B9C3D6;box-shadow:none}
html body .rv-note{margin:16px 0 0;padding:12px 14px;border-radius:18px;background:#FFFCF2;box-shadow:inset 0 0 0 2px #F2C94C;font-weight:800;color:#1E2F55;text-align:center}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('rivals ok')
