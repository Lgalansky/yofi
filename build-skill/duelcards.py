"""Duel cards: Poison and Reverse (Dec 26, user: weapons from card packs, used while duelling; "Let's go back to using them on duels"; "Cut it to 4 hours"; Guard Dogs already protect, so no Immunity). Runs last, after taptile.py.
usage: python3 duelcards.py in.html out.html
- Photo Duel for coins only. Cash duels, tournaments and the first free challenge have no cards.
- Poison takes 3 votes off the rival's photo, one per player per duel. A poisoned photo loses ties and sits out coin duels for 4 hours (unless it is the player's only 70+ photo).
- Reverse sends a poison back. The player has 5 seconds; if they wait, or have left the duel, it plays by itself.
- Cards come from packs: the first pack always has a Poison, later packs swap a spare (often) or the second card (sometimes). They sit in My collection and under the live votes.
- The rival is simulated: about 1 duel in 3 they use Poison (never in the first coin duel), about 1 in 5 they reverse yours."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* duelcards */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
# ---- the cards
CORE = r'''/* duelcards */
window.__DC = (() => {
  const IC = { psn: '<path d="M40 14h20v6h-3v14c14 5 22 16 22 29 0 16-13 27-29 27S21 79 21 63c0-13 8-24 22-29V20h-3z" fill="#EFFFE9" stroke="#0A3A12" stroke-width="4" stroke-linejoin="round"/><path d="M26 60c8-6 16 5 24 0s16-5 24 0c2 16-9 25-24 25S24 77 26 60z" fill="#3CCB3A"/><ellipse cx="50" cy="66" rx="11" ry="10" fill="#fff"/><rect x="45" y="72" width="10" height="8" rx="2" fill="#fff"/><circle cx="46" cy="66" r="3" fill="#0A3A12"/><circle cx="54" cy="66" r="3" fill="#0A3A12"/><rect x="38" y="7" width="24" height="9" rx="3" fill="#A5672B" stroke="#0A3A12" stroke-width="3"/><circle cx="33" cy="52" r="3" fill="#fff"/><circle cx="68" cy="50" r="2.4" fill="#fff"/>',
    rev: '<g fill="none" stroke="#3A0D6B" stroke-width="19" stroke-linecap="round"><path d="M24 58a27 27 0 0 1 43-24"/><path d="M76 42a27 27 0 0 1-43 24"/></g><path d="M60 14l24 20-29 13z" fill="#FFD84A" stroke="#3A0D6B" stroke-width="5" stroke-linejoin="round"/><path d="M40 86L16 66l29-13z" fill="#FFD84A" stroke="#3A0D6B" stroke-width="5" stroke-linejoin="round"/><g fill="none" stroke="#FFD84A" stroke-width="10" stroke-linecap="round"><path d="M24 58a27 27 0 0 1 39-26"/><path d="M76 42a27 27 0 0 1-39 26"/></g>' };
  const NM = { psn: 'Poison', rev: 'Reverse' }, TX = { psn: 'Take 3 votes off your rival', rev: 'Send poison back' }, LG = { psn: 'Use it in a coin duel.<br>Your rival loses 3 votes.', rev: 'Poisoned in a duel?<br>Send it back to your rival.' };
  const bag = () => S.dc || (S.dc = { psn: 0, rev: 0 }), svg = k => `<svg viewBox="0 0 100 94" aria-hidden="true">${IC[k]}</svg>`;
  const card = (k, c) => `<span class="dcc ${k} ${c || ''}">${svg(k)}<b>${NM[k]}</b></span>`;
  const tile = (k, tap) => { const n = bag()[k] || 0; return `<${tap ? 'button type="button"' : 'span'} class="dct ${n ? '' : 'no'}" ${tap ? `data-dcu="${k}"` : ''}><span class="dcw">${card(k)}<u>×${n}</u></span><small>${TX[k]}</small></${tap ? 'button' : 'span'}>`; };
  const row = () => `<div class="dcr"><b class="dch">Duel cards</b><div>${tile('psn')}${tile('rev')}</div></div>`;
  // a pack's second card can be a duel card
  const pull = spare => { const b = bag(); if (!S.dcF) { S.dcF = 1; b.psn++; return 'psn'; } if (Math.random() > (spare ? .7 : .2)) return ''; const k = Math.random() < .5 ? 'psn' : 'rev'; b[k] = (b[k] || 0) + 1; return k; };
  const name = p => { try { return window.__dcNm(p); } catch (e) { return (p && p.nm) || 'Your photo'; } };
  return { name, bag, card, svg, tile, row, pull, NM, LG };
})();
'''
R("function openGemBattle(stake, after, opt = {}) {", CORE + "function openGemBattle(stake, after, opt = {}) {")
# ---- the duel
R("won = Math.random() < pWin;\n    const myVotes = won ? 8 + Math.floor(Math.random() * 3) : 4 + Math.floor(Math.random() * 4);\n    const firstMedal = false;",
  "won0 = Math.random() < pWin; let won = won0;\n    const myVotes = won ? 8 + Math.floor(Math.random() * 3) : 4 + Math.floor(Math.random() * 4);\n    const firstMedal = false;")
R("    document.querySelectorAll('#sheetBody [data-shclose]').forEach(b => b.onclick = () => closeSheet());\n    let v = 0, m = 0; const seq = [...Array(N)].map((_, i) => i < myVotes); for (let i = N - 1; i > 0; i--) { const k = Math.floor(Math.random() * (i + 1)); [seq[i], seq[k]] = [seq[k], seq[i]]; }\n    const iv = suspInt(() => {\n      if (!$('#gbV')) { clearInterval(iv); return; }\n      if (seq[v]) m++; v++;",
r"""    document.querySelectorAll('#sheetBody [data-shclose]').forEach(b => b.onclick = () => closeSheet());
    let v = 0, m = 0; const seq = [...Array(N)].map((_, i) => i < myVotes); for (let i = N - 1; i > 0; i--) { const k = Math.floor(Math.random() * (i + 1)); [seq[i], seq[k]] = [seq[k], seq[i]]; }
    // Poison and Reverse. pm / pr: poison on my photo / on theirs
    const DC = window.__DC, ON = !opt.revenge && !free && stake > 0, B = DC.bag(), rn = o.n && o.n[0] !== '@' ? o.n : (o.h || 'Rival').charAt(0).toUpperCase() + (o.h || 'ival').slice(1), pn = `<i class="mr-nm">${esc(DC.name(mine))}</i>`;
    let pm = 0, pr = 0, used = 0, hold = 0, note = ''; const nth = S.dcN || 0; if (ON) S.dcN = nth + 1;
    let plan = ON && (window.__dcRv != null ? window.__dcRv : nth > 0 && Math.random() < .35) ? 4 + Math.floor(Math.random() * 5) : 0;
    const T3 = 3, cl = x => Math.max(0, x), fin = () => { const M = cl(myVotes - T3 * pm), V = cl(N - myVotes - T3 * pr); return [M, V, M !== V ? M > V : pm !== pr ? pr > 0 : won0]; };
    const settle = () => { const w = fin()[2]; if (w !== won) { S.gems += w ? prize : -prize; won = w; } save(); try { paintGems(false); } catch (e) {} };
    const others = () => fighters().some(x => x.id !== mine.id && !(x.psn > Date.now()));
    const hitMe = () => { pm = 1; note = `Poison took 3 votes off ${pn}`; if (others()) mine.psn = Date.now() + 4 * 36e5; settle(); }, hitThem = () => { pr = 1; note = `Poison took 3 votes off ${esc(rn)}`; settle(); };
    const useRev = () => { B.rev--; note = ''; hitThem(); };
    const nums = () => { if (!$('#gbMn')) return; $('#gbMn').textContent = cl(m - T3 * pm); $('#gbRn').textContent = cl(v - m - T3 * pr); const g = $('#gb'); g.classList.toggle('dc-pm', !!pm); g.classList.toggle('dc-pr', !!pr);
      [['.kg2-ph.me', pm], ['.kg2-ph.king', pr]].forEach(([q, on]) => { const e = g.querySelector(q); if (e && on && !e.querySelector('.dcx')) e.insertAdjacentHTML('beforeend', `<span class="dcx">${DC.svg('psn')}<b>−3</b></span>`); }); };
    const tray = () => { const g = $('#gb'); if (!g || !ON) return; const hd = g.querySelector('.kg2-h'); if (hd) hd.textContent = 'Whose photo wins?'; let t = g.querySelector('.dctr'); const has = (B.psn || 0) + (B.rev || 0) > 0; if (!has) { if (t) t.remove(); return; }
      if (!t) { t = document.createElement('div'); t.className = 'dctr'; g.appendChild(t); } t.innerHTML = `<p><b>Your cards</b><span>Only you can see these</span></p><div>${DC.tile('psn', 1)}${DC.tile('rev', 1)}</div>`; g.classList.add('dc-on');
      t.querySelectorAll('[data-dcu]').forEach(b => b.onclick = () => { if (hold) return; const k = b.dataset.dcu; if (!(B[k] > 0)) { toast(`No ${DC.NM[k]} cards. Win them in card packs`); return; } if (k === 'rev') { toast('Reverse plays when a rival poisons you'); return; } if (used) { toast('One Poison per duel'); return; } ask(); }); };
    const panel = (k, h, p, bt, ln, sec, cb) => { const g = $('#gb'); if (!g) return; hold = 1; g.querySelectorAll('.dcev').forEach(e => e.remove()); const e = document.createElement('div'); e.className = 'dcev'; e.setAttribute('role', 'alertdialog');
      e.innerHTML = `<div class="dcer">${DC.card(k)}<div><h4>${h}</h4><p>${p}</p></div></div>${bt ? `<button type="button" class="btn block dcb">${bt}${sec ? ` · <span>${sec}</span>` : ''}</button>` : ''}${ln ? `<button type="button" class="dcl">${ln}</button>` : ''}`; g.appendChild(e); g.classList.add('dc-ev');
      let done = 0, n = sec || 0, iv2 = 0; const go = x => { if (done) return; done = 1; clearInterval(iv2); clearTimeout(tm); e.remove(); g.classList.remove('dc-ev'); hold = 0; cb && cb(x); }, tm = bt ? 0 : setTimeout(() => go(0), 2600);
      if (bt) { e.querySelector('.dcb').onclick = () => go(1); const l = e.querySelector('.dcl'); if (l) l.onclick = () => go(0); } else e.onclick = () => go(0);
      if (sec) iv2 = setInterval(() => { if (!e.isConnected) { clearInterval(iv2); return; } n--; const q = e.querySelector('.dcb span'); if (q) q.textContent = n; if (n <= 0) go(1); }, 1000); };
    const reversed = () => { nums(); tray(); panel('rev', 'Reversed!', `${esc(rn)} loses 3 votes instead.`, '', '', 0); };
    const ask = () => panel('psn', `Poison ${esc(rn)}?`, 'Their photo loses 3 votes, and can’t play coin duels for 4 hours.', 'Use Poison', 'Not now', 0, x => { if (!x || used) return; used = 1; B.psn--; try { vib && vib(30); } catch (e) {}
      if (window.__dcRr != null ? window.__dcRr : Math.random() < .2) { hitMe(); nums(); tray(); panel('rev', `${esc(rn)} reversed it!`, `${pn} loses 3 votes instead.`, '', '', 0); }
      else { hitThem(); nums(); tray(); panel('psn', `${esc(rn)} is poisoned!`, 'Their photo loses 3 votes.', '', '', 0); } });
    const attack = () => { plan = 0; const lk = others() ? ' and can’t play coin duels for 4 hours' : '';
      if (B.rev > 0) panel('psn', `${esc(rn)} poisoned ${pn}!`, `${pn} loses 3 votes${lk}.`, 'Reverse it', 'Take the hit', 5, x => { if (x) { useRev(); reversed(); } else { hitMe(); nums(); tray(); } });
      else { hitMe(); nums(); panel('psn', `${esc(rn)} poisoned ${pn}!`, `${pn} loses 3 votes${lk}.`, '', '', 0); } };
    // left the duel early: a planned attack still lands, and a Reverse plays by itself
    const gone = () => { if (!plan) return; plan = 0; if (B.rev > 0) { useRev(); toast(`${rn} poisoned you. Your Reverse sent it back!`); } else { hitMe(); toast(`${rn} poisoned ${DC.name(mine)}: 3 votes lost`); } };
    setTimeout(tray, 60);
    const iv = suspInt(() => {
      if (!$('#gbV')) { clearInterval(iv); gone(); return; }
      if (hold) return; if (plan && v >= plan) { if (pr) plan = 0; else if (!$('#sheet').classList.contains('on')) gone(); else { attack(); return; } }
      if (seq[v]) m++; v++;""")
R("      $('#gbMn').textContent = m; $('#gbRn').textContent = v - m; $('#gbV').textContent = `${v} of ${N} votes`;\n      if (v < N) return;\n      clearInterval(iv);\n      const pct = Math.round(m / N * 100), rvv = N - m, nx = after && after();\n",
  "      nums(); $('#gbV').textContent = `${v} of ${N} votes`;\n      if (v < N) return;\n      clearInterval(iv); m = fin()[0]; $('#gb').classList.remove('dc-on', 'dc-ev', 'dc-pm', 'dc-pr');\n      const rvv = fin()[1], pct = Math.round(m / Math.max(1, m + rvv) * 100), nx = after && after();\n")
i = s.index("function openGemBattle("); j = s.index("function openCashBattle(", i); g = s[i:j]
a = "Final vote · ${Math.max(m, rvv)}–${Math.min(m, rvv)}</p>"; assert g.count(a) == 1
g = g.replace(a, a + "${note ? `<p class=\"dcn\">${note}${m === rvv ? ', and it breaks the tie' : ''}</p>` : ''}"); s = s[:i] + g + s[j:]
# the seats: poisoned votes show green, and "votes left" counts votes cast
R("const h = Array.from({ length: tot }, (_, i) => `<i class=\"${i < r ? 'r' : i < r + m ? 'm' : ''}\"></i>`).join('');", "const cast = Math.max(r + m, +((n.textContent.match(/(\\d+) of/) || [])[1] || 0)), h = Array.from({ length: tot }, (_, i) => `<i class=\"${i < r ? 'r' : i < r + m ? 'm' : i < cast ? 'px' : ''}\"></i>`).join('');")
R("const left = Math.max(0, tot - r - m), lt = left ?", "const left = Math.max(0, tot - cast), lt = left ?")
# a poisoned photo sits out coin duels
R("const fighters = () => S.photos.filter(p => p.s.total >= CFG.QUALIFY && !p.retired && !p.card && !p.heldBy).sort((a, b) => b.s.total - a.s.total);",
  "const fighters = () => { const L = S.photos.filter(p => p.s.total >= CFG.QUALIFY && !p.retired && !p.card && !p.heldBy).sort((a, b) => b.s.total - a.s.total); if (window.__dcF && (window.__dxCur || 'gems') === 'gems') { const U = L.filter(p => !(p.psn > Date.now())); if (U.length) return U; } return L; };")
R("function alName(p) {", "window.__dcNm = p => alName(p); function alName(p) {")
# ---- packs
R("    const res = got.map(id => { if (have(id))", "    if (got[1] !== GOLD) { const k = window.__DC.pull(have(got[1])); if (k) got[1] = '!' + k; }\n    const res = got.map(id => { if (id[0] === '!') return [id, 'Duel card']; if (have(id))")
R("${res.map(r => card(r[0], r[1], 'dn')).join('')}", "${res.map(r => r[0][0] === '!' ? `<span class=\"al-card dcp dn\"><em>Duel card</em>${window.__DC.card(r[0].slice(1))}</span>` : card(r[0], r[1], 'dn')).join('')}")
R("const t = full ? 'Set complete!' : newN === 2", "const dk = res[1][0][0] === '!' ? res[1][0].slice(1) : '', t = full ? 'Set complete!' : dk ? `You got ${window.__DC.NM[dk]}!` : newN === 2")
R("${REWARD} coins are yours` : tr ?", "${REWARD} coins are yours` : dk ? window.__DC.LG[dk] : tr ?")
# ---- My collection: above the set, so it is on screen without scrolling
R("<button class=\"al-all\" data-sets>🗂️ All sets</button></div>\n      <div class=\"al-book\">", "<button class=\"al-all\" data-sets>🗂️ All sets</button></div>${window.__DC.row()}\n      <div class=\"al-book\">")
# ---- coin entry: skip poisoned photos and say so
R("h2hSheet = function () { if (!fighters().length && gate()) return; return _h2.apply(this, arguments); };", """h2hSheet = function () { window.__dcF = 1; let r; try { if (!fighters().length && gate()) return; r = _h2.apply(this, arguments); } finally { window.__dcF = 0; }
      try { const L = (S.photos || []).filter(p => p.psn > Date.now() && p.s && p.s.total >= CFG.QUALIFY && !p.heldBy), b = document.querySelector('#sheet .dx .dx-bal'); if (L.length && b && (window.__dxCur || 'gems') === 'gems') { const p = L[0], n = Math.ceil((p.psn - Date.now()) / 6e4), t = n > 60 ? Math.ceil(n / 60) + 'h' : n + 'm'; b.insertAdjacentHTML('afterend', `<p class="dcout"><i class="mr-nm">${esc(window.__DC.name(p))}</i> is poisoned · back in ${t}</p>`); } } catch (e) {} return r; };""")
css = r'''
@ .dcc{display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:4%;box-sizing:border-box;width:64px;height:82px;border:3px solid #fff;border-radius:11px;box-shadow:0 4px 9px rgba(0,0,30,.35);flex:none}
@ .dcc.psn{background:linear-gradient(#7BE86B,#118A2A)} @ .dcc.rev{background:linear-gradient(#B57BFF,#5B16B8)}
@ .dcc svg{width:76%;height:auto;display:block} @ .dcc>b{font:900 12.5px/1 Fraunces,Georgia,serif!important;color:#fff!important;text-shadow:0 1.5px 0 rgba(0,0,40,.55);margin:0!important}
@ .dcw{position:relative;display:block;flex:none} @ .dcw>u{position:absolute;right:-13px;top:-9px;text-decoration:none;background:#FFC73A;color:#3A1D00;border:2px solid #fff;border-radius:12px;font:900 13px/1 Nunito Sans,sans-serif;padding:4px 7px;box-shadow:0 2px 5px rgba(0,0,30,.35)}
@ .dct{appearance:none;display:flex!important;align-items:center;gap:20px;background:none;border:0;padding:0;margin:0;text-align:left;min-width:0} @ .dct>small{font:800 14.5px/1.22 Nunito Sans,sans-serif!important;color:#0B1550!important;text-wrap:balance}
@ .dct.no .dcc{filter:grayscale(.85);opacity:.5} @ .dct.no small{opacity:.6} @ .dct.no u{background:#D5DBEA;color:#3E4A6B}
@ .dcr{margin:0 0 14px;padding:11px 14px 12px;border-radius:20px;background:#FFFDF3;box-shadow:0 0 0 2px #E8DDBF,0 4px 0 #E3D3A6} @ .dcr .dch{display:block;font:900 19px/1.1 Fraunces,Georgia,serif;color:#0B1550;margin:0 0 12px;text-align:left} @ .dcr .dcc{width:46px;height:59px;border-width:2.5px;border-radius:9px} @ .dcr .dcc>b{font-size:9.5px!important} @ .dcr>div,@ .dctr>div{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@ #sheet #gb .dctr{margin:14px 0 0;padding:12px 12px 14px;border-radius:22px;border:3px solid #F2B632;background:linear-gradient(#FFF9EA,#FFF0D6)} @ #sheet #gb .dctr p{display:flex;align-items:baseline;justify-content:space-between;margin:0 2px 15px} @ #sheet #gb .dctr p b{font:900 19px/1 Fraunces,Georgia,serif;color:#0B1550} @ #sheet #gb .dctr p span{font:800 13.5px/1 Nunito Sans,sans-serif;color:#2D4E86}
@ #sheet #gb.dc-on .mk-foot{display:none!important}
@ #sheet #gb.dc-ev .mk-card,@ #sheet #gb.dc-ev .mk-foot,@ #sheet #gb.dc-ev .dctr{display:none!important}
@ #sheet #gb .dcev{margin:14px 0 0;padding:18px 16px;border-radius:24px;border:3px solid #F2B632;background:linear-gradient(#FFF9EA,#FFF0D6);animation:dcI .34s cubic-bezier(.2,1.4,.4,1)}
@ #sheet #gb .dcer{display:flex;align-items:center;gap:18px;text-align:left} @ #sheet #gb .dcer .dcc{width:92px;height:118px;border-width:4px;border-radius:15px;transform:rotate(-4deg)} @ #sheet #gb .dcer .dcc>b{font-size:18px!important}
@ #sheet #gb .dcev h4{font:900 26px/1.1 Fraunces,Georgia,serif!important;color:#0B1550!important;margin:0 0 7px!important} @ #sheet #gb .dcev p{font:800 16px/1.3 Nunito Sans,sans-serif!important;color:#0B1550!important;margin:0!important}
@ #sheet #gb .dcev .mr-nm,@ #sheet #gb .dcn .mr-nm,@ .dcout .mr-nm{color:#8E2530!important;font-style:italic;font-weight:900}
@ #sheet #gb .dcb{display:block;width:100%;margin:18px 0 0!important;height:56px;min-height:0;border:0;border-radius:28px;font:900 23px/1 Fraunces,Georgia,serif!important;color:#fff!important;background:linear-gradient(#5C93FF,#1746D8)!important;box-shadow:0 5px 0 #0C2C94,inset 0 3px 0 rgba(255,255,255,.4)!important}
@ #sheet #gb .dcl{display:block;margin:16px auto 0;padding:4px 12px;background:none;border:0;color:#1D4FD0;font:900 17px/1.2 Nunito Sans,sans-serif;text-decoration:underline;text-underline-offset:3px}
@ #sheet #gb .dcx{position:absolute;inset:0;z-index:2;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;border-radius:inherit;background:rgba(30,170,50,.5);animation:dcI .4s cubic-bezier(.2,1.4,.4,1)} @ #sheet #gb .dcx svg{width:56px;height:auto;filter:drop-shadow(0 2px 4px rgba(0,40,0,.6))} @ #sheet #gb .dcx b{font:900 25px/1 Fraunces,Georgia,serif;color:#fff;background:#118A2A;border:3px solid #fff;border-radius:16px;padding:4px 14px}
@ #sheet #gb .mk-seg i.px{background:#3CCB3A!important}
@ #sheet #gb .dcn,@ #sheet .dx .dcout{font:800 16px/1.3 Nunito Sans,sans-serif!important;color:#0B1550!important;text-align:center;margin:4px 0 8px!important}
@ #alp .al-card.dcp{background:none;border:0;padding:0;box-shadow:none;position:relative;display:grid;place-items:stretch} @ #alp .al-card.dcp .dcc{width:100%;height:100%;border-width:5px;border-radius:16px} @ #alp .al-card.dcp .dcc>b{font-size:25px!important} @ #alp .al-card.dcp.dn .dcc{visibility:hidden} @ #alp .al-card.dcp>em{position:absolute;left:50%;top:-14px;bottom:auto;right:auto;width:auto;height:auto;transform:translateX(-50%);z-index:2;background:#FFC73A!important;color:#3A1D00!important;font:900 15px/1 Nunito Sans,sans-serif!important;font-style:normal!important;padding:7px 12px!important;border-radius:12px!important;white-space:nowrap;box-shadow:0 2px 5px rgba(0,0,30,.35)} @ #alp .al-card.dcp.dn>em{visibility:hidden}
%k dcI{from{transform:scale(.8);opacity:0}}
%m (max-height:760px){ @ #sheet #gb.dc-on .kg2-h,@ #sheet #gb.dc-ev .kg2-h{display:none!important} @ #sheet #gb.dc-on .mk-card{padding:9px 12px!important;margin-top:4px!important} @ #sheet #gb .dcer .dcc{width:74px;height:95px} @ #sheet #gb .dcer .dcc>b{font-size:14px!important} @ #sheet #gb .dcev h4{font-size:22px!important} @ #sheet #gb .dcb{margin-top:12px!important;height:50px} @ #sheet #gb .dcl{margin-top:11px} @ .dct>small{font-size:13px!important} @ #sheet #gb .dctr{margin-top:8px;padding:9px 12px 10px} @ #sheet #gb .dctr p{margin-bottom:12px} @ #sheet #gb .dctr .dcc{width:50px;height:64px} @ #sheet #gb .dctr .dcc>b{font-size:10px!important} @ #sheet #gb .dcev{margin-top:8px;padding:14px} }
%m (prefers-reduced-motion:reduce){ @ #sheet #gb .dcev,@ #sheet #gb .dcx{animation:none} }
'''
# TEST ONLY: Settings button, one of each card and a rival who attacks (remove before going live)
import re as _re
m = _re.search(r'<button[^>]*id="mGb"[^>]*>.*?</button>', s, _re.S); assert m
s = s[:m.end()] + _re.sub(r'>[^<>]*blocks a grab[^<>]*<', '>Test: a poison duel<', m.group(0).replace('id="mGb"', 'id="mPd"')) + s[m.end():]
R("  if ($('#mGb')) $('#mGb').onclick = () => {", """  if ($('#mPd')) $('#mPd').onclick = () => { closeSheet(); const L = (S.photos || []).filter(p => p.s && !p.card && !p.heldBy); if (!L.length) { toast('Add a photo first'); return; } L.forEach(p => { p.psn = 0; }); const b = L.sort((a, c) => c.s.total - a.s.total)[0]; if (b.s.total < CFG.QUALIFY) b.s.total = CFG.QUALIFY; window.__DC.bag().psn = Math.max(1, S.dc.psn || 0); S.dc.rev = Math.max(1, S.dc.rev || 0); S.gems = Math.max(S.gems || 0, 200); window.__dcRv = true; window.__dxCur = 'gems'; window.__h2hMe = b.id; save(); try { paintGems(false); } catch (e) {} setTimeout(() => { window.__toDuel('h2h'); setTimeout(() => { window.__dcRv = null; }, 60000); }, 350); };
  if ($('#mGb')) $('#mGb').onclick = () => {""")
import re
P = 'html:is(#dcA,#dcB,#dcC,#dcD,#dcI,#dcJ,html) body:is(#dcE,#dcF,#dcG,#dcH,#dcK,#dcL,body) '
css = css.replace('%k', '@keyframes').replace('%m', '@media').replace('@ ', P)
i = s.rfind('</body>'); s = s[:i] + '<style>/* duelcards css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('duelcards ok')
