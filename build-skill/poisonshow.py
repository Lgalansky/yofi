"""Pairs Duel: Poison and Reverse get their own moment (Dec 29, 15:05, screenshot, "I did not see his points reduce. Then he reversed it on me but it was too quick I missed it all"). Runs last, after duelopen.py.
usage: python3 poisonshow.py in.html out.html
- The board stops and a stage opens: you and your rival side by side, each with a turn count. The bottle flies slowly, the count drops one turn at a time where you can watch it, and the result waits for a tap on "Keep playing".
- A Reverse is played in clear steps: the bottle stops, "David has a Reverse!" is held, the arrows spin, it flies back, your count drops.
- You get 8 seconds (was 5.6) to send a rival's Poison back.
- The rival's turns now show under their name on the score bar and stay reduced. Replaces the small -2 badge."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* poisonshow css */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("<b>${esc(r.n)}</b>${o.wait ? '<span class=\"rv-av pp-you\">?</span>' : av(o.h)}</div>`\n", "<b class=\"pp-rn\">${esc(r.n)}<small data-rt>12 turns</small></b>${o.wait ? '<span class=\"rv-av pp-you\">?</span>' : av(o.h)}</div>`\n")
i = s.index("    // the bottle\n    const spot = k =>"); j = s.index("    // cash: the cards of both players are settled when the result is in", i)
new = r"""    // the moment: a stage over the board, one step at a time, and it waits for a tap (poisonshow)
    const X = q => el('.pxs ' + q), wait = (ms, f) => setTimeout(() => { if (G && el('.pxs')) f(); }, ms), RT = () => G.pr ? 10 : 12;
    const pips = (n, of) => [...Array(of)].map((_, k) => `<i class="${k < n ? 'on' : ''}"></i>`).join('');
    function open(t) { const d = document.getElementById('pp'), im = !G.wait && (window.__RVIMG || {})[G.h], u = S.user && S.user.pic, L = (S.user && S.user.h || 'Y').charAt(0).toUpperCase(); G.hold = 1; G.p0 = Date.now(); d.scrollTop = 0;
      const col = (k, n, p, c, w) => `<div class="pxs-p ${k}"><span class="pxs-f">${p}<b>${n}</b></span><strong>${c}</strong><small>${w}</small><u>${pips(c, 12)}</u></div>`;
      d.insertAdjacentHTML('beforeend', `<div class="pxs" role="dialog" aria-live="polite"><div class="pxs-r">${window.__dstRib(t)}</div><div class="pxs-c"><div class="pxs-v">${col('me', 'You', u ? `<img src="${u}" alt="">` : `<em>${L}</em>`, G.turns, 'turns left')}<i class="pxs-x">VS</i>${col('th', G.wait ? 'Your match' : nmOf(), im ? `<img src="${im}" alt="">` : '<em>?</em>', RT(), 'turns')}</div><div class="pxs-a"></div></div></div>`); }
    const say = (tone, k, h, p, cta, gold) => { const a = X('.pxs-a'); if (!a) return null; a.className = 'pxs-a ' + tone; a.innerHTML = `<img src="${DC().IM[k]}" alt=""><div><h4>${h}</h4><p>${p}</p></div>${cta ? `<button type="button" class="pxs-b${gold ? ' gold' : ''}">${cta}</button>` : ''}`; return a.querySelector('.pxs-b'); };
    const shut = () => { const x = el('.pxs'); if (!x || !G) return; x.remove(); G.hold = 0; if (G.t0 && G.p0) { G.t0 += Date.now() - G.p0; G.p0 = 0; } const d = document.getElementById('pp'), rt = el('[data-rt]'); if (rt && G.pr) { rt.textContent = '10 turns'; rt.classList.add('cut'); } bar(); meter(d); ends(); };
    const end = (tone, k, h, p) => { const b = say(tone, k, h, p, 'Keep playing'); if (b) b.onclick = shut; };
    const spot = k => { const o = el('.pxs').getBoundingClientRect(); if (k === 'mid') { const r = X('.pxs-x').getBoundingClientRect(); return [r.left - o.left + r.width / 2, r.top - o.top + r.height / 2]; } const r = X(`.pxs-p.${k} .pxs-f`).getBoundingClientRect(); return [r.left - o.left + r.width / 2, r.top - o.top + r.height * .45]; };
    function fly(from, to, cb) { const d = el('.pxs'); if (!d) return; let e = d.querySelector('.px-fly'); const A = e ? e._at : spot(from), Z = spot(to), dir = Z[0] < A[0] ? -1 : 1, big = !!e; if (!e) { e = document.createElement('span'); e.className = 'px-fly'; e.innerHTML = `<img src="${DC().IM.bt}" alt="">`; d.appendChild(e); } e._at = Z; e.classList.remove('hang'); e.style.left = Z[0] + 'px'; e.style.top = Z[1] + 'px'; try { DC().snd('fly'); } catch (x) {}
      if (calm() || !e.animate) { cb(); return; } const dx = A[0] - Z[0], dy = A[1] - Z[1], K = []; for (let i = 0; i <= 20; i++) { const t = i / 20, q = t * t * (3 - 2 * t), z = big ? 1.35 : Math.min(1.35, .3 + t * 4); K.push({ offset: t, transform: `translate(${dx * (1 - q)}px,${dy * (1 - q) - Math.sin(Math.PI * q) * 80}px) rotate(${dir * 360 * q}deg) scale(${z.toFixed(2)})` }); }
      const dr = setInterval(() => { if (!e.isConnected) { clearInterval(dr); return; } const b = e.getBoundingClientRect(), o = d.getBoundingClientRect(), g = document.createElement('i'); g.className = 'px-d'; g.style.left = b.left - o.left + 'px'; g.style.top = b.top - o.top + 'px'; d.appendChild(g); g.animate([{ transform: 'scale(1)', opacity: .9 }, { transform: 'translateY(40px) scale(.3)', opacity: 0 }], { duration: 560, fill: 'forwards' }).onfinish = () => g.remove(); }, 55);
      e.animate(K, { duration: 1250, easing: 'linear' }).onfinish = () => { clearInterval(dr); if (to === 'mid') e.classList.add('hang'); cb(); }; }
    // it lands: a splash, then the count drops one turn at a time
    function smash(who, cb) { const d = el('.pxs'); if (!d) return; const e = d.querySelector('.px-fly'), x = e ? e._at : spot(who), h = X('.pxs-p.' + who); if (e) e.remove(); try { DC().snd('smash'); } catch (z) {} buzz(60);
      h.querySelector('.pxs-f').insertAdjacentHTML('beforeend', '<span class="pxs-h"><svg viewBox="0 0 200 200" aria-hidden="true"><path d="M100 22c12 0 13 24 24 27s28-17 36-8-9 25-4 36 31 9 31 21-24 12-29 23 14 28 5 36-26-8-37-4-12 30-25 30-14-23-26-28-27 14-35 5 9-24 5-35-32-12-32-24 25-11 30-22-15-27-6-35 25 9 36 4 14-26 27-26z" fill="#46D52A"/></svg><i>−2</i></span>');
      if (!calm() && h.animate) { h.animate([{ transform: 'none' }, { transform: 'translate(-8px,3px)' }, { transform: 'translate(8px,-3px)' }, { transform: 'translate(-4px,2px)' }, { transform: 'none' }], 420);
        for (let i = 0; i < 16; i++) { const g = document.createElement('i'), a = i / 16 * 6.283, q = 50 + (i % 4) * 20; g.className = 'px-d'; g.style.left = x[0] + 'px'; g.style.top = x[1] + 'px'; d.appendChild(g); g.animate([{ transform: 'scale(1.5)', opacity: 1 }, { transform: `translate(${Math.cos(a) * q}px,${Math.sin(a) * q + 26}px) scale(.3)`, opacity: 0 }], { duration: 700 + i * 15, easing: 'cubic-bezier(.1,.7,.4,1)', fill: 'forwards' }).onfinish = () => g.remove(); } }
      const n = h.querySelector('strong'), w = h.querySelector('small'), u = h.querySelectorAll('u i'), to = who === 'me' ? G.turns : RT(); let v = +n.textContent; h.classList.add('hit');
      const drop = () => { if (v <= to) { wait(500, cb); return; } v--; n.textContent = v; if (u[v]) u[v].className = 'gone'; if (v === 1) w.textContent = who === 'me' ? 'turn left' : 'turn'; try { window.__snd('tick', v % 4); } catch (z) {} if (!calm() && n.animate) n.animate([{ transform: 'scale(1.5)' }, { transform: 'none' }], 320); wait(650, drop); }; wait(700, drop); }
    function spin(cb) { const d = el('.pxs'), e = d && d.querySelector('.px-fly'); if (!e || calm() || !e.animate) { cb(); return; } try { DC().snd('rev'); } catch (z) {} buzz([15, 30, 15]); const w = document.createElement('span'); w.className = 'px-sp'; w.style.left = e._at[0] + 'px'; w.style.top = e._at[1] + 'px'; w.innerHTML = DC().svg('rev'); d.appendChild(w);
      w.querySelector('svg').animate([{ transform: 'rotate(-90deg) scale(0)', opacity: 0 }, { transform: 'rotate(40deg) scale(1.15)', opacity: 1, offset: .3 }, { transform: 'rotate(420deg) scale(1)', opacity: 1, offset: .8 }, { transform: 'rotate(620deg) scale(1.5)', opacity: 0 }], { duration: 1300, fill: 'both' }); setTimeout(cb, 1150); setTimeout(() => w.remove(), 1320); }
    const left = () => `You have ${G.turns} turn${G.turns === 1 ? '' : 's'} left.`;
    function hitMe() { if (!G) return; G.pm = 1; for (let k = 0; k < 2 && G.turns > 0; k++) { G.turns--; G.used++; G.hist.push(G.got.size); } G.note = 'Poison took 2 turns off you'; const d = document.getElementById('pp'); if (d) meter(d); }
    function hitThem() { G.pr = 1; G.note = `Poison took 2 turns off ${N()}`; }
    // I use it
    function send() { spend('psn'); G.used1 = 1; open('Poison!'); say('grn', 'psn', 'Poison away!', `${G.wait ? 'Your match' : N()} is about to lose 2 turns.`);
      if (G.wait) { G.note = 'Poison sent to your match'; wait(500, () => fly('me', 'th', () => { G.pr = 1; smash('th', () => { G.pr = 0; end('grn', 'psn', 'It’s a hit!', 'If they have a Reverse, you’ll see it in the result.'); }); })); return; }
      const rv = chance('__dcRr', G.cash ? .5 : .2) && (!G.cash || G.had.rev);
      if (!rv) { hitThem(); wait(500, () => fly('me', 'th', () => smash('th', () => end('grn', 'psn', `${N()} loses 2 turns!`, `That’s 2 fewer turns to find pairs.`)))); return; }
      wait(500, () => fly('me', 'mid', () => { say('pur', 'rev', `${N()} has a Reverse!`, 'Your Poison is coming back.'); wait(1700, () => spin(() => { hitMe(); G.note = `${N()} sent your Poison back`; fly('mid', 'me', () => smash('me', () => end('pur', 'rev', 'You lose 2 turns', left()))); })); })); }
    // a rival uses it
    function turn() { if (!G.plan || G.used < G.plan || G.used1 || G.got.size === G.pairs || G.turns < 3) return false; G.plan = 0; G.used1 = 1; G.hold = 1; setTimeout(attack, 1000); return true; }
    function attack() { if (!G) return; const D = DC(), mine = own('rev') > 0, can = mine || (G.coin && D.can()); let done = 0; open('Poison!');
      const land = from => { hitMe(); fly(from, 'me', () => smash('me', () => end('grn', 'psn', 'You lose 2 turns', left()))); };
      say('grn', 'psn', `${N()} sent Poison!`, can ? 'You can send it back.' : 'You have no Reverse to stop it.');
      if (!can) { wait(900, () => land('th')); return; }
      const miss = () => { if (done || !G) return; done = 1; say('grn', 'psn', 'Too late!', 'The Poison is coming.'); land('mid'); };
      wait(500, () => fly('th', 'mid', () => { const b = say('pur', 'rev', 'Send it back?', `${N()} loses 2 turns instead of you.`, mine ? 'Send it back' : `Reverse · ${D.CO()}${D.PRICE}`, 1); if (!b) return; b.classList.add('tick');
        const back = () => { if (done || !G) return; if (!mine && !D.buy('rev', b)) { miss(); return; } done = 1; clearTimeout(tm); spend('rev'); hitThem(); say('pur', 'rev', 'Sent back!', `${N()} is about to lose 2 turns.`); spin(() => fly('mid', 'th', () => smash('th', () => end('pur', 'rev', `${N()} loses 2 turns!`, `That’s 2 fewer turns to find pairs.`)))); }, tm = setTimeout(mine ? back : miss, 8000); b.onclick = back; })); }
