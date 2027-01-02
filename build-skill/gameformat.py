"""One entry screen for all seven games (Jan 2 2027, 23:04-23:36, from Larry's picture, approved "Yes"):
blue top fading to cream, one big gold prize, big photos across the join, "Choose your photo" with medals,
How to play above one big button, no balance. Jackpot, Photo, Pairs, Judge, Challenge a Friend, Photo Knockout, Showdown.
How to play opens the same three-step card in every game."""
import sys
src, dst = sys.argv[1:3]
s = open(src, encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
# the gold cup, shared
R("const JDC = 'data:", "const JDC = window.__cup = 'data:")
# Photo Duel: no balance in the switch, How to play moves with the card
R("if (how) q('.pdr-h').appendChild(how);", "")
R("if (b && row) { b.querySelectorAll('button').forEach(x => { const t = [...x.childNodes].find(n => n.nodeType === 3); if (t) t.data = /Coins/.test(t.data) ? 'Coins ' + bal[0] : 'Cash ' + bal[1]; }); row.remove(); }", "")
# Challenge a Friend: photo row
R("document.querySelectorAll('#sheetBody [data-dxcur]').forEach(b => b.onclick = () => { FX.cur = b.dataset.dxcur; FX.st = 0; friendSheet(); });",
  "document.querySelectorAll('#sheetBody [data-dxcur]').forEach(b => b.onclick = () => { FX.cur = b.dataset.dxcur; FX.st = 0; friendSheet(); });\n    window.__frRow && window.__frRow(mine, me, alName, id => { FX.pid = id; friendSheet(); }, () => { closeSheet(); setTimeout(() => addCatPhoto(null), 260); });")
# the demo's sample photos never come back as a rival's photo
R("if (!r || !own.has(r.src)) break; } return r; };", "if (!r || !(own.has(r.src) || S.photos.some(p => /^demo/.test(p.id) && ('demo' + r.id).startsWith(p.id)))) break; } return r; };")
# Showdown enters the photo you picked
R("const F = tnFresh('sd'), mine = F.slice().sort((a, b) => judgeRate(b) - judgeRate(a))[0]", "const F = tnFresh('sd'), mine = F.find(p => p.id === window.__sdPick) || F.slice().sort((a, b) => judgeRate(b) - judgeRate(a))[0]")
R("const me = tnFresh('sd').sort((a, b) => judgeRate(b) - judgeRate(a))[0]; if (!me) { tnNeedNew('sd'); return; }\n  const room", "const me = tnFresh('sd').find(p => p.id === window.__sdPick) || tnFresh('sd').sort((a, b) => judgeRate(b) - judgeRate(a))[0]; if (!me) { tnNeedNew('sd'); return; }\n  const room")
R("me = tnFresh('ko')[0]; if (!t) return;", "KF = tnFresh('ko').sort((a, b) => b.s.total - a.s.total), me = KF.find(p => p.id === window.__koPick) || KF[0]; if (!t) return;")
R("onGo: () => { closeSheet(); tTier(2); cmpOpen('tour');", "onGo: () => { closeSheet(); window.__tSel = me.id; tTier(2); cmpOpen('tour');")
# Photo Knockout and Showdown use the same card (runs inside the app so it can see its helpers)
R("window.__needGo = () => {", r"""/* gameformat */ { const _gs = gameSheet; gameSheet = function (o) { const ko = o && o.nm === 'Photo Knockout', sd = o && o.nm === 'Showdown', D = window.__D2; if (!(ko || sd) || !D) return _gs.apply(this, arguments);
  const low = o.low, F = low || tnFresh(ko ? 'ko' : 'sd').sort((a, b) => b.s.total - a.s.total), key = ko ? '__koPick' : '__sdPick', ms = ((o.right || '').match(/src="([^"]+)"/) || [])[1], me = (low ? F.find(p => p.id === window[key]) : F.find(p => p.src === ms)) || F[0], own = new Set(S.photos.map(p => p.src)), fee = ko ? '$2' : low ? '$1' : o.fixed.replace('.00', '');
  const grid = ko ? `<span class="gf-16">${SEED.filter(x => !own.has(x.src) && !S.photos.some(p => /^demo/.test(p.id) && ('demo' + x.id).startsWith(p.id))).slice(0, 15).concat(SEED).slice(0, 15).map(x => `<img src="${x.src}" alt="">`).join('')}</span>` : '<span class="gf-4"><i>?</i><i>?</i><i>?</i><i>?</i></span>';
  openSheet(D.card(ko ? 'k-ko spR' : 'k-sd spR', o.nm, `<h3 class="du2-w"><b>${o.prize}</b></h3><p class="du2-l">${ko ? 'Win all 4 rounds' : 'Most votes of 5 photos wins'}</p>${D.pair(`<img src="${me.src}" alt="">`, grid, 'You', ko ? '15 rivals' : '4 rivals')}${window.__phRow(F.map(p => ({ id: p.id, src: p.src, v: p.s.total, n: alName(p) })), me.id)}
    <div class="du2-row"><span></span><button type="button" data-d2how>${D.q}How to play</button></div>${ko ? '<p class="gf-w">Starts when 16 have joined</p>' : ''}<button type="button" class="du2-go ${low ? 'gold' : 'green'}" id="gsGo">${low ? 'Improve to ' + CFG.QUALIFY : 'Play for ' + fee}</button>`), { full: true, cover: true });
  const b = $('#sheetBody'); b.closest('#sheet').classList.add('dxs'); window[key] = me.id; $('#gsGo').onclick = () => { window[key] = me.id; if (low) { window.__toImp(me); return; } o.onGo(); }; b.querySelectorAll('[data-dxclose]').forEach(x => x.onclick = () => closeSheet());
  b.querySelectorAll('[data-pdp]').forEach(x => x.onclick = () => { if (x.dataset.pdp === me.id) return; window[key] = x.dataset.pdp; try { window.__snd('pop'); } catch (e) {} low ? window.__gfNeed(ko ? 'ko' : 'sd') : ko ? tourSheet('sprint') : sdSheet(); }); b.querySelector('[data-pdadd]').onclick = () => { closeSheet(); setTimeout(() => addCatPhoto(null), 260); }; window.__phShow(b); };
  window.__gfNeed = g => { const low = S.photos.filter(p => p.s && !p.heldBy && !p.card && !p.retired).sort((a, b) => b.s.total - a.s.total); if (!low.length) { toast('Add a photo to play'); addCatPhoto(null); return; } gameSheet({ nm: g === 'ko' ? 'Photo Knockout' : 'Showdown', prize: g === 'ko' ? '$25' : money(sdPrize()), low }); }; }
window.__needGo = () => {""")
R("if (!fighters().length) { gsNeedPhoto(); return; } window.__tnNew(g);", "if (!fighters().length) { window.__gfNeed(g); return; } window.__tnNew(g);")
# Photo Duel under 70: choose your photo there too
R("function gate() { const m = S.photos.filter(p => p.s && !p.heldBy).sort((a, b) => b.s.total - a.s.total)[0]; if (!m) return false;",
  "function gate() { const GF = S.photos.filter(p => p.s && !p.heldBy && !p.card).sort((a, b) => b.s.total - a.s.total), m = GF.find(p => p.id === window.__h2hMe) || GF[0]; if (!m) return false;")
R("onGo: () => { closeSheet(); window.__cash70(m); window.__needGo(); } });\n    return true; }",
  "onGo: () => { closeSheet(); window.__cash70(m); window.__needGo(); } });\n    window.__nmOf = alName; window.__pdDeco(GF, m, id => { window.__h2hMe = id; try { window.__snd('pop'); } catch (e) {} gate(); }, () => { closeSheet(); setTimeout(() => addCatPhoto(null), 260); }, ['', '']);\n    return true; }")
R("/Improve/.test(go) ? go :", "/Improve/.test(go) ? 'Improve to ' + CFG.QUALIFY :")
R("onGo: () => { closeSheet(); window.__cash70(m); window.__needGo(); } });", "onGo: () => { closeSheet(); window.__cash70(m); window.__toImp(m); } });")
JS = r"""<script>/* gameformat */ (() => {
  const SP = c => `<svg class="gf-s ${c}" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 0c1 8 4 11 12 12-8 1-11 4-12 12-1-8-4-11-12-12C8 11 11 8 12 0z" fill="#FFF3C4"/></svg>`, ARW = ' <svg class="rvd" viewBox="0 0 20 12" aria-hidden="true"><path d="M2.5 2.5l7.5 7 7.500-7" fill="none" stroke="currentColor" stroke-width="3.400" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  window.__frRow = (L, me, nm, pick, add) => { const C = document.querySelector('#sheetBody .du2.k-fr'); if (!C || C.querySelector('.pdr')) return; C.classList.add('spR');
    if (!me) { const f = C.querySelector('figure.a .du2-ph'); f.setAttribute('role', 'button'); f.setAttribute('aria-label', 'Add your photo'); f.onclick = add; return; }
    C.querySelector('.du2-v').insertAdjacentHTML('afterend', window.__phRow(L.map(p => ({ id: p.id, src: p.src, v: p.s.total, n: nm(p) })), me.id)); C.querySelectorAll('[data-pdp]').forEach(x => x.onclick = () => { if (x.dataset.pdp !== me.id) { try { window.__snd('pop'); } catch (e) {} pick(x.dataset.pdp); } }); C.querySelector('[data-pdadd]').onclick = add; window.__phShow(C); };
  const fm = C => { const q = x => C.querySelector(x), v = q('.du2-v'), go = q('.du2-go'), row = q('.du2-row'); if (!v || !go || !row) return; C.classList.add('gfm');
    const ban = q('.jn-b'), w = q('.du2-w'), l = ban ? ban.querySelector('small') : q('.du2-l'), lk = w && w.classList.contains('lk'), cup = !!ban || C.matches('.k-ko,.k-sd'), num = lk ? '' : (ban ? ban.querySelector('strong') : w.querySelector('b')).textContent.trim(), coin = C.classList.contains('co');
    const t = document.createElement('div'); t.className = 'gf-t'; const h = document.createElement('div'); h.className = 'gf-p' + (cup ? ' cup' : '') + (lk ? ' lk' : '');
    h.innerHTML = lk ? `<h3>${w.innerHTML}</h3><p></p>` : `<h3><span class="gf-i">${cup ? `<img src="${window.__cup}" alt="">` : coin ? D2c : D2n}${SP('a')}${SP('b')}</span>${cup ? '' : '<em>Win</em>'}<strong class="${num.length > 5 ? 's' : ''}">${num}</strong>${coin ? '<span class="gf-sr"> coins</span>' : ''}</h3><p></p>`; h.querySelector('p').textContent = l ? l.textContent : '';
    v.before(t); t.append(h, v); [ban, w, ban ? null : l].forEach(x => x && x.remove());
    const rv = q('figure.b [data-dxrv]'), nm = q('figure.b .du2-ph>b'); if (rv && nm && !nm.querySelector('.rvd')) { nm.insertAdjacentHTML('beforeend', ARW); const f = q('figure.b .du2-ph'); f.setAttribute('role', 'button'); f.setAttribute('tabindex', '0'); f.setAttribute('aria-label', 'Change rival'); f.style.cursor = 'pointer'; f.onclick = () => rv.click(); }
    const sp = row.querySelector('span'); if (sp) sp.remove(); row.classList.add('gf-h'); go.before(row); const wt = q('.gf-w'); if (wt) go.after(wt);
    if (C.matches('.k-ko')) { C.querySelectorAll('.du2-rib textPath').forEach(x => x.setAttribute('startOffset', '47%')); q('.du2-rib g').setAttribute('font-size', '98'); } C.classList.add(q('.du2-st') ? (q('.pdr') ? 'i1' : 'i2') : q('.du2-tg') && q('.pdr') ? 'i3' : 'i4'); if (window.__d2fit) window.__d2fit(); if (q('.pdr')) window.__phShow(C); };
  let D2c = '', D2n = ''; const run = () => { const C = document.querySelector('#sheetBody .du2:not(.gfm):not(.in)'); if (!C || !C.matches('.k-pd,.k-pr,.k-jd,.k-fr,.k-jn,.k-ko,.k-sd')) return; D2c = window.__D2.coin; D2n = window.__D2.note; try { fm(C); } catch (e) { console.error('gameformat', e); } };
  const sb = document.getElementById('sheetBody'); new MutationObserver(run).observe(sb, { childList: true });
  // one How to play card for every game
  const HOW = C => { const th = ((C.querySelector('.du2-how li') || {}).textContent || '').match(/picks an? (.+?) photo/), pz = (C.querySelector('.gf-p strong') || {}).textContent, k = ['pd', 'pr', 'jd', 'fr', 'ko', 'sd'].find(x => C.classList.contains('k-' + x));
    return { pd: [['Choose your photo', 'Your rival enters one too.'], ['Voters pick', '15 votes decide it.'], ['Most votes wins', 'The winner takes the prize.']],
      pr: [['Play the same board', '8 pairs, 12 turns each.'], ['Match more pairs', 'The most pairs wins.'], ['Tied?', 'Fewer turns wins, then the faster time.']],
      jd: [['See the same 10 pairs', 'Your rival sees them too.'], ['Pick the crowd’s favourite', 'The photo most voters chose.'], ['Get more right', 'Tied? The faster player wins.']],
      fr: [['Choose your photo', `Your friend picks ${th && th[1] !== 'any' ? 'a ' + th[1] : 'a'} photo too.`], ['Send the invite', 'They have 24 hours to accept.'], ['Most votes wins', 'Voters pick their favourite.']],
      ko: [['Choose your photo · $2', 'It starts when 16 have joined.'], ['Win each vote', '4 rounds of 1 v 1.'], [`Win all 4, get ${pz}`, 'The runner-up gets $2.20.']],
      sd: [['Choose your photo', 'It starts when 5 have joined.'], ['Voters pick', 'It takes about 15 minutes.'], ['Most votes wins', `The winner takes ${pz}.`]] }[k]; };
  window.addEventListener('click', e => { const b = e.target.closest && e.target.closest('.du2.gfm .gf-h [data-d2how]'); if (!b) return; e.preventDefault(); e.stopPropagation(); const C = b.closest('.du2'), st = HOW(C), ru = C.querySelector('.du2-how details p'); if (!st) return;
    const old = document.getElementById('jhw'); if (old) old.remove(); const d = document.createElement('div'); d.id = 'jhw'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-label', 'How to play');
    d.innerHTML = `<div class="jh-c"><h3>How to play</h3><ol>${st.map((x, i) => `<li><i>${i + 1}</i><span><b>${x[0]}</b><small>${x[1]}</small></span></li>`).join('')}</ol>${ru ? `<details class="gf-r"><summary>Full rules</summary><p>${ru.innerHTML}</p></details>` : ''}<button type="button">Got it</button></div>`;
    document.getElementById('shell').appendChild(d); const x = () => { d.classList.add('out'); setTimeout(() => d.remove(), 200); }; d.onclick = ev => { ev.stopPropagation(); if (ev.target === d || ev.target.closest('button')) x(); }; try { window.__snd('pop'); d.querySelector('button').focus({ preventScroll: true }); } catch (er) {} }, true);
})();</script>"""
P = "html:is(#cgA,#cgB,#cgC,#cgD,#cgE,#cgF,#cgG,#cgH,#cgQ,#cgR,#cgT,html) body:is(#cgI,#cgJ,#cgK,#cgL,#cgM,#cgN,#cgO,#cgP,#cgS,body) "
B = P + "#sheet#sheet#sheet#sheet#sheet.dxs:has(.du2.gfm)"; H = P + "#sheet#sheet#sheet .du2.gfm"; F = "font-family:Fraunces,Georgia,serif!important"; N = "'Nunito Sans',sans-serif"
css = (B + "{background:linear-gradient(rgba(3,20,92,.84),rgba(2,12,60,.93))!important;-webkit-backdrop-filter:blur(9px)!important;backdrop-filter:blur(9px)!important}" + B + "::before," + B + "::after{display:none!important}" + B + " #sheetBody{background:none!important}"
 + H + "{--im:172px;padding-top:0!important;background:#FFF6E6!important;border-color:#F9BC22!important}" + H + ".i1{--im:112px}" + H + ".i2{--im:140px}" + H + ".i3{--im:158px}"
 + H + " .gf-t{--x:calc(var(--im)/2 + 34px);margin:0 -14px;padding:42px 14px 1px;border-radius:26px 26px 0 0;background:linear-gradient(transparent calc(100% - var(--x) - 20px),#FFF3DC calc(100% - var(--x) + 34px),#FFF6E6),repeating-conic-gradient(from 0deg at 50% 92px,rgba(255,255,255,.055) 0 7deg,transparent 7deg 15deg),linear-gradient(#0A3CC4,#0B4BE0 45%,#0A3FC6)}"
 + H + ".i1 .gf-t{padding-top:36px}"
 + H + " .gf-p{text-align:center}" + H + " .gf-p h3{display:flex;align-items:center;justify-content:center;gap:9px;height:78px;margin:0;padding:0}" + H + ".i1 .gf-p h3{height:66px}"
 + H + " .gf-i{position:relative;display:block;flex:none}" + H + " .gf-i>img{display:block!important;position:static!important;width:62px!important;height:auto!important;margin:0!important;filter:drop-shadow(0 3px 4px rgba(0,10,60,.45))}" + H + " .cup .gf-i>img{width:92px!important}"
 + H + " .gf-s{position:absolute}" + H + " .gf-s.a{width:20px;height:20px;left:-22px;top:36px}" + H + " .gf-s.b{width:13px;height:13px;left:-6px;top:0}"
 + H + " .gf-p em{" + F + ";font-size:34px;line-height:1;font-weight:900;font-style:normal;color:#fff;text-shadow:0 2px 3px rgba(0,10,60,.4)}"
 + H + " .gf-p strong{" + F + ";font-size:64px;line-height:1.1;font-weight:900;letter-spacing:-1px;font-variant-numeric:lining-nums;padding-right:3px;background:linear-gradient(#FFE565 15%,#FFC91F 55%,#F5A800);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;filter:drop-shadow(0 2px 0 #B97900) drop-shadow(0 4px 4px rgba(0,10,60,.4))}" + H + " .gf-p strong.s{font-size:54px}" + H + ".i1 .gf-p strong{font-size:54px}"
 + H + " .gf-p p{margin:3px 0 0;font:900 18px/1.2 " + N + ";letter-spacing:-.1px;color:#fff}" + H + " .gf-p.lk h3{display:block;height:auto;padding:12px 0 2px;" + F + ";font-size:26px;line-height:1.15;font-weight:900;color:#fff}" + H + " .gf-p.lk h3 b{font:inherit;color:#FFD02E}" + H + " .gf-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}"
 + H + " .du2-v{margin:15px 0 10px!important;gap:6px!important;height:auto!important;min-height:0!important}" + H + ".i1 .du2-v{margin:10px 0 7px!important}" + H + " .du2-v figure{flex:1 1 0;min-width:0;max-width:none!important;width:auto!important;margin:0!important}" + H + " .du2-im{height:var(--im)!important}"
 + H + " .du2-ph{padding-bottom:11px!important;box-shadow:0 1px 2px rgba(20,20,60,.25),0 10px 16px -4px rgba(20,20,60,.45)!important}" + H + " .du2-u," + H + " .dp-chg{display:none!important}" + H + " .du2-vs{background:linear-gradient(#FF6B5E,#E93A30)!important}"
 + H + " .du2-ph>b," + H + " .du2-ph>b span{" + F + ";font-size:19px!important;font-weight:900!important;line-height:1.15!important;letter-spacing:0!important;font-variation-settings:'opsz' 20!important;color:#0B1550!important;-webkit-text-stroke:0!important;white-space:nowrap}" + H + " .du2-ph>b{display:block!important;text-align:center!important;margin:9px 0 0!important;padding:0!important}" + H + " .rvd{width:15px!important;height:10px!important;margin-left:4px;vertical-align:2px;color:#0B1550}"
 + H + " .jn-tr{width:21px!important;margin-left:5px;vertical-align:-3px}"
 + H + " .pdr-h{justify-content:center!important;margin:0!important}" + H + " .pdr-h>b{font-size:21px!important}"
 + H + " .du2-tg{margin-top:4px!important}" + H + ":not(:has(.pdr)) .du2-tg{margin-top:16px!important}" + H + " .du2-st{margin-top:10px!important}" + H + " .du2-dc{margin-top:8px!important}"
 + H + " .gf-h{justify-content:center!important;margin:9px 0 0!important}" + H + " .gf-h button{display:flex!important;align-items:center;gap:7px;margin:0;padding:6px 12px!important;border:0;background:none;box-shadow:none;font:900 18px/1 " + N + "!important;color:#1440D6!important}" + H + " .gf-h .du2-qi{width:24px;height:24px}" + H + " .du2-go{margin-top:6px!important}" + H + " .gf-w{margin:11px 0 -6px;text-align:center;font:800 16px/1.2 " + N + ";color:#0B1550}"
 + H + " .gf-16{position:absolute;inset:0;display:grid!important;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(5,minmax(0,1fr));gap:3px;background:#fff}" + H + " .gf-16 img{display:block;width:100%!important;height:100%!important;min-height:0;object-fit:cover;border-radius:4px!important}"
 + H + " .gf-4{position:absolute;inset:0;display:grid!important;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:5px;background:#fff}" + H + " .gf-4 i{display:grid;place-items:center;border-radius:6px;background:linear-gradient(#DCE9FF,#BCD3FF);" + F + ";font-size:36px;font-weight:900;font-style:normal;color:#1450D2}"
 + P + "#jhw .gf-r{margin:10px 0 0;text-align:center}" + P + "#jhw .gf-r summary{display:inline-block;padding:6px 10px;list-style:none;cursor:pointer;font:900 16px/1.2 " + N + ";color:#1440D6}" + P + "#jhw .gf-r summary::-webkit-details-marker{display:none}" + P + "#jhw .gf-r p{max-height:150px;overflow:auto;margin:4px 0 0;text-align:left;font:700 14.5px/1.35 " + N + ";color:#0B1550}"
 + "@media (max-width:380px){" + H + " .gf-p p{font-size:16.5px}" + H + " .du2-ph>b," + H + " .du2-ph>b span{font-size:17.5px!important}}")
i = s.rfind('</body>'); s = s[:i] + JS + '<style>/* gameformat css */' + css + '</style>' + s[i:]
open(dst, 'w', encoding='utf8').write(s); print('gameformat ok')
