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
# photos are safe from raids at 90 (Elite), not 70
R("RH_SAFE = 70, BB_COST", "RH_SAFE = 90, BB_COST")
for a_, b_ in [("${t0 ? pay + ' coins per vote' : '<i class=\"rh-shi\"></i>can’t be raided'}", "${pay} coins per vote"),
               ("'Reach 70 · <i class=\"rh-shi\"></i>can’t be raided'", "'Reach 90 · <i class=\"rh-shi\"></i>can’t be raided'"),
               ("🥇 <b>Gold</b> · <i class=\"rh-shi\"></i>can’t be raided", "🥇 <b>Gold</b> · more coins a vote"),
               ("to <b>70</b> · <i class=\"rh-shi\"></i>can’t be raided", "to <b>90</b> · <i class=\"rh-shi\"></i>can’t be raided"),
               ("'70+ · can’t be raided'", "'90+ · can’t be raided'"), ("photos at 70+ can’t be raided", "photos at 90+ can’t be raided"),
               ("Your photos are all 70+, so they can’t be raided", "Your photos are all 90+, so they can’t be raided"), ("Get it to 70 and it can’t be raided", "Get it to 90 and it can’t be raided")]:
    s = s.replace(a_, b_)
R("go: 'Buy back', gc: '', act: () => { try { window.__bbBuy(held.id); } catch (e) {} } };",
  "go: 'Win back', gc: 'navy', act: () => { try { window.__rvOpen('rivals'); } catch (e) {} } };")
# daily pop: Win back goes to the Rivals tab
R("d.querySelector('[data-win]').onclick = () => { close(d); setTimeout(() => { try { stealSheet({ back: p.id }); } catch (e) {} }, 280); };",
  "d.querySelector('[data-win]').onclick = () => { close(d); setTimeout(() => { try { window.__rvBack(p.id); } catch (e) {} }, 280); };")

# one set of hold times in every message: a photo you win is yours for 4 hours, your raided photo comes home in 24
s = s.replace("<b>📸 ${esc(them.nm)} is yours for 48 hours</b>", "<b>${them.back ? `📸 ${esc(them.nm)} is back for good` : `📸 ${esc(them.nm)} is yours for 4 hours`}</b>")
for a_, b_ in [("until: Date.now() + RH_MS", "until: Date.now() + 4 * 36e5"), ("YOURS FOR 48 HOURS", "YOURS FOR 4 HOURS"), ("yours for 48 hours", "yours for 4 hours"),
               ("earns for you for 48 hours", "earns for you for 4 hours"), ("📸 48h", "📸 4h"), ("come home in 48h", "come home in 24h"), ("’s 48 hours are up", "’s 24 hours are up"),
               ("// ---- raids hold a photo for 48 hours ----", "// ---- raids hold a photo for 24 hours ----")]:
    s = s.replace(a_, b_)

# the concept's rivals and their illustrated avatars
R("const RIVALS = [{ h: 'emma', n: 'Emma' }, { h: 'maya', n: 'Maya' }, { h: 'leo', n: 'Leo' }, { h: 'zara', n: 'Zara' }];",
  "const RIVALS = [{ h: 'maya', n: 'Maya' }, { h: 'james', n: 'James' }, { h: 'sophie', n: 'Sophie' }, { h: 'david', n: 'David' }, { h: 'zoe', n: 'Zoe' }];")
import base64, os
_d = os.path.dirname(os.path.abspath(__file__))
BGJS = "window.__RVBG = ['data:image/png;base64,%s','data:image/png;base64,%s'];" % tuple(base64.b64encode(open(os.path.join(_d, 'art', f), 'rb').read()).decode() for f in ['bg_left.png', 'bg_right.png'])
AVJS = BGJS + 'window.__RVIMG = {' + ','.join("%s:'data:image/jpeg;base64,%s'" % (n, base64.b64encode(open(os.path.join(_d, 'art', 'av_%s.jpg' % n), 'rb').read()).decode()) for n in ['maya', 'james', 'sophie', 'david', 'zoe']) + '};'
# daily raided pop: the rival's avatar beside the photo and the running score
R('<em>${LVL(p.s.total)} · ${p.s.total}</em></div>', '<em>${LVL(p.s.total)} · ${p.s.total}</em>${window.__rvAv ? window.__rvAv(p.heldBy, 1) : \'\'}</div>')
R('<button class="dp-btn navy" data-win>Win ${esc(alName(p))} back</button>', '<button class="dp-btn navy" data-win>Win ${esc(alName(p))} back · Free</button>')
R('<div class="dp-card"><div class="dp-tm">', '<div class="dp-card">${window.__rvScore ? window.__rvScore(p.heldBy) : \'\'}<div class="dp-tm">')

# shields only go on photos a rival can raid (under 70): a shield on a 70+ photo was refunded at once, so
# "Shield Milo" kept re-opening the "New shield!" sheet
R("const shTarget = () => { const c = riskable().filter(p => !p.shield);", "const shTarget = () => { const c = riskable().filter(p => !p.shield && !(p.s && p.s.total >= RH_SAFE));")
R("const target = () => riskable().filter(p => !p.shield).sort(", "const target = () => riskable().filter(p => !p.shield && !(p.s && p.s.total >= RH_SAFE)).sort(")

