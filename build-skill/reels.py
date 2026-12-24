"""Photo reels while voting, and faster votes (Dec 25, 00:05, user: "Let's add the coin master [mechanic] to the game"; his wife: "not fast enough not interactive enough"). Runs last, after catdirect.py.
usage: python3 reels.py in.html out.html
- Each pick stops one reel. A pick that matches the crowd lands on the symbol being collected, a miss lands on another. Skill, not luck: three matches always win.
- Two of three pays 10 coins. Three in a row wins 50 coins, a bonus raid or a card pack (order: coins, coins, raid, coins, pack). Grabs only once they are unlocked (coins until then). Never cash, never for sale.
- Replaces the three gift dots and their streak gift boxes. The next pair arrives about half a second after a tap (was about 2 seconds)."""
import sys, os, json, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* reels */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'home-assets', 'anypop')
COIN = 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(D, 'c500.webp'), 'rb').read()).decode()
JS = r"""/* reels */ (() => {
  const IMG = '<img src="__COIN__" alt="coins">', SY = { c: IMG, r: '<b>📸</b>', p: '<b>🎁</b>', h: '<b>❤️</b>' }, ORD = ['c', 'c', 'r', 'c', 'p'], PAY = 50, NEAR = 10;
  const st = () => { if (!S.rl || !Array.isArray(S.rl.r)) S.rl = { k: 0, r: [] }; return S.rl; };
  const mine = () => (S.photos || []).some(p => p.s && !p.card && !p.heldBy), can = k => k === 'r' ? mine() && !!window.__raidFree && !!window.__mrGrab && window.__mrGrab() : k === 'p' ? !!window.__albBonus && window.__albMore() : true;
  const goal = () => { const k = ORD[st().k % ORD.length]; return can(k) ? k : 'c'; };
  const strip = () => { const o = ['h', 'c', 'r', 'p']; return `<span class="rl-s">${o.concat(o).map(k => SY[k]).join('')}</span>`; };
  const paint = (el, r, win) => { el.innerHTML = [0, 1, 2].map(i => r[i] ? `<i class="on">${SY[r[i]]}</i>` : `<i class="${i === r.length ? 'go' : 'wt'}">${strip()}</i>`).join(''); el.classList.toggle('win', !!win); };
  let el = null, hold = 0;
  const pill = () => { const h = document.querySelector('#judge .vch'); if (!h) return; let b = h.querySelector('.rl-g'); const k = goal(); if (b && b.dataset.k === k) return; if (b) b.remove();
    b = document.createElement('button'); b.type = 'button'; b.className = 'rl-g'; b.dataset.k = k; b.innerHTML = k === 'c' ? `Win ${PAY}${IMG}` : k === 'r' ? 'Win a grab 📸' : 'Win a pack 🎁'; b.onclick = () => toast(`Each pick stops a reel. Match the crowd on all 3 to win, or on 2 for ${NEAR} coins.`); h.appendChild(b); };
  const place = () => { const tab = document.querySelector('#shell .pb-tab'), j = document.getElementById('jcard'), pn = document.getElementById('panes'), ok = tab && j && pn && pn.dataset.at === 'judge' && tab.getClientRects().length && j.getClientRects().length;
    if (!el || !el.isConnected) { if (!ok) return; el = document.createElement('div'); el.id = 'rl'; el.setAttribute('aria-hidden', 'true'); document.getElementById('shell').appendChild(el); paint(el, st().r); }
    el.style.display = ok ? '' : 'none'; if (!ok) return; pill(); const sh = document.getElementById('shell').getBoundingClientRect(), a = j.getBoundingClientRect().bottom + 4, b = tab.getBoundingClientRect().top; el.style.top = Math.round((a + b) / 2 - el.offsetHeight / 2 - sh.top) + 'px'; el.style.zIndex = getComputedStyle(tab).zIndex === 'auto' ? 5 : getComputedStyle(tab).zIndex; };
  const fresh = () => { clearTimeout(hold); hold = 0; const t = st(); t.r = []; save(); if (el) paint(el, t.r); pill(); };
  const free = () => !document.querySelector('#dp,.gm-pop,.jb-pop,#raid,#fv') && !['coach', 'sheet', 'flow'].some(i => { const e = document.getElementById(i); return e && e.classList.contains('on'); });
  const prize = (k, n = 0) => { if (!free() && n < 60) { setTimeout(() => prize(k, n + 1), 400); return; }
    const pays = () => { try { gemExplosion(PAY, { mid: true }); } catch (e) { paintGems(); } }; let done = 0; const once = f => () => { if (done) return; done = 1; f(); };
    const o = { title: 'Three in a row!', small: 'You win', line: '3 picks, 3 matches', body: `<div class="rl-w">${[0, 1, 2].map(() => `<i>${SY[k]}</i>`).join('')}</div>` };
    if (k === 'c') Object.assign(o, { big: PAY + ' coins', cta: 'Keep playing', go: once(pays) });
    if (k === 'r') Object.assign(o, { big: 'a free grab', cta: 'Grab a photo', go: once(() => window.__raidFree()), link: 'Save it for later today', onLink: once(() => { window.__raidSave(); toast('Saved. One extra grab today.'); }) });
    if (k === 'p') Object.assign(o, { big: 'a card pack', cta: 'Open my pack', go: once(() => window.__albBonus()) });
    window.__mkPop(o); const d = document.getElementById('dp'); if (!d) return; d.classList.add('rlp'); const x = d.querySelector('.dpc-x'), ox = x && x.onclick;
    if (x) x.onclick = e => { if (k === 'c') once(pays)(); else if (k === 'r') o.onLink(); else if (!done) { done = 1; setTimeout(() => window.__albBonus(), 300); } if (ox) ox.call(x, e); };
    if (k === 'c') setTimeout(() => { if (d.isConnected && !done) d.querySelector('.tp-b').click(); }, 2600); };
  window.__reel = (hit, pct) => { const t = st(); if (t.r.length >= 3) fresh(); const k = goal(), i = t.r.length, oth = ['h', 'c', 'r', 'p'].filter(x => x !== k); t.r = st().r.concat(hit ? k : oth[(S.votes || 0) % oth.length]); place(); if (!el) { save(); return; }
    const win = t.r.length === 3 && t.r.every(x => x === k); paint(el, t.r, win); const c = el.children[i]; if (c) c.classList.add('land', hit ? 'hit' : 'no');
    document.querySelectorAll('.rl-t').forEach(e => e.remove()); const b = document.createElement('div'); b.className = 'rl-t' + (hit ? '' : ' no'); b.textContent = `${hit ? 'Match!' : 'Miss'} ${pct}%`; el.appendChild(b); setTimeout(() => b.remove(), 1100);
    if (win) { t.k = (t.k || 0) + 1; if (k === 'c') S.gems += PAY; } const near = !win && t.r.length === 3 && t.r.filter(x => x === k).length === 2; if (near) { S.gems += NEAR; b.className = 'rl-t'; b.textContent = `So close! +${NEAR}`; setTimeout(() => { try { gemExplosion(NEAR, { mid: true }); } catch (e) {} }, 150); } save(); if (t.r.length === 3) hold = setTimeout(() => { fresh(); if (win) prize(k); }, win ? 800 : 700); if (win) window.__rlWin = k; };
  setInterval(() => { try { place(); } catch (e) {} }, 200);
})();
""".replace('__COIN__', COIN)
R("async function vote(pick) {", JS + "async function vote(pick) {")
# ---- faster votes ----
R("  await sleep(120);\n  const near = !agree", "  try { window.__reel(agree, mine); } catch (e) {}\n  await sleep(30);\n  const near = !agree")
R("await sleep(tier === 20 ? 2800 : tier > 1 ? 1800 : 1380);", "await sleep(340);")
R("$('#jcard').classList.add('out'); await sleep(220);\n  renderJudge();", "$('#jcard').classList.add('out'); await sleep(90);\n  renderJudge();")
# ---- the reels replace the streak gift boxes ----
R("comboHit = agree && STK.includes(S.combo) ? ({ 3: 3, 6: 5, 10: 10 })[S.combo] : 0;", "comboHit = 0; // the reels pay instead")
# ---- photos leave room for the reels ----
R("lim = tab.getBoundingClientRect().top - 24;", "lim = tab.getBoundingClientRect().top - 12 - (document.getElementById('rl') ? document.getElementById('rl').offsetHeight : 0);")
R("raidStart = function () { try { const D = stlDay(); D.n = (D.n || 0) - 1; save(); }", "window.__raidSave = () => { const D = stlDay(); D.n = (D.n || 0) - 1; save(); }; raidStart = window.__raidFree = function () { try { const D = stlDay(); D.n = (D.n || 0) - 1; save(); }")
# ---- a bonus pack never uses up the day's own pack ----
R("window.__albMission = () => {", "window.__albBonus = () => { const a = A(), r = a.ready, o = a.opened; openPack(); a.ready = r; a.opened = o; save(); }; window.__albMission = () => {")
P = 'html:is(#rlA,#rlB,#rlC,#rlD,html) body:is(#rlE,#rlF,#rlG,#rlH,body)'
C = """
@ #judge #vcStk{display:none!important}
@ #judge .rl-g{flex:none;display:inline-flex;align-items:center;gap:4px;border:0;border-radius:99px;padding:7px 12px;background:#fff;box-shadow:0 2px 6px rgba(20,30,70,.18);font:900 14.500px/1 "Nunito Sans",sans-serif;color:#14213D;white-space:nowrap}
@ #judge .rl-g img{height:16px;width:auto;display:block}
@ #rl{position:absolute;left:50%;transform:translateX(-50%);display:flex;gap:6px;padding:6px;border-radius:19px;background:linear-gradient(#FFE27A,#F2A91D);box-shadow:0 4px 0 #B87408,0 10px 18px rgba(20,30,70,.3);pointer-events:none}
@ #rl>i,@ .rl-w>i{position:relative;box-sizing:border-box;width:76px;height:58px;border-radius:13px;background:linear-gradient(#D5E1FA,#fff 28%,#fff 72%,#D5E1FA);box-shadow:inset 0 0 0 2px #1346CC;display:grid;place-items:center;overflow:hidden;font-style:normal}
@ #rl b,@ .rl-w b{font-size:33px;line-height:1;font-weight:400} @ #rl i img,@ .rl-w img{height:37px;width:auto;display:block}
@ #rl .rl-s{position:absolute;left:0;right:0;top:0;display:flex;flex-direction:column;align-items:center} @ #rl .rl-s>*{height:50px!important;display:grid;place-items:center;object-fit:contain;flex:none}
@ #rl .go .rl-s{animation:rlSpin .5s linear infinite;filter:blur(1.200px)} @ #rl .wt{opacity:.72} @ #rl .wt .rl-s{filter:blur(3px);opacity:.45;top:-60px}
@ #rl .land>*{animation:rlLand .28s cubic-bezier(.3,1.7,.5,1)} @ #rl .hit{box-shadow:inset 0 0 0 3px #1FA45B} @ #rl .no{box-shadow:inset 0 0 0 2px #9AA6C4}
@ #rl.win>i{background:#FFFBE6;box-shadow:inset 0 0 0 3px #FFC91F,0 0 16px 5px #FFE27A;animation:rlWin .35s ease-in-out 2}
@ .rl-t{position:absolute;left:50%;top:-22px;transform:translateX(-50%) rotate(-3deg);font:900 18px/1 Fraunces,serif;font-variation-settings:'opsz' 9;color:#fff;background:#F2503F;border:3px solid #fff;border-radius:99px;padding:6px 13px;white-space:nowrap;box-shadow:0 3px 8px rgba(20,30,70,.3);animation:rlPop .22s cubic-bezier(.3,1.7,.5,1)} @ .rl-t.no{background:#5B6785}
@ .rl-w{display:flex;gap:7px;width:max-content;margin:14px auto 16px;padding:7px;border-radius:20px;background:linear-gradient(#FFE27A,#F2A91D);box-shadow:0 4px 0 #B87408} @ .rl-w>i{background:#FFFBE6;box-shadow:inset 0 0 0 3px #FFC91F}
@ #dp.rlp{align-content:center!important;align-items:center!important}
@ #judge #jcard.out{transition-duration:.09s!important;animation-duration:.09s!important}
@media (max-width:400px){ @ #judge .rl-g{font-size:13px;padding:6px 9px;margin-left:4px} }
@media (max-height:780px){ @ #rl>i{width:66px;height:44px} @ #rl>i>b{font-size:26px} @ #rl>i>img{height:29px} @ #rl{padding:5px} }
@media (prefers-reduced-motion:reduce){ @ #rl *{animation:none!important} }
@keyframes rlSpin{from{transform:translateY(-200px)}to{transform:translateY(0)}}
@keyframes rlLand{from{transform:translateY(-26px)}to{transform:none}}
@keyframes rlWin{50%{transform:scale(1.07)}}
@keyframes rlPop{from{transform:translateX(-50%) scale(.4)}}
""".replace('@media', '%m').replace('@keyframes', '%k').replace('@ ', P + ' ').replace('%m', '@media').replace('%k', '@keyframes')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* reels css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('reels ok')
