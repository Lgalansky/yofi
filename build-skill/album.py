# Skill preview: weekly photo album "Paws in Paris" (user's concept screens, Dec 15).
#  - Gallery tab "Album" (between My photos and Rivals): 9 pet cards for the week, collected ones in gold frames,
#    missing ones as dashed paw slots, "N / 9 cards" bar and the +100 coin reward, a live "6d 14h left" countdown.
#  - Every vote fills today's pack: 50 votes open one pack (2 cards) a day. Shown on the Vote screen as a chip
#    "Album 3/9 · Pack 2/5" (tap to open the album). The first card of a pack is always one you don't have.
#  - Pack pop: "Two new cards!" (New / Spare tags), "3 of 9 collected. Come back tomorrow for another pack.",
#    gold See my album, Close.
#  - Spares can be traded: when a rival has a card you're missing, "Maya has Sky and needs your spare Biscuit" ->
#    Trade with Maya -> You give / You get -> Confirm trade (simulated, no coins).
#  - Album complete: three cards fanned, "All nine cards collected...", gold Collect 100 coins, See album.
#  - Week resets on Monday. Test hooks: __albPack() opens a pack now, __albSet(n) sets n cards collected.
# Usage: python3 build-skill/album.py in.html out.html   (preview: after rivals.py)
import sys, os, base64
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
HERE = os.path.dirname(os.path.abspath(__file__))
def b64(n): return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(HERE, 'art', 'album', n + '.jpg'), 'rb').read()).decode()
CARDS = ['biscuit', 'cloud', 'teddy', 'buddy', 'coco', 'snowy', 'finn', 'jet', 'sky']
def b64s(n): return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(HERE, 'art', 'sets', n + '.jpg'), 'rb').read()).decode()
IMGJS = 'window.__SETIMG = {' + ','.join("%s:'%s'" % (c, b64s(c)) for c in ['lion', 'cheetah', 'meerkat', 'donut', 'cake', 'waffle']) + '};' + 'window.__ALBIMG = {' + ','.join("%s:'%s'" % (c, b64(c)) for c in CARDS) + '};'