JS = r'''
// ---- rivals ----
(() => {
  const WIN_MS = 4 * 36e5, RV = { tab: 'photos', h: null };
  const AV = { maya: ['#9C6BE0', '#5E33A8'], emma: ['#F28DB2', '#C2457A'], leo: ['#4FC1C6', '#1F7F8A'], zara: ['#F6A15A', '#C8611E'] };
  const av = (h, big) => { const im = (window.__RVIMG || {})[h]; if (im) return `<span class="rv-av img${big ? ' big' : ''}"><img src="${im}" alt=""></span>`; const c = AV[h] || ['#6E8FC7', '#2D4E86']; return `<span class="rv-av${big ? ' big' : ''}" style="background:linear-gradient(150deg,${c[0]},${c[1]})">${esc(rvName(h).charAt(0))}</span>`; };
  window.__rvAv = (h, big) => av(h, big).replace('rv-av', 'rv-av dp-av'); window.__rvScore = h => { seed(); try { watch(); } catch (e) {} return `<div class="rv-vs dp-vs">You <b>${sc(h).me}–${sc(h).them}</b> ${esc(rvName(h))}</div>`; };
  const COIN = '<i class="gm-coin" aria-hidden="true"></i>';
  const LVL = v => v >= 90 ? 'Elite' : v >= 80 ? 'Diamond' : v >= 70 ? 'Gold' : 'Silver';
  const ago = t => { const m = Math.max(1, Math.round((Date.now() - t) / 6e4)); return m < 60 ? `${m}m ago` : m < 1440 ? `${Math.round(m / 60)}h ago` : `${Math.round(m / 1440)}d ago`; };
  const pn = nm => `<i class="rv-pn">${esc(nm)}</i>`, pl = h => `<b class="rv-pl">${esc(rvName(h))}</b>`;
  function sc(h) { S.rv = S.rv || {}; return S.rv[h] = S.rv[h] || { me: 0, them: 0 }; }
  function log(h, k, nm, meWin) { meet(h); const r = sc(h); if (meWin === true) r.me++; else if (meWin === false) r.them++; S.rvLog = [{ t: Date.now(), h, k, nm, me: r.me, them: r.them }].concat(S.rvLog || []).slice(0, 40); save(); }
  // older saves used Emma, Leo and Zara: move them to the new rivals
  function migrate() { if (S.rvMig) return; const M = { emma: 'sophie', leo: 'james', zara: 'zoe' };
    (S.rvLog || []).forEach(l => { if (M[l.h]) l.h = M[l.h]; }); if (S.rv) Object.keys(M).forEach(o => { if (S.rv[o]) { S.rv[M[o]] = S.rv[o]; delete S.rv[o]; } });
    (S.photos || []).forEach(p => { if (M[p.heldBy]) p.heldBy = M[p.heldBy]; if (p.card && M[p.card.from]) p.card.from = M[p.card.from]; }); S.rvMig = 1; save(); }
  function seed() { migrate(); if (S.rvLog) return; const H = 36e5, now = Date.now(), P = (h, i) => { const x = photosOf(h)[i] || {}; return { nm: x.nm || 'Photo', key: x.key, src: x.src }; };
    S.rv = { maya: { me: 1, them: 1 }, james: { me: 3, them: 1 }, sophie: { me: 2, them: 2 }, david: { me: 4, them: 2 }, zoe: { me: 0, them: 0 } };
    S.rvLog = [{ t: now - 26 * H, h: 'james', k: 'raidWon', ...P('james', 0), me: 3, them: 1 }, { t: now - 30 * H, h: 'sophie', k: 'raidLost', ...P('sophie', 1), me: 2, them: 2 }, { t: now - 40 * H, h: 'david', k: 'raidWon', ...P('david', 0), me: 4, them: 2 }, { t: now - 50 * H, h: 'maya', k: 'raidWon', ...P('maya', 1), me: 1, them: 1 }];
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
  function photosOf(h) { const pool = SEED.filter(x => x.src); if (!pool.length) return []; // fixed per rival, so names and levels never shift
    const base = [64, 74, 84, 91], out = [], used = new Set(); let k = hsh(h);
    for (let i = 0; i < 4 && used.size < pool.length; i++) { let x; do { x = pool[k++ % pool.length]; } while (used.has(x.id)); used.add(x.id);
      out.push({ key: h + ':' + x.id, src: x.src, nm: x.title || 'Photo', cat: x.cat, sc: base[i] + hsh(h + i) % 5, h }); }
    return out; }
  const best = () => (S.photos || []).filter(p => p.s && !p.card && !p.heldBy).sort((a, b) => b.s.total - a.s.total)[0];
  const chance = (t, m0) => { const m = m0 || best(), v = m ? m.s.total : 60, n = Math.max(0, Math.min(2 * SPREAD + 1, v - (t.sc - SPREAD) + 1)); return Math.max(5, Math.min(95, Math.round(100 * n / (2 * SPREAD + 1)))); };
  const left = () => { try { return stlLeft(); } catch (e) { return 0; } };
  const pill = h => { const r = sc(h); return `<span class="rv-sc">${r.me}–${r.them}</span>`; };
  const line = h => { const held = (S.photos || []).find(p => p.heldBy === h), r = sc(h);
    return held ? `Has ${pn(alName(held))}` : !r.me && !r.them ? 'New rival' : r.me > r.them ? 'You lead' : r.me < r.them ? 'Revenge' : 'Tiebreaker'; };
  // who counts as a rival: anyone you've raided or who raided you, anyone you've played a duel with, anyone who challenged you
  function met() { const m = new Set(S.rvMet || []); (S.rvLog || []).forEach(l => m.add(l.h)); ((S.pp && S.pp.inbox) || []).forEach(x => m.add(x.h)); (S.photos || []).forEach(p => { if (p.heldBy) m.add(p.heldBy); });
    return RIVALS.map(r => r.h).filter(h => m.has(h)); }
  function meet(h) { S.rvMet = S.rvMet || []; if (!S.rvMet.includes(h)) { S.rvMet.push(h); save(); } }
  function findRival() { const m = new Set(met()), nx = RIVALS.find(r => !m.has(r.h)); if (!nx) { toast('You’ve met every rival this week'); return null; } meet(nx.h); toast(`Matched with ${nx.n} · close to your score`); return nx.h; }
  window.__rvMet = () => met(); window.__rvMeet = h => meet(h); window.__rvFind = () => findRival(); window.__rvOrder = () => order(); window.__rvSc = h => sc(h); window.__rvAv = (h, b) => av(h, b);
  const order = () => met().sort((a, b) => (+!!(S.photos || []).find(p => p.heldBy === b) - +!!(S.photos || []).find(p => p.heldBy === a)));
  function tabs() { return `<div class="rv-tabs">${[['photos', 'My photos']].concat(window.__albHTML ? [['album', 'Cards']] : [], [['rivals', 'Rivals'], ['history', 'History']]).map(([k, t]) => `<button class="${RV.tab === k || (k === 'rivals' && (RV.tab === 'target' || RV.tab === 'pick')) ? 'on' : ''}" data-rvt="${k}">${t}</button>`).join('')}</div>`; }
  function rivalsView() { const held = (S.photos || []).find(p => p.heldBy && p.s), n = left();
    const hero = held ? `<div class="rv-hero"><h2 class="rv-h">${pl(held.heldBy)} raided ${pn(alName(held))}!</h2>
        <div class="rv-duo"><span class="rv-ph"><img src="${held.src}" alt=""><i class="rv-lock" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M7.5 10.5V8a4.5 4.5 0 0 1 9 0v2.5" fill="none" stroke="#7A4E00" stroke-width="2.4"/><rect x="5" y="10" width="14" height="10.5" rx="3" fill="none" stroke="#7A4E00" stroke-width="2.2"/><circle cx="12" cy="15" r="1.6" fill="#7A4E00"/></svg></i></span>${av(held.heldBy, 1)}</div>
        <div class="rv-card"><div class="rv-vs">You <b>${sc(held.heldBy).me}–${sc(held.heldBy).them}</b> ${esc(rvName(held.heldBy))}</div>
          <div class="rv-tm">Free return in <b data-rvtm="${(held.heldAt || Date.now()) + RH_MS}">--:--:--</b></div>
          <button class="rv-btn navy" data-back="${held.id}">Win ${esc(alName(held))} back · Free</button>
          <button class="rv-lk" data-raid="${held.heldBy}">Raid ${esc(rvName(held.heldBy))}’s gallery</button></div></div>` :
      `<h2 class="rv-h top">Your rivals</h2><p class="rv-sub">${n ? `${n} raid${n === 1 ? '' : 's'} ready today` : 'No raids left today · back tomorrow'} · your score first</p>`;
    return `${hero}${held ? `<h3 class="rv-h3">Your rivals <small>${n} raid${n === 1 ? '' : 's'} ready</small></h3>` : ''}<div class="rv-list">${order().length ? '' : '<p class="rv-sub">No rivals yet. Raid, duel or accept a challenge to meet one.</p>'}${order().map(h => `<button class="rv-row${(S.photos || []).some(p => p.heldBy === h) ? ' has' : ''}" data-rv="${h}">${av(h)}<span class="rv-nm"><b>${esc(rvName(h))}</b><small>${line(h)}</small></span>${pill(h)}</button>`).join('')}<button class="rv-row rv-find" data-find><span class="rv-av rv-plus">+</span><span class="rv-nm"><b>Find a rival</b><small>Matched close to your score</small></span></button></div>`; }
  function targetView(h) { const list = photosOf(h), taken = S.stlTaken || [];
    return `<button class="rv-backlk" data-rvt="rivals">‹ Rivals</button><h2 class="rv-h top">Raid ${esc(rvName(h))}</h2><div class="rv-vs solo">${av(h)} You <b>${sc(h).me}–${sc(h).them}</b> ${esc(rvName(h))}</div>
      <div class="rv-list">${list.map(t => { const safe = t.sc >= 90, mine = taken.includes(t.key);
        return `<button class="rv-t${safe ? ' safe' : ''}" ${safe || mine ? 'disabled' : `data-tk="${t.key}"`}><img src="${t.src}" alt=""><span class="rv-tm2"><b>${esc(t.nm)}</b><em class="gm-lv ${LVL(t.sc).toLowerCase()}">${LVL(t.sc)} ${t.sc}</em><small>${COIN} ${cardRate(t.sc)} coin${cardRate(t.sc) > 1 ? 's' : ''} per vote</small></span>
          ${safe ? '<span class="rv-ch safe"><svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true"><path d="M12 2.5 4.5 5.5v6c0 4.6 3.2 8.4 7.5 10 4.3-1.6 7.5-5.4 7.5-10v-6z" fill="none" stroke="#2D4E86" stroke-width="2"/><path d="m8.5 12 2.5 2.5 4.5-5" fill="none" stroke="#2D4E86" stroke-width="2.2" stroke-linecap="round"/></svg><small>Protected</small></span>' : mine ? '<span class="rv-ch"><small>Yours now</small></span>' : `<span class="rv-ch"><b>${chance(t)}%</b><small>Best chance</small></span>`}</button>`; }).join('')}</div>
      <p class="rv-note">Beat their score on the day to win. Harder photos pay more per vote, and a photo you win earns for you for 4 hours.</p>`; }
  const mineFor = t => (S.photos || []).filter(p => p.s && !p.card && !p.heldBy).sort((a, b) => (+(b.cat === t.cat) - +(a.cat === t.cat)) || b.s.total - a.s.total).slice(0, 4);
  // the target for a raid (one of the rival's photos) or a win back (your photo they hold)
  function curT() { if (RV.mode === 'back') { const p = S.photos.find(x => x.id === RV.t); return p && p.heldBy ? { key: 'back:' + p.id, src: p.src, nm: alName(p), sc: p.s.total, h: p.heldBy, cat: p.cat, back: p } : null; }
    return photosOf(RV.h).find(x => x.key === RV.t) || null; }
  // one fight, in place: their score on the day is revealed, the higher score wins
  function fight(t, me) { const back = !!t.back; if (!back) { if (!left()) { toast('No raids left today · back tomorrow'); return; } stlDay().n++; }
    const roll = Math.max(40, Math.min(99, t.sc + Math.floor(Math.random() * (2 * SPREAD + 1)) - SPREAD)), won = me.s.total >= roll;
    if (won) { if (back) { t.back.heldBy = null; t.back.heldAt = null; if (S.awayNews && S.awayNews.st) S.awayNews.st = null; log(t.h, 'wonBack', t.nm, true); S.rvLog[0].pid = t.back.id; }
      else { S.photos.push({ id: uid(), src: t.src, orig: t.src, cat: t.cat, nm: t.nm, nmAsk: 1, enh: 0, at: Date.now(), card: { from: t.h, until: Date.now() + WIN_MS }, s: { light: t.sc, comp: t.sc, colour: t.sc, tech: t.sc, total: t.sc } }); S.stlTaken = (S.stlTaken || []).concat(t.key); log(t.h, 'raidWon', t.nm, true); } }
    else log(t.h, back ? 'backLost' : 'raidLost', t.nm, false);
    if (!back) { S.rvLog[0].key = t.key; S.rvLog[0].src = t.src; } else S.rvLog[0].pid = t.back.id;
    HELD = (S.photos || []).filter(p => p.heldBy).map(p => p.id + ':' + p.heldBy); save();
    RV.fx = { t, me, roll, won, stage: 1 }; renderGalleries();
    // suspense: their score spins, slows down, then lands
    let el = 0, gap = 55; const spin = () => { if (!RV.fx || RV.fx.stage !== 1) return; const q = document.querySelector('#studio .rv-pp.them .rv-sc2.q'); if (q) q.textContent = 30 + Math.floor(Math.random() * 70); el += gap; gap = Math.min(420, gap * 1.13); if (el < 2900) setTimeout(spin, gap); };
    setTimeout(spin, 300);
    setTimeout(() => { if (!RV.fx) return; RV.fx.stage = 2; renderGalleries(); }, 3300);
    setTimeout(() => { if (!RV.fx) return; RV.fx.stage = 3; renderGalleries(); try { if (won) celebrateFx(); } catch (e) {} }, 4400); }
  function celebrateFx() { const g = document.querySelector('#studio .rv-res'); if (!g) return; for (let k = 0; k < 70; k++) { const c = document.createElement('i'); c.className = 'rv-cf'; c.style.left = (Math.random() * 100) + '%'; c.style.background = ['#F2C94C', '#2D4E86', '#8E2530', '#9C6BE0', '#3BAA6A'][k % 5]; c.style.animationDelay = (Math.random() * .4) + 's'; g.appendChild(c); setTimeout(() => c.remove(), 2600); } try { const b = document.querySelector('#studio .rv-h'); if (b) { b.classList.add('rv-cheer'); } } catch (e) {} }
  function pickView(h) { const F = RV.fx, t = F ? F.t : curT(); if (!t) { RV.tab = RV.mode === 'back' ? 'rivals' : 'target'; RV.mode = null; return RV.tab === 'rivals' ? rivalsView() : targetView(h); }
    const back = !!t.back, list = mineFor(t), backTo = back ? `<button class="rv-backlk" data-rvt="rivals">‹ Rivals</button>` : `<button class="rv-backlk" data-rv="${h}">‹ Raid ${esc(rvName(h))}</button>`;
    if (!list.length) return `${backTo}<p class="rv-sub">Add a photo first.</p>`;
    const me = F ? F.me : (list.find(p => p.id === RV.me) || list.slice().sort((a, b) => chance(t, b) - chance(t, a))[0]); RV.me = me.id; const n = left();
    const title = F ? (F.stage < 3 ? 'Revealing…' : F.won ? (back ? `${esc(alName(me)) && ''}You won it back!` : 'Raid won!') : 'So close!') : back ? `Win ${esc(t.nm)} back` : 'Pick your photo';
    const meWin = F && F.stage >= 2 && F.won, themWin = F && F.stage >= 2 && !F.won;
    const pair = `<div class="rv-pair${F ? ' fx' : ''}"><span class="rv-pp me${meWin ? ' win' : ''}"><img src="${me.src}" alt="">${F ? `<i class="rv-sc2">${me.s.total}</i>` : ''}${meWin ? '<u class="rv-win">WINNER</u>' : ''}<em>${esc(alName(me))}</em></span><span class="rv-x">VS</span>
      <span class="rv-pp them${themWin ? ' win' : ''}"><img src="${t.src}" alt="">${F ? `<i class="rv-sc2${F.stage < 2 ? ' q' : F.stage === 2 ? ' land' : ''}">${F.stage < 2 ? '?' : F.roll}</i>` : ''}${themWin ? '<u class="rv-win">WINNER</u>' : ''}<em>${back ? `${esc(rvName(t.h))}’s` : esc(t.nm)}</em></span></div>`;
    let card;
    if (F && F.stage >= 3) { const r = sc(t.h);
      card = `<div class="rv-card pk rv-res"><p class="rv-big">${F.won ? (back ? `${pn(t.nm)} is back for good` : `${pn(t.nm)} is yours for 4h`) : `${pl(t.h)} kept ${pn(t.nm)}`}</p>
        <p class="rv-pz">${F.won ? (back ? `Earning for you again · ${COIN} ${cardRate(t.sc)} per vote` : `Earns you ${COIN} ${cardRate(t.sc)} every vote it gets`) : `Their ${F.roll} beat your ${me.s.total}`}</p>
        ${F.won ? '<button class="rv-btn navy" data-done>Back to rivals</button>' : `<button class="rv-btn navy" data-imp="${me.id}">Improve ${esc(alName(me))}</button><button class="rv-lk" data-done2>Back to rivals</button>`}</div>`; }
    else if (F) card = `<div class="rv-card pk rv-res"><p class="rv-big dim rv-drum">Revealing ${back ? esc(rvName(t.h)) + '’s' : 'their'} score<i>.</i><i>.</i><i>.</i></p><p class="rv-pz">Your ${esc(alName(me))} scored ${me.s.total}</p></div>`;
    else card = `<div class="rv-card pk"><button class="rv-sel" data-pick><img src="${me.src}" alt=""><span><b>${esc(alName(me))}</b><small>${chance(t, me)}% chance to win</small></span><em>${list.length > 1 ? (RV.pickOpen ? 'Close ▴' : 'Change ▾') : ''}</em></button><div class="rv-mine"${RV.pickOpen ? '' : ' hidden'}>${list.map(p => `<button class="rv-m${p.id === me.id ? ' on' : ''}" data-me="${p.id}"><img src="${p.src}" alt=""><b>${esc(alName(p))}</b><small>${chance(t, p)}%</small></button>`).join('')}</div>
        <p class="rv-pz">${back ? `Beat ${esc(rvName(t.h))} to get ${pn(t.nm)} back for good` : `Win ${pn(t.nm)} for 4h · ${COIN} ${cardRate(t.sc)} per vote`}</p>
        <button class="rv-btn navy" data-start ${back || n ? '' : 'disabled'}>${back ? 'Win it back · Free' : n ? 'Start raid · Free' : 'No raids left today'}</button></div>
      <p class="rv-note">${back ? 'Free · doesn’t use a raid' : `Uses 1 of ${n} raid${n === 1 ? '' : 's'} left today`} · votes are simulated</p>`;
    return `${F ? '' : backTo}<h2 class="rv-h top sm">${title}</h2><div class="rv-vs solo">${av(t.h)} You <b>${(() => { const r = sc(t.h), pre = F && F.stage < 3; return `${r.me - (pre && F.won ? 1 : 0)}–${r.them - (pre && !F.won ? 1 : 0)}`; })()}</b> ${esc(rvName(t.h))}</div>${pair}${card}`; }
  const KIND = { raidedMe: l => `${pl(l.h)} raided ${pn(l.nm)}`, wonBack: l => `You won ${pn(l.nm)} back`, backLost: l => `${pl(l.h)} kept ${pn(l.nm)}`, freeBack: l => `${pn(l.nm)} came back for free`, raidWon: l => `You raided ${pn(l.nm)}`, raidLost: l => `Your raid on ${pn(l.nm)} failed`, duelWon: l => `You beat ${pl(l.h)} in a Photo Duel`, duelLost: l => `${pl(l.h)} won your Photo Duel`, judgeWon: l => `You beat ${pl(l.h)} in a Judge Duel`, judgeLost: l => `${pl(l.h)} won your Judge Duel`, pairsWon: l => `You beat ${pl(l.h)} in a Pairs Duel`, pairsLost: l => `${pl(l.h)} won your Pairs Duel`, pairsDraw: l => `Pairs Duel draw with ${pl(l.h)}` };
  window.__dxRvRes = (g, h, won) => { if (!RIVALS.some(r => r.h === h)) return; const w = won === true || won === 1, d = won === 0; log(h, g + (w ? 'Won' : d ? 'Draw' : 'Lost'), '', w ? true : d ? null : false); };
  // the photo in a history line: yours (held or back) or one of the rival's
  function histPhoto(l) { if (/^(duel|judge|pairs)/.test(l.k || '')) return null; const mine = (S.photos || []).find(p => (l.pid && p.id === l.pid) || (!p.card && alName(p) === l.nm && (l.k === 'raidedMe' || l.k === 'wonBack' || l.k === 'backLost' || l.k === 'freeBack')));
    if (mine) return { src: mine.src, mine }; const all = photosOf(l.h), t = (l.key && all.find(x => x.key === l.key)) || all.find(x => x.nm === l.nm); return t ? { src: t.src, t } : (l.src ? { src: l.src, gone: 1 } : null); }
  function historyView() { const L = S.rvLog || [];
    return `<h2 class="rv-h top">History</h2><p class="rv-sub">Tap a rival for their gallery · tap a photo to raid</p><div class="rv-list">${L.length ? L.map((l, i) => { const ph = histPhoto(l);
      return `<div class="rv-row hist" data-rv="${l.h}" role="button" tabindex="0">${av(l.h)}<span class="rv-nm"><b>${(KIND[l.k] || (() => ''))(l)}</b><small>${esc(rvName(l.h))} · ${ago(l.t)}</small></span>${ph ? `<button class="rv-hth" data-hp="${i}" aria-label="Raid for ${esc(l.nm)}"><img src="${ph.src}" alt=""><i>⚔</i></button>` : ''}<span class="rv-sc">${l.me}–${l.them}</span></div>`; }).join('') : '<p class="rv-sub">No raids yet.</p>'}</div>
      <button class="rv-lk" data-rvt="rivals">See rivals</button>`; }
  let TM = null;
  function tick() { document.querySelectorAll('[data-rvtm]').forEach(e => { const ms = Math.max(0, +e.dataset.rvtm - Date.now()), h = Math.floor(ms / 36e5), m = Math.floor(ms % 36e5 / 6e4), s2 = Math.floor(ms % 6e4 / 1e3); e.textContent = [h, m, s2].map(x => String(x).padStart(2, '0')).join(':'); }); }
  function bind(g) { g.querySelectorAll('[data-rvt]').forEach(b => b.onclick = () => { RV.tab = b.dataset.rvt; renderGalleries(); g.scrollTop = 0; });
    g.querySelectorAll('[data-find]').forEach(b => b.onclick = () => { if (findRival()) renderGalleries(); });
    g.querySelectorAll('[data-rv],[data-raid]').forEach(b => b.onclick = () => { RV.tab = 'target'; RV.h = b.dataset.rv || b.dataset.raid; renderGalleries(); g.scrollTop = 0; });
    g.querySelectorAll('[data-back]').forEach(b => b.onclick = () => { RV.tab = 'pick'; RV.mode = 'back'; RV.t = b.dataset.back; RV.me = null; RV.fx = null; renderGalleries(); g.scrollTop = 0; });
    g.querySelectorAll('[data-done],[data-done2]').forEach(b => b.onclick = () => { const F = RV.fx; RV.fx = null; const again = b.hasAttribute('data-done') && F && !F.won;
      if (again && F.t.back) { RV.tab = 'pick'; } else if (again && left()) { RV.tab = 'target'; RV.mode = null; } else { RV.tab = 'rivals'; RV.mode = null; } renderGalleries(); g.scrollTop = 0; });
    g.querySelectorAll('[data-tk]').forEach(b => b.onclick = () => { if (!left()) { toast('No raids left today · back tomorrow'); return; } const t = photosOf(RV.h).find(x => x.key === b.dataset.tk); if (t) { RV.tab = 'pick'; RV.mode = null; RV.t = t.key; RV.me = null; RV.fx = null; renderGalleries(); g.scrollTop = 0; } });
    g.querySelectorAll('[data-me]').forEach(b => b.onclick = () => { RV.me = b.dataset.me; RV.pickOpen = false; renderGalleries(); });
    g.querySelectorAll('[data-pick]').forEach(b => b.onclick = () => { if (mineFor(curT() || {}).length < 2) return; RV.pickOpen = !RV.pickOpen; renderGalleries(); });
    g.querySelectorAll('[data-imp]').forEach(b => b.onclick = () => { RV.fx = null; RV.tab = 'rivals'; RV.mode = null; const id = b.dataset.imp; try { galImprove(id); } catch (e) { try { window.__gmOpenPhoto(id); } catch (e2) {} } });
    g.querySelectorAll('[data-hp]').forEach(b => b.onclick = e => { e.stopPropagation(); const l = (S.rvLog || [])[+b.dataset.hp], ph = l && histPhoto(l); if (!ph) return; RV.h = l.h; if (ph.gone) { toast(`${l.nm} is already yours`); RV.tab = 'target'; renderGalleries(); return; } RV.fx = null; RV.me = null;
      if (ph.mine) { if (ph.mine.heldBy) { RV.tab = 'pick'; RV.mode = 'back'; RV.t = ph.mine.id; } else { toast(`${alName(ph.mine)} is already yours`); return; } }
      else { const t = ph.t, taken = (S.stlTaken || []).includes(t.key); if (t.sc >= 90) { toast(`${t.nm} is protected`); RV.tab = 'target'; } else if (taken) { toast(`${t.nm} is already yours`); RV.tab = 'target'; } else if (!left()) { toast('No raids left today · back tomorrow'); RV.tab = 'target'; } else { RV.tab = 'pick'; RV.mode = null; RV.t = t.key; } }
      renderGalleries(); g.scrollTop = 0; });
    g.querySelectorAll('[data-start]').forEach(b => b.onclick = () => { const t = curT(), me = S.photos.find(x => x.id === RV.me); if (t && me) fight(t, me); });
    clearInterval(TM); tick(); TM = setInterval(tick, 1000); }
  const _rg = renderGalleries;
  renderGalleries = function () { seed(); const g = $('#studio');
    if (RV.tab === 'photos') { const r = _rg.apply(this, arguments); const m = g.querySelector('.gm:not(.gm-d)'); if (m && !m.querySelector('.rv-tabs')) { m.insertAdjacentHTML('afterbegin', tabs()); bind(g); } return r; }
    WALL = false; g.innerHTML = `<div class="gm rv rv-fun${RV.tab === 'album' ? ' al-bg' : ''}">${tabs()}${RV.tab === 'album' && window.__albHTML ? window.__albHTML() : RV.tab === 'history' ? historyView() : RV.tab === 'pick' && RV.h ? pickView(RV.h) : RV.tab === 'target' && RV.h ? targetView(RV.h) : rivalsView()}</div>`; bind(g); if (RV.tab === 'album' && window.__albBind) window.__albBind(g); };
  window.__rvBack = id => { const p = S.photos.find(x => x.id === id && x.heldBy); if (!p) return window.__rvOpen('rivals'); RV.mode = 'back'; RV.t = id; RV.me = null; RV.fx = null; RV.h = p.heldBy; window.__rvOpen('pick'); };
  try { stealSheet = function (o = {}) { try { closeSheet(); } catch (e) {} const co = $('#coach'); if (co) { co.classList.remove('on', 'cr'); co.innerHTML = ''; } if (o && o.back) return window.__rvBack(o.back); return window.__rvOpen('rivals'); }; } catch (e) {}
  try { raidBack = function (p) { return window.__rvBack(p && p.id); }; } catch (e) {}
  // the Raid tile while voting: a bonus raid, then pick a rival on the new screens
  try { raidStart = function () { try { const D = stlDay(); D.n = (D.n || 0) - 1; save(); } catch (e) {} VF_BUSY = 0; window.__rvOpen('rivals'); setTimeout(() => { try { toast('Bonus raid! Pick a rival to raid'); } catch (e) {} }, 400); }; } catch (e) {}
  window.__hsBack = id => window.__rvBack(id); window.__rhRaidBack = window.__hsBack;
  // paint the fun background once
  try { const st = document.createElement('style'); const [L, Rr] = window.__RVBG; st.textContent = `html body .rv-fun,html body #dp{background:url(${L}) left -6px top -4px/auto 400px no-repeat,url(${Rr}) right -10px top 40px/auto 360px no-repeat,linear-gradient(#5D9FF2 0,#8CC2F0 38%,#CFE5F3 62%,#F8F1E4 82%) !important}`; document.head.appendChild(st); } catch (e) {}
  // Photo Duel and Judge Duel: pick your rival at the top of the game sheet
  const DV = {}; window.__dvSet = (k, h) => { DV[k] = h; meet(h); }; window.__dvGet = k => DV[k];
  try { const _gs = gameSheet; gameSheet = function (o) { const kind = o && /Photo Duel/.test(o.nm || '') ? 'h2h' : o && /Judge Duel/.test(o.nm || '') ? 'qs' : null;
      if (kind && o.lcap && /A rival/.test(o.lcap)) { const L = order(); if (!L.length) { const f = findRival(); if (f) L.push(f); } if (!L.includes(DV[kind])) DV[kind] = L[0];
        const h = DV[kind]; if (h) { const r = sc(h); o.lcap = `${esc(rvName(h))}<small>You ${r.me}–${r.them}</small>`; o.what = (o.what || '').replace('a rival’s', `${esc(rvName(h))}’s`).replace('a rival', esc(rvName(h))); } }
      const res = _gs.apply(this, arguments);
      if (kind) { try { const b = $('#sheetBody'), old = b.querySelector('.dv-wrap'); if (old) old.remove();
        b.insertAdjacentHTML('afterbegin', `<div class="dv-wrap"><p class="dv-h">Pick your rival</p><div class="pp-pick dv-pick">${order().map(x => `<button class="${x === DV[kind] ? 'on' : ''}" data-dvh="${x}">${av(x)}<b>${esc(rvName(x))}</b></button>`).join('')}<button data-dvh="+"><span class="rv-av rv-plus">+</span><b>New</b></button></div></div>`);
        b.querySelectorAll('[data-dvh]').forEach(btn => btn.onclick = () => { let h = btn.dataset.dvh; if (h === '+') { h = findRival(); if (!h) return; } DV[kind] = h; meet(h); if (kind === 'h2h') { H2H_RV = null; h2hSheet(); } else qsSheet(); }); } catch (e) {} }
      return res; }; } catch (e) {}
  window.__rvOpen = tab => { RV.tab = tab || 'rivals'; AL_OPEN = null; TU_GAL = true; save(); go('studio'); try { renderGalleries(); } catch (e) {} };
  // leaving the Gallery resets it to My photos
  setInterval(() => { try { const at = $('#panes').dataset.at; if (at !== 'studio' && RV.tab !== 'photos') { RV.tab = 'photos'; RV.fx = null; RV.mode = null; } } catch (e) {} }, 700);
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + AVJS + JS + s[i:]

CSS = '''
/* rivals */
html body .rv-tabs{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:4px;margin:0 0 14px;padding:4px;border-radius:99px;background:linear-gradient(#2F5294,#1E3A6E);box-shadow:0 0 0 2px #F2C94C,0 5px 0 #C89A3A}
html body .rv-tabs button{min-height:42px;padding:0 4px;border:0;border-radius:99px;background:none;color:#fff;font:900 .95rem "Nunito Sans",sans-serif;cursor:pointer;white-space:nowrap}
html body .rv-tabs button.on{background:linear-gradient(#FFE58A,#F0BC45);color:#1E2F55;box-shadow:inset 0 0 0 1.5px #D9A02A}
html body .gm.rv{text-align:center;margin:-8px -14px 0;padding:10px 14px 28px;min-height:100%}
html body .gm.rv .rv-h{text-shadow:0 0 2px #fff,0 0 14px rgba(255,255,255,.95),0 3px 0 rgba(255,255,255,.9)}
html body .gm.rv .rv-sub,html body .gm.rv .rv-backlk{text-shadow:0 0 8px #fff}
html body .rv-h{display:block!important;width:100%!important;text-align:center!important;margin:0 0 4px;font:900 2.1rem/1.05 Fraunces,serif;color:#1E2F55}html body .rv-h.top{margin-top:4px}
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
html body .rv-sel{display:flex;align-items:center;gap:12px;width:100%;margin:0 0 10px;padding:8px 12px 8px 8px;border:0;border-radius:16px;background:#FFF6DA;box-shadow:inset 0 0 0 2.5px #F2C94C;cursor:pointer;text-align:left;font-family:'Nunito Sans',sans-serif;color:#14213D}
html body .rv-sel img{width:56px;height:56px;object-fit:cover;border-radius:12px;box-shadow:0 0 0 2px #fff}
html body .rv-sel span{flex:1;min-width:0;display:flex;flex-direction:column}html body .rv-sel b{font:italic 900 1.1rem 'Nunito Sans',sans-serif;color:#8E2530}html body .rv-sel small{font-weight:800;font-size:.9rem;color:#2D4E86}
html body .rv-sel em{font-style:normal;font-weight:900;font-size:.95rem;color:#2D4E86;white-space:nowrap}
html body .rv-mine[hidden]{display:none !important}html body .rv-mine{margin-bottom:6px}
html body .rv-pp .rv-sc2.land{animation:rvLand .6s cubic-bezier(.2,1.6,.4,1)}@keyframes rvLand{0%{transform:scale(2.2);filter:brightness(1.8)}100%{transform:none}}
html body .rv-drum i{font-style:normal;animation:rvDot 1s infinite}html body .rv-drum i:nth-child(2){animation-delay:.2s}html body .rv-drum i:nth-child(3){animation-delay:.4s}@keyframes rvDot{0%,100%{opacity:.2}50%{opacity:1}}
html body .rv-cheer{animation:rvCheer .7s cubic-bezier(.2,1.6,.4,1)}@keyframes rvCheer{0%{transform:scale(.6)}100%{transform:none}}
html body .rv-mine{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
html body .rv-m{display:flex;flex-direction:column;align-items:center;gap:2px;padding:6px 4px 8px;border:0;border-radius:16px;background:none;cursor:pointer;font-family:"Nunito Sans",sans-serif;color:#1E2F55;position:relative}
html body .rv-m img{width:100%;aspect-ratio:1.15;object-fit:cover;border-radius:12px;box-shadow:0 0 0 2px #fff,0 3px 6px -3px rgba(0,0,0,.4)}
html body .rv-m b{max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:900;font-size:.85rem}html body .rv-m small{font-weight:900;font-size:.95rem}
html body .rv-m.on{background:#FFF1C2;box-shadow:inset 0 0 0 3px #F2C94C}
html body .rv-m.on::after{content:"✓";position:absolute;right:-4px;top:-6px;width:24px;height:24px;border-radius:50%;display:grid;place-items:center;background:#2D4E86;box-shadow:0 0 0 2px #fff;color:#fff;font-weight:900;font-size:.85rem}
html body .rv-pz{display:flex;align-items:center;justify-content:center;gap:5px;flex-wrap:wrap;margin:12px 0 0;font-weight:800;color:#2D4E86}html body .rv-pz .gm-coin{width:17px;height:17px}
html body .rv-btn[disabled]{background:#B9C3D6;box-shadow:none}
html body .rv-pp .rv-sc2{position:absolute;right:8px;bottom:22px;min-width:40px;padding:3px 8px;border-radius:12px;background:#1E3A6E;box-shadow:0 0 0 2px #fff;color:#fff;font:900 1.15rem Fraunces,serif;font-style:normal;text-align:center}
html body .rv-pp .rv-sc2.q{animation:rvQ .5s ease-in-out infinite alternate;background:#5E33A8}@keyframes rvQ{to{transform:scale(1.18)}}
html body .rv-pp.win{background:linear-gradient(#FFE58A,#E0A82E)!important;box-shadow:0 0 0 3px #fff,0 0 26px 6px rgba(242,201,76,.6)}
html body .rv-win{position:absolute;left:50%;top:-12px;transform:translateX(-50%);padding:3px 12px;border-radius:10px;background:linear-gradient(#FFE58A,#E0A82E);box-shadow:0 0 0 2px #fff;color:#3A2600;font:900 .85rem Fraunces,serif;text-decoration:none;letter-spacing:.04em}
html body .rv-res{position:relative;overflow:hidden;padding-top:16px!important}html body .rv-big{margin:0 0 4px;font:900 1.5rem/1.15 Fraunces,serif;color:#1E2F55}html body .rv-big.dim{color:#5E6E8C}
html body .rv-vs.mini{margin:10px auto 0;padding:5px 16px;font-size:1rem}html body .rv-vs.mini b{font-size:1.3rem}
html body .rv-cf{position:absolute;top:-10px;width:8px;height:12px;border-radius:2px;animation:rvCf 1.8s ease-in forwards}@keyframes rvCf{to{transform:translateY(260px) rotate(540deg);opacity:0}}
html body .rv-av.img{padding:0;overflow:hidden;background:#fff}html body .rv-av.img img{width:100%;height:100%;object-fit:cover;border-radius:50%;display:block}
#dp .dp-cap{margin-left:-96px;margin-bottom:46px!important}
html body #dp .dp-av{position:absolute;right:-118px;top:34px;width:124px;height:124px;margin:0;transform:rotate(3deg);box-shadow:0 0 0 5px #F2C94C,0 0 0 8px #fff,0 12px 22px -10px rgba(0,0,0,.5)}
html body #dp .dp-vs{display:flex;width:max-content;margin:-30px auto 12px;padding:7px 24px}
#dp::before{background:linear-gradient(rgba(255,255,255,0),rgba(255,255,255,0) 55%,rgba(251,243,226,.45))!important}
html body .rv-btn.navy,html body #dp .dp-btn.navy{background:linear-gradient(#FFE58A,#F0BC45)!important;box-shadow:inset 0 0 0 2px #D9A02A,0 5px 0 #C0861E!important;color:#3A2600!important;font-family:Fraunces,serif!important;font-weight:900!important}
html body #dp::before{display:none}
html body .rv-fun .rv-h,html body #dp .dp-h{text-shadow:0 0 3px #fff,0 0 16px #fff,0 3px 0 #fff!important}
html body .rv-row.hist{cursor:pointer}
html body .rv-r.gm-emp small,html body .rv-sub{white-space:normal}
html body .rv-hth{position:relative;flex:0 0 auto;width:54px;height:54px;padding:0;border:0;border-radius:12px;background:none;cursor:pointer;box-shadow:0 0 0 2.5px #fff,0 3px 8px -3px rgba(0,0,0,.45)}
html body .rv-hth img{width:100%;height:100%;object-fit:cover;border-radius:12px;display:block}
html body .rv-hth i{position:absolute;right:-7px;bottom:-7px;width:24px;height:24px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(#FFE58A,#E0A82E);box-shadow:0 0 0 2px #fff;font-style:normal;font-size:.75rem}
html body .rv-plus{background:#E6EEFA!important;color:#2D4E86!important;box-shadow:inset 0 0 0 2.5px #8FAEDC,0 0 0 0 #fff!important;font:900 1.6rem "Nunito Sans",sans-serif!important}
html body .rv-row.rv-find{background:#F2F6FD;box-shadow:inset 0 0 0 2px #C3D2EE,0 4px 0 #A9BCE0}
html body .dv-wrap{margin:0 0 10px}html body .dv-h{margin:0 0 6px;font:900 1rem "Nunito Sans",sans-serif;color:#1E2F55;text-align:center}
html body .dv-pick{overflow-x:auto;justify-content:flex-start!important;scrollbar-width:none}html body .dv-pick button{flex:0 0 62px!important}
html body .rv-note{margin:16px 0 0;padding:12px 14px;border-radius:18px;background:#FFFCF2;box-shadow:inset 0 0 0 2px #F2C94C;font-weight:800;color:#1E2F55;text-align:center}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('rivals ok')
