"""One come-back pop for coins earned and photo grabs (Dec 25, 22:02 to 22:09, user: "Could we combine a photo grab with coins earned", "Find the grab a photo element we used earlier", "Yes. Make it fun"). Runs last.
usage: python3 comeback.py in.html out.html
- Replaces the daily pop, both "grabbed" screens, "Grab blocked!" and the full Photo Bank pop with one "While you were away" pop: the user's coin stack, a counting total and big photo rows.
- Grabbed: the raccoon from the reels peeks up, snatches the photo and holds it; the row turns red with the rival's name and a live countdown. Collect pays the coins, then the same button turns into "Win Milo back · Free" (or "Buy Milo back · 1,000" once the free one is used).
- Blocked: the raccoon peeks, the guard dog shield stamps down and he drops away.
- No coins: the coin part is left out. Closing with X or a link still pays the coins. At most two choices.
- Coins and votes shown always add up: photos that don't fit are in a "+2 more photos" line."""
import sys, os, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* comeback */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
AS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
B = lambda f: 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(AS, f), 'rb').read()).decode()
J = r"""/* comeback */
(() => {
  const STACK = '%STACK%', RAC = '%RAC%', COIN = '<i class="gm-coin" aria-hidden="true"></i>';
  const snd = (f, n) => { try { if (!navigator.userActivation || navigator.userActivation.hasBeenActive) window.__wReel[f](n); } catch (e) {} }, calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  const pn = t => `<i class="cbk-pn">${esc(t)}</i>`, pl = h => `<b class="cbk-pl">${esc(rvName(h))}</b>`;
  // the coins fly over the pop, which stays open for the win-back
  const burst = b => { if (calm()) return; try { const sh = document.getElementById('shell'), s = sh.getBoundingClientRect(), r = b.getBoundingClientRect(), L = document.createElement('div'); L.className = 'cbk-burst'; L.setAttribute('aria-hidden', 'true'); sh.appendChild(L); window.__coinOut(L, r.left - s.left + r.width / 2, r.top - s.top + r.height / 2, 14, s.width, s.height, null, 60); setTimeout(() => L.remove(), 2600); } catch (e) {} };
  // o: rows [{p, sub, c}], n coins, line, grab photo | null, blk {h, pid, src, nm} | null, pay(from), link {t, fn}
  window.__cbk = o => {
    const old = document.getElementById('dp'); if (old) old.remove();
    const g = o.grab, bk = !g && o.blk, n = o.n || 0, sp = g || bk, max = sp ? 2 : 3, rows = o.rows.slice(0, max), more = o.rows.slice(max), free = g && window.__ghCan && window.__ghCan(g.id), sn = t => t.length <= 11 ? t : '';
    const src = g ? g.src : bk ? bk.src : '', nm = g ? alName(g) : bk ? bk.nm : '';
    const d = document.createElement('div'); d.id = 'dp'; d.className = 'dpc cbk'; d.dataset.dpc = 1; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-label', 'While you were away');
    const rib = window.__dstRib('While you were away').replace(/id="(\w+)"/g, 'id="$1Cb"').replace(/#(\w+)\)/g, '#$1Cb)').replace(/href="#(\w+)"/g, 'href="#$1Cb"');
    const moreT = more.length ? `<p class="cbk-more">+${more.length} more photo${more.length === 1 ? '' : 's'} · ${COIN} +${more.reduce((a, x) => a + x.c, 0)}</p>` : '';
    d.innerHTML = `<div class="dp-in"><div class="dpc-rib">${rib}<button class="dpc-x" type="button" aria-label="Close">✕</button></div>
      ${n ? `<div class="cbk-top"><img src="${STACK}" alt=""><b><span data-n>+${n}</span><br><small>coin${n === 1 ? '' : 's'}</small></b></div><p class="cbk-line" data-line>${o.line}</p>` : '<div class="cbk-gap"></div>'}
      ${sp ? `<div class="cbk-sp ${n ? '' : 'big'}" data-sp><span class="cbk-t"><img class="cbk-ph" src="${src}" alt=""><span class="cbk-r"><img src="${RAC}" alt=""><img class="cbk-held" src="${src}" alt=""></span>${bk ? `<img class="cbk-dog" src="${(window.__reelArt || {}).shield || ''}" alt="">` : ''}</span><span class="cbk-x"><b data-a>${pn(nm)}</b><small data-b>Uh oh…</small></span></div>` : ''}
      <div class="cbk-rows">${rows.map((x, i) => `<div class="cbk-row" style="--i:${i}"><img src="${x.p.src}" alt=""><span><b>${esc(alName(x.p))}</b><small>${x.sub}</small></span><em>${COIN}+${x.c}</em></div>`).join('')}</div>${moreT}
      <button class="cbk-b" type="button"></button><button class="cbk-l" type="button"></button></div>`;
    d.querySelectorAll('textPath').forEach(x => { x.textContent = 'While you were away'; });
    document.getElementById('shell').appendChild(d);
    const q = x => d.querySelector(x), btn = q('.cbk-b'), lk = q('.cbk-l'), inn = q('.dp-in'); let paid = !n, shut = 0;
    const close = f => { if (shut) return; shut = 1; if (!paid) { paid = true; try { o.pay(btn); } catch (e) {} } d.classList.add('out'); setTimeout(() => { d.remove(); if (f) f(); }, 260); };
    const link = (t, f) => { lk.textContent = t || ''; lk.hidden = !t; lk.onclick = () => close(f); };
    const after = () => { // the coins are in: what's next
      if (g) { btn.className = 'cbk-b ' + (free ? 'blue' : ''); btn.textContent = free ? `Win ${sn(nm) || 'it'} back · Free` : `Buy ${sn(nm) || 'it'} back · 1,000`; btn.onclick = () => close(() => { try { window.__bbBuy(g.id, free ? 0 : 1); } catch (e) {} }); link('I’ll wait for the free return'); }
      else { btn.className = 'cbk-b blue'; btn.textContent = 'Keep voting'; btn.onclick = () => close(); link(''); } };
    if (n) { btn.textContent = `Collect ${n} coin${n === 1 ? '' : 's'}`; link(g ? '' : o.link && o.link.t, o.link && o.link.fn); if (g) { lk.hidden = false; lk.classList.add('ghost'); lk.textContent = ' '; }
      btn.onclick = () => { if (paid) return; paid = true; try { o.pay(btn); } catch (e) {} snd('win', 8);
        if (!g) { btn.disabled = true; setTimeout(() => close(), 520); return; }
        burst(btn); const L = q('[data-line]'); L.innerHTML = `<b class="cbk-ok">✓ ${n} coins collected</b>`; q('.cbk-top').classList.add('got'); btn.classList.add('flip'); setTimeout(() => { lk.classList.remove('ghost'); after(); { const go = btn.onclick, T0 = Date.now(); btn.onclick = () => { if (Date.now() - T0 > 500) go(); }; } /* a double tap never starts the win-back */ btn.classList.add('flop'); snd('stop', 2); const t = q('[data-sp]'); if (t) { t.classList.remove('hey'); void t.offsetWidth; t.classList.add('hey'); } }, 260); }; }
    else after();
    q('.dpc-x').onclick = () => close();
    // live countdown on the grabbed photo
    const left = () => { const ms = Math.max(0, (g.heldAt || Date.now()) + RH_MS - Date.now()), z = x => String(x).padStart(2, '0'); return [Math.floor(ms / 36e5), Math.floor(ms % 36e5 / 6e4), Math.floor(ms % 6e4 / 1e3)].map(z).join(':'); };
    const told = () => { const t = q('[data-sp]'); if (!t) return; if (g) { t.classList.add('red'); q('[data-a]').innerHTML = `${pl(g.heldBy)} grabbed ${pn(nm)}`; q('[data-b]').innerHTML = `Home free in <b class="cbk-cd">${left()}</b>`; const iv = setInterval(() => { const e = q('.cbk-cd'); if (!d.isConnected || !e) { clearInterval(iv); return; } e.textContent = left(); }, 1000); }
      else { t.classList.add('blu'); q('[data-a]').textContent = 'Grab blocked!'; q('[data-b]').innerHTML = `Your guard dog kept ${pn(nm)} from ${pl(bk.h)}`; } };
    // fit: drop to a smaller size on short phones
    const room = innerHeight - 8 - inn.getBoundingClientRect().top, H = inn.scrollHeight; if (H > room) inn.style.zoom = Math.max(.72, room / H).toFixed(3);
    if (calm()) { d.classList.add('calm', 'go'); if (sp) { q('[data-sp]').classList.add(g ? 'took' : 'saved'); told(); } return true; }
    // ---- the little scene ----
    const at = (ms, f) => setTimeout(() => { if (d.isConnected && !shut) f(); }, ms), t = q('[data-sp]'), N = q('[data-n]');
    requestAnimationFrame(() => d.classList.add('go')); rows.forEach((x, i) => at(420 + i * 130, () => snd('stop', i)));
    if (N) { const t0 = performance.now(), run = now => { if (!d.isConnected) return; const k = Math.min(1, Math.max(0, now - t0 - 250) / 800); N.textContent = '+' + Math.round(n * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(run); }; N.textContent = '+0'; requestAnimationFrame(run); setTimeout(() => { if (d.isConnected) N.textContent = '+' + n; }, 1300); }
    if (t) { const T = n ? 1150 : 600; at(T, () => { t.classList.add('peek'); snd('stop', 0); }); at(T + 620, () => t.classList.remove('peek'));
      if (g) { at(T + 900, () => { t.classList.add('snatch'); snd('spin'); }); at(T + 1180, () => { t.classList.add('took'); told(); snd('stop', 2); }); }
      else { at(T + 900, () => t.classList.add('peek')); at(T + 1250, () => { t.classList.remove('peek'); t.classList.add('saved'); told(); snd('stop', 2); }); at(T + 1450, () => snd('win', 4)); } }
    return true; };
  const per = p => GAL.BASE * galMult(p.s.total), vw = v => `${v} new vote${v === 1 ? '' : 's'}`, gal = { t: 'View my gallery', fn: () => { try { document.querySelector('#segStudio').click(); } catch (e) {} } };
  const line = (v, k) => `${v} vote${v === 1 ? '' : 's'} across ${k} photo${k === 1 ? '' : 's'}`, blkP = st => { const p = S.photos.find(x => x.id === st.pid) || S.photos.find(x => x.s && !x.card) || {}; return { h: st.h, src: st.src || p.src || '', nm: st.nm || (p.s ? alName(p) : 'your photo') }; };
  // first visit of a new day: overnight votes
  window.__cbkDay = (held, O, fly, st) => window.__cbk({ rows: O.list.map(x => ({ p: x.p, sub: vw(x.v), c: x.c })), n: O.coins, line: line(O.votes, O.list.length), grab: held || null, blk: st ? blkP(st) : null, pay: b => fly(O.coins, b), link: gal });
  // the Photo Bank, shared out by what each photo earns
  const bank = () => { const n = Math.floor(S.vgJar || 0); let H = []; try { H = jarHung().filter(p => p.s && !p.heldBy); } catch (e) {} if (!H.length) H = (S.photos || []).filter(p => p.s && !p.heldBy); if (!n || !H.length) return { n, rows: [], line: 'From your Photo Bank' };
    const w = H.map(p => per(p) * Math.max(.5, 1 + (p.s.total - 55) / 15)), W = w.reduce((a, b) => a + b, 0); let l = n; const rows = H.map((p, i) => { const c = i === H.length - 1 ? l : Math.min(l, Math.round(n * w[i] / W)); l -= c; return { p, c, sub: `${per(p)} coins per vote` }; }).filter(x => x.c > 0).sort((a, b) => b.c - a.c);
    return { n, rows, line: 'From your Photo Bank' }; };
  const payBank = () => { try { jarCollect(); } catch (e) {} };
  window.__cbkBank = low => { const b = bank(); if (!b.n) return false; return window.__cbk({ ...b, line: 'Your Photo Bank is full', pay: payBank, link: low ? { t: `Improve ${alName(low).length <= 14 ? alName(low) : 'a photo'} to 70`, fn: () => { S.cur = low.id; try { TU_GAL = false; } catch (e) {} save(); go('studio'); try { renderStudio(); } catch (e) {} } } : gal }); };
  // later the same day: a grab, or a grab the guard dog stopped
  setTimeout(() => { const _a = awayPop; awayPop = function () { const N = S.awayNews, st = N && N.st, ok = s => { const e = $(s); return e && e.classList.contains('on'); };
    if (!st || N.shown || !S.user || !((st.raid && st.photo) || st.blocked) || $('#panes').dataset.at !== 'judge' || ok('#coach') || ok('#sheet') || ok('#flow') || document.querySelector('#dp, .jb-pop, #alp, #fv')) return st && !N.shown && document.querySelector('#dp') ? undefined : _a.apply(this, arguments);
    const p = st.photo && S.photos.find(x => x.id === st.pid && x.heldBy && x.s); if (st.photo && !p) return _a.apply(this, arguments);
    N.shown = 1; save(); window.__cbk({ ...bank(), grab: p || null, blk: p ? null : blkP(st), pay: payBank, link: gal }); }; }, 0);
})();

""".replace('%STACK%', B('coinstack.webp')).replace('%RAC%', B('raccoon_cut.webp'))
R("// ---- first login of the day ----\n(() => {", J + "// ---- first login of the day ----\n(() => {")
R("const O = overnight(hrs); if (!O.list.length && !raidedP) return false;", "const O = overnight(hrs); if (!O.list.length && !raidedP) return false; if (window.__cbkDay) { const bk = window.__cbkSt; window.__cbkSt = null; return window.__cbkDay(raidedP, O, fly, bk); }")
R("S.dayPop = TODAY(); if (S.awayNews) S.awayNews.shown = 1; save();", "S.dayPop = TODAY(); { const N = S.awayNews; window.__cbkSt = N && !N.shown && N.st && N.st.blocked ? N.st : null; } if (S.awayNews) S.awayNews.shown = 1; save();")
R("    if (document.querySelector('.jb-pop')) return true;\n", "    if (document.querySelector('.jb-pop, #dp')) return true;\n    if (window.__cbkBank) { const Q0 = CFG.QUALIFY || 70, F = (S.photos || []).filter(x => x.s && !x.heldBy && !x.card); return window.__cbkBank(F.some(x => x.s.total >= Q0) ? null : F.sort((x, y) => y.s.total - x.s.total)[0]); }\n")
P = 'html:is(#ckA,#ckB,#ckC,#ckD,#ckE,#ckF,#ckG,html) body:is(#ckH,#ckI,#ckJ,#ckK,#ckL,#ckM,#ckN,body)'
C = """
@ #dp.cbk .dp-in{background:linear-gradient(#FFFBF1,#FDF1DA)!important;padding-bottom:12px!important;height:auto!important;max-height:none!important;overflow:visible!important}
@ #dp.cbk .cbk-top{display:flex;align-items:center;justify-content:center;gap:12px;padding-top:72px}
@ #dp.cbk .cbk-top img{width:152px;display:block;filter:drop-shadow(0 5px 5px rgba(120,80,0,.25));animation:cbStk .55s .1s cubic-bezier(.3,1.7,.5,1) backwards}
@ #dp.cbk .cbk-top b{min-width:120px;font:900 50px/.95 Fraunces,serif;font-variation-settings:'opsz' 9;color:#14213D;text-align:left}
@ #dp.cbk .cbk-top small{font:900 38px/1 Fraunces,serif;font-variation-settings:'opsz' 9}
@ #dp.cbk .cbk-top.got img{animation:cbGot .5s ease-out}
@ .cbk-burst{position:absolute;inset:0;z-index:99999;pointer-events:none;overflow:hidden}
@ #dp.cbk .cbk-line{margin:5px 0 9px;text-align:center;font:800 18px/1.25 "Nunito Sans",sans-serif;color:#1E2F55}
@ #dp.cbk .cbk-ok{color:#16803C}
@ #dp.cbk .cbk-gap{height:84px}
@ #dp.cbk .cbk-row,@ #dp.cbk .cbk-sp{display:flex;align-items:center;gap:12px;margin:0 0 8px;border-radius:18px;background:#FFFDF7;border:2px solid #EFDFBE;box-shadow:0 2px 0 #E9D6AE;box-sizing:border-box}
@ #dp.cbk .cbk-row{padding:6px 14px 6px 6px;animation:cbRow .42s calc(.36s + var(--i) * .13s) cubic-bezier(.3,1.5,.5,1) backwards}
@ #dp.cbk .cbk-row>img{width:98px;height:70px;flex:none;border-radius:13px;object-fit:cover;object-position:50% 35%;display:block}
@ #dp.cbk .cbk-row span{flex:1;min-width:0;text-align:left}
@ #dp.cbk .cbk-row span b,@ #dp.cbk .cbk-pn{font-family:Fraunces,serif;font-style:italic;font-weight:900;color:#8E2530}
@ #dp.cbk .cbk-row span b{display:block;font-size:20px;line-height:1.1;overflow-wrap:anywhere}
@ #dp.cbk .cbk-row small{display:block;margin-top:3px;font:800 15px/1.2 "Nunito Sans",sans-serif;color:#1E2F55}
@ #dp.cbk .cbk-row em{display:flex;align-items:center;gap:5px;padding-left:11px;border-left:2px solid #E9C36B;font:900 23px/1.4 "Nunito Sans",sans-serif;color:#14213D;white-space:nowrap}
@ #dp.cbk .cbk-row em .gm-coin{width:22px;height:22px}
@ #dp.cbk .cbk-more{display:flex;align-items:center;justify-content:center;gap:5px;margin:0 0 8px;font:800 16px/1.2 "Nunito Sans",sans-serif;color:#1E2F55}
@ #dp.cbk .cbk-more .gm-coin{width:17px;height:17px}
@ #dp.cbk .cbk-sp{position:relative;padding:8px 12px 8px 8px;transition:background .25s,border-color .25s,box-shadow .25s;animation:cbRow .42s .24s cubic-bezier(.3,1.5,.5,1) backwards}
@ #dp.cbk .cbk-sp.red{background:#FFE9E2;border-color:#F0705A;box-shadow:0 2px 0 #CF4E3A;animation:cbShk .42s ease-out}
@ #dp.cbk .cbk-sp.blu{background:#E8F0FF;border-color:#5B86E0;box-shadow:0 2px 0 #3E66BE;animation:cbShk .32s ease-out}
@ #dp.cbk .cbk-t{position:relative;flex:none;width:104px;height:100px;border-radius:15px;clip-path:inset(-26px -10px 0 -10px round 0 0 15px 15px)}
@ #dp.cbk .cbk-ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 35%;border-radius:15px;transform-origin:49% 78%;transition:transform .3s cubic-bezier(.5,0,.6,1),opacity .08s .24s}
@ #dp.cbk .cbk-r{position:absolute;left:0;bottom:-3px;width:104px;height:105px;transform:translateY(112%);transition:transform .3s cubic-bezier(.3,1.5,.5,1)}
@ #dp.cbk .cbk-r>img:first-child{width:104px;height:105px;display:block;filter:drop-shadow(0 2px 3px rgba(20,30,60,.35))}
@ #dp.cbk .cbk-held{position:absolute;left:32px;top:71.500px;width:41.500px;height:21.500px;object-fit:cover;object-position:50% 34%;transform:rotate(-11.500deg);opacity:0;border-radius:1px}
@ #dp.cbk .peek .cbk-r{transform:translateY(58%)}
@ #dp.cbk .snatch .cbk-r,@ #dp.cbk .took .cbk-r{transform:none}
@ #dp.cbk .snatch .cbk-ph{transform:scale(.36) rotate(-11deg);opacity:0}
@ #dp.cbk .took .cbk-ph{opacity:0}
@ #dp.cbk .snatch .cbk-held,@ #dp.cbk .took .cbk-held{opacity:1}
@ #dp.cbk .took .cbk-t::before{content:"";position:absolute;inset:0;border-radius:15px;background:linear-gradient(#FFD9A0,#F9A98F)}
@ #dp.cbk .took .cbk-r{animation:cbHeh 2.6s .5s ease-in-out infinite}
@ #dp.cbk .hey.took .cbk-r{animation:cbHey .7s ease-out,cbHeh 2.6s .9s ease-in-out infinite}
@ #dp.cbk .cbk-dog{position:absolute;right:-6px;bottom:0;width:66px;height:66px;object-fit:cover;border-radius:15px;border:3px solid #fff;box-shadow:0 0 0 2px #E9B23C,0 3px 8px rgba(0,0,0,.35);opacity:0;box-sizing:border-box}
@ #dp.cbk .saved .cbk-dog{opacity:1;animation:cbStp .34s cubic-bezier(.3,1.6,.5,1)}
@ #dp.cbk .cbk-x{flex:1;min-width:0;text-align:left}
@ #dp.cbk .cbk-x>b{display:block;font:900 20px/1.15 Fraunces,serif;font-variation-settings:'opsz' 9;color:#14213D}
@ #dp.cbk .cbk-x>b .cbk-pn{font-size:inherit}
@ #dp.cbk .cbk-x>small{display:block;margin-top:5px;font:800 15px/1.3 "Nunito Sans",sans-serif;color:#1E2F55}
@ #dp.cbk .cbk-pl{color:#2D4E86;font-weight:900}
@ #dp.cbk .cbk-cd{font:900 19px/1 Fraunces,serif;font-variant-numeric:tabular-nums;color:#14307E}
@ #dp.cbk .cbk-b{position:relative;display:block;width:100%;height:62px;margin:12px 0 6px;padding:0 10px 3px;border:0;border-radius:99px;background:linear-gradient(#FFE38A,#FFC93C 55%,#F2A818);box-shadow:inset 0 0 0 2px #E8A21A,0 6px 0 #C47E0C,0 12px 18px -8px rgba(160,100,0,.55);font:900 24px/1 Fraunces,serif;font-variation-settings:'opsz' 9;color:#14213D;white-space:nowrap;cursor:pointer}
@ #dp.cbk .cbk-b::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:13px;border-radius:99px;background:rgba(255,255,255,.5);pointer-events:none}
@ #dp.cbk .cbk-b.blue{background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5);box-shadow:inset 0 0 0 2px #1C45B5,0 6px 0 #123289,0 12px 18px -8px rgba(15,40,120,.5);color:#fff;text-shadow:0 2px 0 rgba(10,30,90,.35)}
@ #dp.cbk .cbk-b:active{transform:translateY(3px)}
@ #dp.cbk .cbk-b.flip{animation:cbFlip .26s ease-in forwards}
@ #dp.cbk .cbk-b.flop{animation:cbFlop .5s cubic-bezier(.3,1.6,.5,1)}
@ #dp.cbk .cbk-l{display:block;margin:0 auto;padding:10px 14px;min-height:44px;border:0;background:none;font:800 17px/1.2 "Nunito Sans",sans-serif;color:#2455C4;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
@ #dp.cbk .cbk-l[hidden]{display:none}
@ #dp.cbk .cbk-l.ghost{visibility:hidden}
@ #dp.cbk.calm *{animation:none!important;transition:none!important}
%k cbStk{from{transform:scale(.3) rotate(-14deg);opacity:0}}
%k cbGot{40%{transform:scale(1.16) rotate(4deg)}}
%k cbRow{from{transform:translateX(60px);opacity:0}}
%k cbShk{20%{transform:translateX(-7px) rotate(-1deg)}45%{transform:translateX(6px) rotate(.8deg)}70%{transform:translateX(-3px)}}
%k cbHeh{0%,62%,100%{transform:none}70%{transform:translateY(-3px) rotate(-3deg)}78%{transform:translateY(0) rotate(2deg)}86%{transform:translateY(-3px) rotate(-3deg)}}
%k cbHey{30%{transform:translateY(-12px) rotate(-6deg)}60%{transform:translateY(2px) rotate(4deg)}}
%k cbStp{from{transform:scale(2.4) rotate(16deg);opacity:0}}
%k cbFlip{to{transform:rotateX(88deg)}}
%k cbFlop{from{transform:rotateX(-88deg) scale(.96)}to{transform:none}}
""".replace('@ ', P + ' ').replace('%k', '@keyframes')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* comeback css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('comeback ok')