JS = r'''
// ---- weekly photo album ----
(() => {
  const IDS = ['biscuit', 'cloud', 'teddy', 'buddy', 'coco', 'snowy', 'finn', 'jet', 'sky'];
  const NM = { biscuit: 'Biscuit', cloud: 'Cloud', teddy: 'Teddy', buddy: 'Buddy', coco: 'Coco', snowy: 'Snowy', finn: 'Finn', jet: 'Jet', sky: 'Sky' };
  const SIMG = window.__SETIMG || {}, NEXT = [{ nm: 'Wild Wonders', when: 'Starts Monday', k: 'NEXT WEEK', img: ['lion', 'cheetah', 'meerkat'] }, { nm: 'Sweet Treats', when: 'In two weeks', k: 'IN TWO WEEKS', img: ['donut', 'cake', 'waffle'] }];
  const IMG = window.__ALBIMG || {}, TITLE = 'Adorable Puppies', PACK_V = 50, REWARD = 100;
  const PACK = `<svg class="al-pk" viewBox="0 0 60 74" aria-hidden="true"><rect x="5" y="5" width="50" height="64" rx="8" fill="#6B3FC4" stroke="#F2C94C" stroke-width="4"/><path d="M5 14h50M5 60h50" stroke="#F2C94C" stroke-width="2" stroke-dasharray="3 3"/><circle cx="30" cy="37" r="15" fill="#F4C842" stroke="#B8780B" stroke-width="2"/><g fill="#6B3FC4"><ellipse cx="30" cy="41.5" rx="6.2" ry="5"/><circle cx="23.8" cy="34.5" r="2.4"/><circle cx="27.8" cy="31" r="2.4"/><circle cx="32.2" cy="31" r="2.4"/><circle cx="36.2" cy="34.5" r="2.4"/></g><path d="M50 3l1.6 4 4 1.6-4 1.6L50 14l-1.6-3.8-4-1.6 4-1.6z M9 60l1.2 3 3 1.2-3 1.2L9 68l-1.2-2.6-3-1.2 3-1.2z" fill="#fff"/></svg>`;
  const PAW = `<svg viewBox="0 0 40 40" aria-hidden="true"><g fill="currentColor"><ellipse cx="20" cy="27" rx="9.5" ry="7.5"/><circle cx="10" cy="16" r="4"/><circle cx="16" cy="10" r="4"/><circle cx="24" cy="10" r="4"/><circle cx="30" cy="16" r="4"/></g></svg>`;
  const COIN = '<i class="gm-coin" aria-hidden="true"></i>';
  const today = () => new Date().toDateString();
  const monday = () => { const d = new Date(); d.setHours(0, 0, 0, 0); d.setDate(d.getDate() - ((d.getDay() + 6) % 7)); return d; };
  const wk = () => monday().toDateString();
  function A() { let a = S.alb; if (!a || a.wk !== wk() || !a.v2) { if (a && a.v2 && a.claimed) S.albPast = (S.albPast || 0) + 1; a = S.alb = { v2: 1, ready: 0, wk: wk(), got: ['biscuit'], dup: {}, day: today(), pv: 0, opened: 0, claimed: 0, lastV: S.votes || 0 }; save(); }
    if (a.day !== today()) { a.day = today(); a.pv = 0; a.opened = 0; a.ready = 0; save(); } return a; }
  const have = id => A().got.includes(id), missing = () => IDS.filter(id => !have(id)), spares = () => Object.keys(A().dup).filter(k => A().dup[k] > 0);
  const left = () => { const end = monday(); end.setDate(end.getDate() + 7); const ms = end - Date.now(), d = Math.floor(ms / 864e5), h = Math.floor(ms % 864e5 / 36e5); return `${d}d ${h}h left`; };
  const card = (id, tag, cls = '') => `<span class="al-card ${cls}">${tag ? `<u class="al-tag ${tag.toLowerCase()}">${tag}</u>` : ''}<img src="${IMG[id]}" alt=""><b>${NM[id]}</b></span>`;
  // a rival who has one card you're missing and wants one of your spares
  function offer() { const m = missing(), sp = spares(); if (!m.length || !sp.length) return null; const h = (RIVALS[0] || { h: 'maya' }).h; return { h, get: m[0], give: sp[0] }; }
  function pop(html, bind) { const old = document.getElementById('alp'); if (old) old.remove(); const d = document.createElement('div'); d.id = 'alp'; d.innerHTML = `<div class="al-pop">${html}</div>`; document.getElementById('shell').appendChild(d);
    const close = () => { d.classList.add('out'); setTimeout(() => d.remove(), 220); }; bind(d, close); return d; }
  function openAlbum() { try { window.__rvOpen('album'); } catch (e) {} }
  // a pack: the first card is always new while you're missing any
  function openPack() { const a = A(), got = [], m = missing();
    const first = m.length ? m[Math.floor(Math.random() * m.length)] : IDS[Math.floor(Math.random() * 9)]; got.push(first);
    got.push(IDS[Math.floor(Math.random() * 9)]);
    const res = got.map(id => { if (have(id)) { a.dup[id] = (a.dup[id] || 0) + 1; return [id, 'Spare']; } a.got.push(id); return [id, 'New']; });
    a.opened = 1; a.ready = 0; save(); rerender();
    if (!missing().length) return complete();
    const n = a.got.length, o = offer(), newN = res.filter(r => r[1] === 'New').length;
    if (o && missing().length === 1) return pop(`<p class="al-k">${TITLE.toUpperCase()}</p><h3>One card to go!</h3><div class="al-two">${res.map(r => card(r[0], r[1])).join('')}</div>
        <p class="al-t">${esc(rvName(o.h))} has ${NM[o.get]} and needs your spare ${NM[o.give]}.</p><button class="al-btn" data-tr>${(window.__rvAv && window.__rvAv(o.h)) || ''}Trade with ${esc(rvName(o.h))}</button><button class="al-lk" data-x>Maybe later</button>`,
      (d, close) => { d.querySelector('[data-tr]').onclick = () => { close(); setTimeout(() => trade(o), 230); }; d.querySelector('[data-x]').onclick = close; });
    return pop(`<p class="al-k">${TITLE.toUpperCase()}</p><h3>${newN === 2 ? 'Two new cards!' : newN === 1 ? 'A new card!' : 'Two spares!'}</h3><div class="al-two">${res.map(r => card(r[0], r[1])).join('')}</div>
        <p class="al-t">${n} of 9 collected.${spares().length ? ' Spares can be traded.' : ''} Come back tomorrow for another pack.</p><button class="al-btn" data-see>See my album</button><button class="al-lk" data-x>Close</button>`,
      (d, close) => { d.querySelector('[data-see]').onclick = () => { close(); openAlbum(); }; d.querySelector('[data-x]').onclick = close; }); }
  function trade(o) { pop(`<span class="al-av">${(window.__rvAv && window.__rvAv(o.h, 1)) || ''}</span><h3>Trade with ${esc(rvName(o.h))}</h3>
      <div class="al-two tr">${card(o.give, 'You give', 'give')}<i class="al-sw" aria-hidden="true">⇄</i>${card(o.get, 'You get', 'get')}</div>
      <p class="al-t">You’ll keep one ${NM[o.give]}. ${NM[o.get]} fills ${missing().length === 1 ? 'your last space' : 'a space'}.</p><button class="al-btn" data-ok>Confirm trade</button><p class="al-note">Simulated trade · No coins needed</p><button class="al-lk" data-x>Cancel</button>`,
    (d, close) => { d.querySelector('[data-ok]').onclick = () => { const a = A(); a.dup[o.give]--; if (!a.got.includes(o.get)) a.got.push(o.get); save(); close();
        setTimeout(() => { if (!missing().length) complete(); else { toast(`${NM[o.get]} added to your album`); rerender(); } }, 230); }; d.querySelector('[data-x]').onclick = close; }); }
  function complete() { const a = A(), fan = [IDS[5], IDS[8], IDS[4]];
    return pop(`<p class="al-k">${TITLE.toUpperCase()}</p><h3>Album complete!</h3><div class="al-fan">${fan.map(id => card(id)).join('')}</div>
        <p class="al-t">All nine cards collected. Your finished album moves to Past albums on Monday.</p>${a.claimed ? '<button class="al-btn" data-see>See album</button>' : `<button class="al-btn" data-col>${COIN}${COIN} Collect ${REWARD} coins</button><button class="al-lk" data-see>See album</button>`}`,
      (d, close) => { const c = d.querySelector('[data-col]'); if (c) c.onclick = e => { a.claimed = 1; S.gems = (S.gems || 0) + REWARD; save(); try { gemExplosion(REWARD, { mid: 1, from: e.currentTarget }); } catch (e2) { try { paintGems(); } catch (e3) {} } close(); rerender(); };
        d.querySelectorAll('[data-see]').forEach(b => b.onclick = () => { close(); openAlbum(); }); }); }
  function rerender() { try { const at = $('#panes').dataset.at; if (at === 'studio') renderGalleries(); } catch (e) {} chip(); }
  // album page
  window.__albHTML = () => { const a = A(), n = a.got.length, o = offer(), done = !missing().length, togo = Math.max(0, PACK_V - a.pv);
    return `<h2 class="rv-h top">${TITLE}</h2><div class="al-wkr"><p class="al-wk"><span aria-hidden="true">⏱</span> Weekly set · ${left()}</p><button class="al-all" data-sets>🗂️ All sets</button></div>
      <div class="al-book"><div class="al-top"><span class="al-bar"><u style="width:${Math.max(8, n / 9 * 100)}%"></u><b>${n} / 9 cards</b></span><span class="al-rw">${COIN}${COIN}<b>+${REWARD}</b></span></div>
        <div class="al-grid">${IDS.map(id => have(id) ? `<span class="al-c got">${A().dup[id] ? `<u class="al-x">×${A().dup[id] + 1}</u>` : ''}<img src="${IMG[id]}" alt=""><b>${NM[id]}</b></span>` : `<span class="al-c">${PAW}<b>${NM[id]}</b></span>`).join('')}</div></div>
      ${done ? (a.claimed ? '<p class="al-done">Album complete · new album on Monday</p>' : `<button class="al-cta" data-col>${PACK}<span><b>Collect ${REWARD} coins</b><small>Album complete!</small></span></button>`)
        : o ? `<button class="al-cta" data-tr>${PACK}<span><b>Trade with ${esc(rvName(o.h))}</b><small>Your spare ${NM[o.give]} for ${NM[o.get]}</small></span></button>`
        : a.ready ? `<button class="al-cta pulse" data-open>${PACK}<span><b>Open pack</b><small>2 cards · At least 1 new</small></span></button>` : `<button class="al-cta" data-vote>${PACK}<span><b>${a.opened ? 'Pack opened today' : 'Vote for a pack'}</b><small>${a.opened ? 'Next pack tomorrow' : `${togo} more vote${togo === 1 ? '' : 's'} today`}</small></span></button>`}`; };
  window.__albBind = g => { const b = g.querySelector('[data-vote]'); if (b) b.onclick = () => go('judge');
    const t = g.querySelector('[data-tr]'); if (t) t.onclick = () => { const o = offer(); if (o) trade(o); };
    const c = g.querySelector('[data-col]'); if (c) c.onclick = () => complete();
    const op = g.querySelector('[data-open]'); if (op) op.onclick = () => { if (A().ready) openPack(); };
    const st = g.querySelector('[data-sets]'); if (st) st.onclick = sets; };
  // all sets: this week, the next two, and how many you've finished
  function sets() { const a = A(), past = S.albPast || 0;
    pop(`<p class="al-k">CARDS</p><h3>Weekly sets</h3><p class="al-t">A new set opens every Monday. Collect all nine cards in a week for ${REWARD} coins.</p>
      <button class="al-set on" data-cur><span class="al-fan3">${[IDS[0], IDS[2], IDS[5]].map(i => `<img src="${IMG[i]}" alt="">`).join('')}</span><span><b>${TITLE}</b><small>${a.got.length}/9 cards · ${left()}</small></span></button>
      ${NEXT.map((n, k) => `<button class="al-set" data-nx="${k}"><span class="al-fan3">${n.img.map(i => `<img src="${SIMG[i]}" alt="">`).join('')}</span><span><b>${n.nm}</b><small>${n.when}</small></span></button>`).join('')}
      ${past ? `<p class="al-note">Past sets · ${past}</p>` : ''}<button class="al-lk" data-x>Close</button>`,
    (d, close) => { d.querySelector('[data-x]').onclick = close; d.querySelector('[data-cur]').onclick = () => { close(); openAlbum(); };
      d.querySelectorAll('[data-nx]').forEach(b => b.onclick = () => { close(); setTimeout(() => preview(NEXT[+b.dataset.nx]), 230); }); }); }
  function preview(n) { pop(`<p class="al-k">${n.k}</p><h3>${n.nm}</h3><div class="al-fan big">${n.img.map(i => `<span class="al-card"><img src="${SIMG[i]}" alt=""></span>`).join('')}</div>
      <p class="al-t">Collect nine cards for ${REWARD} coins. Every 50 votes earns a pack once the set opens.</p><button class="al-btn" data-all>All sets</button><button class="al-lk" data-x>Close</button>`,
    (d, close) => { d.querySelector('[data-x]').onclick = close; d.querySelector('[data-all]').onclick = () => { close(); setTimeout(sets, 230); }; }); }
  // the Vote screen chip
  let CHIP_ON = null;
  function chipVis(on) { if (on !== CHIP_ON) { CHIP_ON = on; setTimeout(() => { try { window.dispatchEvent(new Event('resize')); } catch (e) {} }, 30); } }
  function chip() { let el = document.getElementById('alChip'); const strip = document.getElementById('gmV'), at = $('#panes') && $('#panes').dataset.at;
    const over = $('#sheet').classList.contains('on') || $('#coach').classList.contains('on') || $('#flow').classList.contains('on') || document.getElementById('dp') || document.getElementById('alp') || document.getElementById('raid');
    if (!S.user || at !== 'judge' || !strip || strip.style.display === 'none' || document.getElementById('fv') || over) { if (el) el.style.display = 'none'; return; }
    if (!el) { el = document.createElement('button'); el.id = 'alChip'; el.onclick = () => { const a = A(); if (!missing().length && !a.claimed) complete(); else if (a.ready) openPack(); else openAlbum(); }; document.getElementById('shell').appendChild(el); }
    const a = A(), done = !missing().length;
    // only while there's something to do: a pack to fill today, or a finished album to collect
    if (done ? a.claimed : !a.ready) { el.style.display = 'none'; chipVis(false); return; }
    el.style.display = ''; chipVis(true);
    el.innerHTML = `${PACK}<span>${done ? 'Album complete!' : 'Pack ready!'}</span><em>${done ? 'Collect 100' : 'Tap to reveal'}</em>`; el.classList.add('ready');
    el.style.top = (strip.offsetTop - el.offsetHeight - 10) + 'px'; }
  const _gt = window.__gmTop; window.__gmTop = () => { const el = document.getElementById('alChip'); if (el && el.style.display !== 'none' && el.getClientRects().length && el.offsetHeight) return el.getBoundingClientRect().top - 64; return _gt ? _gt() : 0; };
  // count votes into today's pack
  setInterval(() => { try { if (!S || !S.user) return; const a = A(), v = S.votes || 0;
    if (v > a.lastV) { const d = v - a.lastV; a.lastV = v; if (!a.opened && !a.ready) { a.pv = Math.min(PACK_V, a.pv + d); if (a.pv >= PACK_V) { a.ready = 1; setTimeout(() => { try { toast('Pack ready! Open it in Cards'); } catch (e) {} }, 600); } save(); } else save(); }
    else if (v < a.lastV) { a.lastV = v; save(); } chip(); } catch (e) {} }, 400);
  window.__albReady = () => { const a = A(); a.pv = PACK_V; a.ready = 1; a.opened = 0; save(); chip(); };
  window.__albPack = () => { A().opened = 0; A().pv = PACK_V; A().ready = 1; openPack(); };
  window.__albSet = n => { const a = A(); a.ready = 0; a.got = IDS.slice(0, n); a.dup = n >= 8 ? { biscuit: 1 } : {}; a.claimed = 0; save(); rerender(); };
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + IMGJS + JS + s[i:]

CSS = '''
/* weekly album */
html body .al-wk{display:inline-flex;align-items:center;gap:8px;margin:2px auto 14px;padding:6px 18px;border-radius:99px;background:linear-gradient(#2F5294,#1E3A6E);box-shadow:0 0 0 2px #F2C94C;color:#fff;font-weight:900;font-size:.95rem}
html body .al-book{position:relative;padding:12px 12px 14px 16px;border-radius:24px;background:linear-gradient(160deg,#3A5FA6,#1E3A78);box-shadow:inset 0 0 0 3px #F2C94C,0 6px 0 #C89A3A,0 14px 24px -12px rgba(0,0,0,.5);outline:2px dashed rgba(255,255,255,.25);outline-offset:-10px}
html body .al-top{display:flex;align-items:center;gap:10px;margin:2px 4px 12px}
html body .al-bar{position:relative;flex:1;height:30px;border-radius:99px;background:#12245A;box-shadow:inset 0 0 0 2px #5C7BC0;overflow:hidden}html body .al-bar u{position:absolute;left:0;top:0;bottom:0;border-radius:99px;background:linear-gradient(#8FD8FF,#3D9BE0)}html body .al-bar b{position:relative;display:block;text-align:center;line-height:30px;color:#fff;font-weight:900}
html body .al-rw{display:flex;align-items:center;gap:0}html body .al-rw .gm-coin{width:22px;height:22px;margin-right:-6px}html body .al-rw b{margin-left:10px;font:900 1.35rem Fraunces,serif;color:#FFE066}
html body .al-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
html body .al-c{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;aspect-ratio:1/.93;padding:6px 6px 4px;border-radius:14px;border:2.5px dashed #7F9AD4;background:#1B3270;color:#6E8CCB}
html body .al-c svg{width:48%;height:auto;margin:auto 0 0}html body .al-c b{margin-top:auto;color:#C6D4F2;font-weight:900;font-size:.95rem}
html body .al-c.got{border:0;background:linear-gradient(#FFE58A,#E9B23C);box-shadow:0 0 0 2px #fff;padding:5px 5px 2px}html body .al-c.got img{width:100%;flex:1;min-height:0;object-fit:cover;border-radius:9px;display:block}html body .al-c.got b{color:#1E2F55;margin-top:2px}
html body .al-x{position:absolute;right:-6px;top:-8px;padding:2px 7px;border-radius:99px;background:#6B3FC4;box-shadow:0 0 0 2px #fff;color:#fff;font-weight:900;font-size:.75rem;text-decoration:none}
html body .al-cta{display:flex;align-items:center;justify-content:center;gap:12px;width:100%;margin:16px 0 4px;padding:8px 14px;border:0;border-radius:22px;background:linear-gradient(#FFE58A,#F0BC45);box-shadow:inset 0 0 0 2px #D9A02A,0 5px 0 #C0861E;cursor:pointer;color:#1E2F55;text-align:left}
html body .al-cta .al-pk{width:46px;height:56px;flex:0 0 auto;transform:rotate(-8deg);filter:drop-shadow(0 3px 3px rgba(0,0,0,.3))}html body .al-cta b{display:block;font:900 1.35rem/1.1 Fraunces,serif}html body .al-cta small{font-weight:900;font-size:.9rem}
html body .al-done{margin:16px 0 0;font-weight:900;color:#1E2F55}
#alChip{position:absolute;left:50%;transform:translateX(-50%);z-index:31;display:flex;align-items:center;gap:8px;padding:5px 16px 5px 8px;border:0;border-radius:99px;background:linear-gradient(#2A4A8C,#1A3270);box-shadow:0 0 0 2px #F2C94C,0 6px 14px -6px rgba(0,0,0,.5);color:#fff;font:900 .95rem "Nunito Sans",sans-serif;cursor:pointer;white-space:nowrap}
#alChip .al-pk{width:26px;height:32px;margin:-8px 0;transform:rotate(-8deg)}#alChip em{font-style:normal;color:#FFE066}#alChip.ready{animation:fvPulse 1.2s ease-in-out infinite}
#alp{position:absolute;inset:0;z-index:80;display:grid;place-items:center;padding:16px;background:rgba(20,30,60,.45);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);animation:dpIn .25s ease-out both}#alp.out{animation:dpOut .22s ease-in both}
html body .al-pop{width:100%;max-width:370px;box-sizing:border-box;padding:20px 18px 16px;border-radius:28px;background:linear-gradient(#FFFCF4,#FBF1DD);box-shadow:inset 0 0 0 3px #F2C94C,0 7px 0 #B98A35,0 24px 40px -16px rgba(0,0,0,.6);text-align:center;color:#1E2F55;font-family:"Nunito Sans",sans-serif}
html body .al-k{margin:0;font-weight:900;font-size:.85rem;letter-spacing:.12em;color:#2D4E86}html body .al-pop h3{margin:6px 0 14px;font:900 2rem/1.05 Fraunces,serif}
html body .al-two{display:flex;justify-content:center;gap:12px;margin:30px 0 8px}html body .al-two .al-card:first-child{transform:rotate(-4deg)}html body .al-two .al-card:last-child{transform:rotate(4deg)}
html body .al-card{position:relative;overflow:visible!important;display:flex;flex-direction:column;width:136px;padding:5px 5px 3px;border-radius:12px;background:linear-gradient(#FFF2B8,#EDB84A);box-shadow:0 0 0 2px #fff,0 8px 14px -6px rgba(0,0,0,.4)}
html body .al-card img{width:100%;aspect-ratio:1/1.05;object-fit:cover;border-radius:8px;display:block}html body .al-card b{font-weight:900;font-size:1.1rem;padding:2px 0}
html body .al-tag{z-index:3;width:max-content;position:absolute;left:50%;top:-24px;transform:translateX(-50%);padding:3px 14px;border-radius:12px;background:linear-gradient(#3C64A8,#22447F);box-shadow:0 3px 0 #142F6E;color:#fff;font-weight:900;font-size:.85rem;text-decoration:none;white-space:nowrap}
html body .al-tag.spare,html body .al-tag.you\\ give{background:linear-gradient(#8A5AD6,#5E33A8);box-shadow:0 3px 0 #3E1E7A}
html body .al-card.give .al-tag{background:linear-gradient(#8A5AD6,#5E33A8);box-shadow:0 3px 0 #3E1E7A}
html body .al-two.tr{align-items:center;gap:0}html body .al-two.tr .al-card:last-child{z-index:2}html body .al-two.tr .al-card:first-child{z-index:2}html body .al-two.tr .al-card{transform:none}html body .al-sw{position:relative;z-index:1;display:grid;place-items:center;width:44px;height:44px;margin:0 -10px;border-radius:50%;background:linear-gradient(#3C64A8,#22447F);box-shadow:0 0 0 3px #F2C94C;color:#fff;font-style:normal;font-size:1.3rem}
html body .al-fan{display:flex;justify-content:center;margin:10px 0 22px}html body .al-fan .al-card{width:118px}html body .al-fan .al-card:first-child{transform:rotate(-8deg) translateY(10px);margin-right:-8px}html body .al-fan .al-card:last-child{transform:rotate(8deg) translateY(10px);margin-left:-8px}html body .al-fan .al-card:nth-child(2){z-index:1}
html body .al-t{margin:8px 4px 14px;font-family:"Nunito Sans",sans-serif!important;font-weight:800;font-size:1.02rem;line-height:1.3}
html body .al-btn{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;min-height:58px;border:0;border-radius:20px;background:linear-gradient(#FFE58A,#F0BC45);box-shadow:inset 0 0 0 2px #D9A02A,0 5px 0 #C0861E;color:#1E2F55;font:900 1.35rem Fraunces,serif;cursor:pointer}
html body .al-btn .rv-av{width:40px;height:40px;margin-left:-6px}html body .al-btn .gm-coin{width:24px;height:24px}
html body .al-av{display:inline-block;margin-top:-4px}html body .al-av .rv-av{position:static!important;width:92px!important;height:92px!important;margin:0!important;transform:none!important}
html body .al-note{font-family:"Nunito Sans",sans-serif!important;margin:8px 0 0;font-weight:800;font-size:.85rem;color:#5E6E8C}
html body .al-lk{display:block;margin:10px auto 0;border:0;background:none;padding:4px;font:900 1rem "Nunito Sans",sans-serif;color:#2D4E86;text-decoration:underline;cursor:pointer}

/* weekly sets */
html body .gm.rv.al-bg{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120' viewBox='0 0 120 120'%3E%3Cg fill='%23ffffff' fill-opacity='.10'%3E%3Cellipse cx='30' cy='38' rx='11' ry='9'/%3E%3Ccircle cx='18' cy='25' r='5'/%3E%3Ccircle cx='26' cy='18' r='5'/%3E%3Ccircle cx='35' cy='18' r='5'/%3E%3Ccircle cx='43' cy='25' r='5'/%3E%3Cellipse cx='90' cy='98' rx='9' ry='7'/%3E%3Ccircle cx='80' cy='88' r='4'/%3E%3Ccircle cx='86' cy='82' r='4'/%3E%3Ccircle cx='94' cy='82' r='4'/%3E%3Ccircle cx='100' cy='88' r='4'/%3E%3C/g%3E%3C/svg%3E"),radial-gradient(circle at 50% 18%,#B48CF0,#7B4BD0 45%,#4E2BA0) !important}
html body .gm.rv.al-bg>.rv-h{color:#fff;text-shadow:0 3px 0 #4E2BA0,0 0 14px rgba(80,30,160,.6)!important}
html body .al-wkr{display:flex;justify-content:center;align-items:center;gap:8px;flex-wrap:wrap;margin:2px 0 14px}html body .al-wkr .al-wk{margin:0;background:linear-gradient(#6A3CC4,#4A2490)}
html body .al-all{min-height:34px;padding:0 14px;border:0;border-radius:99px;background:#FFF6DC;box-shadow:0 0 0 2px #F2C94C,0 3px 0 #C89A3A;color:#1E2F55;font:900 .95rem "Nunito Sans",sans-serif;cursor:pointer}
html body .al-cta.pulse{animation:fvPulse 1.2s ease-in-out infinite}
html body .al-set{display:flex;align-items:center;gap:14px;width:100%;margin:0 0 10px;padding:10px 12px;border:0;border-radius:20px;background:#E6EEFA;box-shadow:inset 0 0 0 2px #C3D2EE,0 4px 0 #A9BCE0;cursor:pointer;text-align:left;color:#1E2F55}
html body .al-set.on{background:linear-gradient(150deg,#3C64A8,#22447F);box-shadow:inset 0 0 0 2.5px #F2C94C,0 4px 0 #142F6E;color:#fff}html body .al-set.on small{color:#FFE066}
html body .al-set b{display:block;font:900 1.15rem Fraunces,serif}html body .al-set small{font-weight:900;font-size:.85rem}
html body .al-fan3{position:relative;flex:0 0 104px;height:66px}html body .al-fan3 img{position:absolute;top:4px;width:44px;height:58px;object-fit:cover;border-radius:7px;box-shadow:0 0 0 2px #F2C94C}
html body .al-fan3 img:nth-child(1){left:0;transform:rotate(-10deg)}html body .al-fan3 img:nth-child(2){left:30px;top:0;z-index:1}html body .al-fan3 img:nth-child(3){left:60px;transform:rotate(10deg)}
html body .al-fan.big .al-card{width:110px;padding:4px}html body .al-fan.big .al-card img{aspect-ratio:1/1.15}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('album ok')