"""
s = s[:i] + new + s[j:]
# the old small panel is not used any more
i = s.index("    const panel = (cls, k, h, p, cta) => { const f = el('[data-pxb]')"); j = s.index("\n", i); s = s[:i] + s[j+1:]
css = """
@ #pp .pp-score>b.pp-rn{display:flex!important;flex-direction:column;align-items:flex-end;line-height:1.05}
@ #pp .pp-score>b.pp-rn small{display:block!important;margin-top:3px;font:800 13px/1 "Nunito Sans",sans-serif!important;color:#C9D8FF!important;white-space:nowrap}
@ #pp .pp-score>b.pp-rn small.cut{color:#7CF25A!important}
@ #pp .pxs{position:absolute;inset:0;z-index:40;box-sizing:border-box;padding:62px 14px 14px;overflow:hidden;background:repeating-conic-gradient(from 0deg at 50% 38%,rgba(255,255,255,.09) 0 8deg,transparent 8deg 16deg),linear-gradient(#3E74E8,#1C45B5);animation:pxsI .22s ease-out both;display:block;text-align:center}
@keyframes pxsI{from{opacity:0}to{opacity:1}}
@ #pp .pxs-r{position:absolute;left:26px;right:26px;top:14px;z-index:3;pointer-events:none}
@ #pp .pxs-r svg{display:block;width:100%;height:auto;overflow:visible}
@ #pp .pxs-c{position:relative;box-sizing:border-box;padding:46px 14px 14px;border-radius:30px;background:#FCEFD9;border:4px solid #F6C54D;box-shadow:0 8px 20px rgba(8,25,80,.35)}
@ #pp .pxs-v{position:relative;display:flex;justify-content:space-between;gap:12px}
@ #pp .pxs-p{flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center}
@ #pp .pxs-f{position:relative;display:block;width:100%;max-width:158px;box-sizing:border-box;padding:7px 7px 0;border-radius:12px;background:#fff;box-shadow:0 5px 12px rgba(20,35,80,.28)}
@ #pp .pxs-p.me .pxs-f{transform:rotate(-3deg)} @ #pp .pxs-p.th .pxs-f{transform:rotate(3deg)}
@ #pp .pxs-f>img,@ #pp .pxs-f>em{display:grid!important;place-items:center;width:100%!important;height:132px!important;max-width:none!important;border-radius:8px;object-fit:cover;object-position:50% 25%;background:linear-gradient(#6F9BFF,#2A56C8);color:#FFE27A!important;font:900 64px/1 Fraunces,Georgia,serif!important}
@ #pp .pxs-f>b{display:block;padding:7px 0 8px;text-align:center!important;width:100%;color:#14213D!important;font:900 18px/1 Fraunces,Georgia,serif!important;white-space:nowrap}
@ #pp .pxs-x{position:absolute;left:50%;top:72px;z-index:2;display:grid!important;place-items:center;width:46px;height:46px;margin-left:-23px;border-radius:50%;background:#EE5A45;border:3px solid #fff;box-sizing:border-box;color:#fff!important;font:900 17px/1 Fraunces,Georgia,serif!important;font-style:normal!important}
@ #pp .pxs-p>strong{display:block;margin-top:14px;font:italic 900 58px/1 Fraunces,Georgia,serif!important;color:#1463F3!important;text-shadow:0 2px 0 #0B3FB4}
@ #pp .pxs-p.th>strong{color:#7B35D8!important;text-shadow:0 2px 0 #4A1794}
@ #pp .pxs-p.hit>strong{color:#2E9E17!important;text-shadow:0 2px 0 #17600A}
@ #pp .pxs-p>small{display:block!important;margin-top:2px;color:#14213D!important;font:900 17px/1.2 "Nunito Sans",sans-serif!important}
@ #pp .pxs-p>u{display:grid;grid-template-columns:repeat(6,1fr);gap:5px;width:100%;max-width:150px;margin-top:9px;text-decoration:none}
@ #pp .pxs-p>u i{display:block;height:9px;border-radius:5px;background:#D9D3C6} @ #pp .pxs-p>u i.on{background:#2F6BE8} @ #pp .pxs-p.th>u i.on{background:#8B49E0} @ #pp .pxs-p>u i.gone{background:#fff;box-shadow:inset 0 0 0 2px #46D52A;animation:pxsG .5s ease-out}
@keyframes pxsG{from{transform:scale(1.8)}to{transform:none}}
@ #pp .pxs-h{position:absolute;left:0;right:0;top:0;height:145px;z-index:2;display:grid!important;place-items:center;animation:pxsG .3s ease-out}
@ #pp .pxs-h svg{position:absolute;inset:0;width:100%;height:100%;opacity:.92}
@ #pp .pxs-h i{position:relative;padding:7px 15px;border-radius:14px;background:#17700C;border:3px solid #fff;color:#fff!important;font:900 28px/1 Fraunces,Georgia,serif!important;font-style:normal!important}
@ #pp .pxs-a{display:grid;grid-template-columns:74px 1fr;align-items:center;column-gap:14px;align-content:center;min-height:196px;box-sizing:border-box;margin-top:16px;padding:12px 14px 16px;border-radius:20px;background:#E2F6D6;border:2px solid #A9DE8E;text-align:left}
@ #pp .pxs-a.pur{background:#EDE0FF;border-color:#C6A2F5}
@ #pp .pxs-a>img{width:74px!important;height:auto!important;max-width:none!important;display:block}
@ #pp .pxs-a h4{margin:0!important;color:#14213D!important;font:900 21px/1.12 Fraunces,Georgia,serif!important;letter-spacing:0!important} @ #pp .pxs-a p{margin:6px 0 0!important;color:#14213D!important;font:700 17px/1.25 "Nunito Sans",sans-serif!important} @ #pp .pxs-a em{font-style:normal!important;color:#2D4E86!important}
@ #pp .pxs-b{position:relative;overflow:hidden;grid-column:1/-1;height:54px;margin-top:12px;border:0;border-radius:99px;font:900 22px/1 Fraunces,Georgia,serif!important;color:#fff!important;background:linear-gradient(#3E8BFF,#1450E6 52%,#0A35C2)!important;box-shadow:inset 0 2px 0 rgba(255,255,255,.4),0 4px 0 #08267E!important;display:flex;align-items:center;justify-content:center;gap:6px}
@ #pp .pxs-b.gold{color:#0B1550!important;background:linear-gradient(#FFE57A,#FFCB24 55%,#FFB800)!important;box-shadow:inset 0 2px 0 rgba(255,255,255,.55),0 4px 0 #C5860F!important}
@ #pp .pxs-b img{width:24px!important;height:24px!important}
@ #pp .pxs-b.tick::after{content:"";position:absolute;left:0;bottom:0;height:6px;width:100%;background:#7B35D8;transform-origin:0 50%;animation:pxsT 8s linear both}
@keyframes pxsT{to{transform:scaleX(0)}}
@media (max-height:740px){ @ #pp .pxs-f>img,@ #pp .pxs-f>em{height:104px!important} @ #pp .pxs-h{height:116px} @ #pp .pxs-x{top:56px} @ #pp .pxs-p>strong{margin-top:10px;font-size:48px!important} @ #pp .pxs-a{margin-top:12px;min-height:190px} }
"""
P = 'html:is(#psA1,#psB1,#psC1,#psD1,#psI1,#psJ1,#psM1,#psO1,#psQ1,#psS1,#psU1,#psW1,#psY1,html) body:is(#psE1,#psF1,#psG1,#psH1,#psK1,#psL1,#psN1,#psR1,#psT1,#psV1,#psX1,body) '
i = s.rfind('</body>'); s = s[:i] + '<style>/* poisonshow css */' + css.replace('@ ', P).replace('@media (', '@media (') + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('poisonshow ok')
