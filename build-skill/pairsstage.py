# Skill preview (Dec 23, user: "The pairs entry and win pops not consistent with the others"):
#  Pairs results use the same stage as Photo Duel and Judge Duel (rays, ribbon, tilted frames, burst VS, prize box, glossy button), then the same "You win!" pop.
#  Entry cards of every duel show the whole name; the Judge Duel result fits the phone; the Photo Duel stage has no box edge around it.
# Usage: python3 build-skill/pairsstage.py in.html out.html   (preview: after jpchamps.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* pairsstage */' in s: sys.exit('pairsstage already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
R("  // ---- results ----\n  function finish() {", r'''  // ---- results ---- /* pairsstage */
  const PDVS = '<svg viewBox="0 0 90 76" aria-hidden="true"><polygon points="45.0,7.0 54.3,14.4 71.4,12.9 69.3,24.3 87.8,30.9 73.5,38.0 87.8,49.1 69.3,55.7 71.4,67.1 54.3,61.6 45.0,79.0 35.7,61.6 18.6,67.1 20.7,55.7 2.2,49.1 16.5,38.0 2.2,30.9 20.7,24.3 18.6,12.9 35.7,14.4" fill="#EE5A45" stroke="#fff" stroke-width="3"/><text x="45" y="49" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="900" font-size="26" fill="#fff">VS</text></svg>';
  function stage(title, body, main, back) { close(); openSheet(`<div class="pds"><div class="dst-rib">${window.__dstRib(title)}</div><button class="pds-x" data-pdx aria-label="Close">✕</button>${body}</div>`, { full: true, cover: true });
    const d = document.getElementById('sheetBody'), shut = () => { closeSheet(); back(); }; d.querySelector('[data-pdx]').onclick = shut; const l = d.querySelector('[data-back]'); if (l) l.onclick = shut; const a = d.querySelector('[data-a]'); if (a) a.onclick = () => { closeSheet(); setTimeout(main, 240); }; return d; }
  const mePic = () => { const u = S.user && S.user.pic; return u && /^(data:|blob:|http|\.|\/)/.test(u) ? u : ''; };
  const meFace = () => mePic() ? `<img src="${mePic()}" alt="">` : `<span class="pds-i">${esc((S.user && S.user.h || 'Y').charAt(0).toUpperCase())}</span>`;
  const rvFace = h => { const im = (window.__RVIMG || {})[h]; return im ? `<img src="${im}" alt="">` : `<span class="pds-i">${esc(h.charAt(0).toUpperCase())}</span>`; };
  const prize = (k, v, sub, coin) => `<div class="pds-p"><small>${k}</small><b>${coin ? '<i class="dx-coin"></i>' : ''}${v}</b>${sub ? `<span>${sub}</span>` : ''}</div>`;
  function finish() {''')
# solo round
i = s.index("      const d = shell(`<span class=\"pp-tag\">COIN CHALLENGE</span>"); j = s.index("      return; }\n    me.s = ", i)
s = s[:i] + r'''      const op = !window.__GM || window.__GM.state().open >= 2, goGames = () => { try { go(MIS ? 'judge' : 'gallery'); } catch (e) {} }, cash = op && !MIS, bk = MIS ? 'Keep voting' : 'Back to games';
      if (win) { S.gems = (S.gems || 0) + REW; save(); }
      stage('Pairs', `<h2>${win ? 'Board cleared!' : 'So close!'}</h2><p class="pds-l">${win ? `All ${o.pairs} pairs in ${me.t} turn${me.t === 1 ? '' : 's'}` : `${me.p} of ${o.pairs} pairs`}</p>${best(me)}${win ? prize('You won', REW, 'Added to your coins', 1) : ''}
        ${cash ? `<button class="pds-b cash" data-a>Play for cash · win ${money(PRIZE)}</button><button class="pds-k" data-back>${bk}</button>` : `<button class="pds-b" data-back>${bk}</button>`}`, () => { window.__dxCur = 'cash'; duelSetup(); }, goGames);
      if (win) setTimeout(() => winPop(REW, 'gems', 'Pairs win', { src: IMG[o.deck[0]] }), 500);
''' + s[j:]
# duel
i = s.index("    if (CO) { const w = res === 1 ? 50"); j = s.index("else if (res === 1) S.cash", i)
s = s[:i] + "if (CO) { S.gems = (S.gems || 0) + (res === 1 ? 50 : res === 0 ? 25 : 0); if (res === 0) setTimeout(() => { try { paintGems(); } catch (e) {} }, 100); } " + s[j:]
i = s.index("    const net = res === 1 ? PRIZE - FEE"); j = s.index("  function goGames() { try { go(window.__mrDone", i)
s = s[:i] + r'''    const why = res === 0 ? 'Same pairs, turns and time' : me.p !== b.p ? `${res === 1 ? 'You' : esc(r.n)} matched more pairs` : me.t !== b.t ? `Same pairs, ${res === 1 ? 'you' : esc(r.n)} used fewer turns` : `Same pairs and turns, ${res === 1 ? 'you were' : `${esc(r.n)} was`} faster`;
    const side = (f, n, x, w, c) => `<div class="pds-s ${c}${w ? ' pdw' : ''}"><div class="pds-f">${f}${w ? '<em>🏆 WINNER</em>' : ''}<b>${n}</b></div><strong>${x.p}</strong><span>pairs</span><small>${x.t} turns · ${x.s} sec</small></div>`;
    stage(CO ? 'Pairs Duel · coins' : 'Pairs Duel', `<h2>${res === 1 ? 'You win!' : res === 0 ? 'It’s a draw!' : `${esc(r.n)} wins`}</h2><p class="pds-l">${why}</p>
      <div class="pds-v">${side(meFace(), 'You', me, res === 1, 'me')}<i class="pds-vs">${PDVS}</i>${side(rvFace(o.h), esc(r.n), b, res === -1, 'pdr')}</div>
      ${res === 1 ? prize('You won', CO ? 50 : money(PRIZE), CO ? 'Added to your coins' : 'Added to your cash', CO) : res === 0 ? prize('Entry back', CO ? 25 : money(FEE), '', CO) : prize('You lost', CO ? 25 : money(FEE), '', CO)}
      <button class="pds-b cash" data-a>${CO ? `Play for cash · win ${money(PRIZE)}` : `Rematch · $${FEE}`}</button><button class="pds-k" data-back>${window.__mrDone && window.__mrDone() ? 'Keep voting' : 'Back to games'}</button>`, () => { window.__dxCur = 'cash'; duelSetup(o.h); }, goGames);
    if (res === 1) setTimeout(() => winPop(CO ? 50 : PRIZE, CO ? 'gems' : 'cash', 'Pairs Duel win', { src: mePic() || IMG[o.deck[0]] }), 500); }
''' + s[j:]
# the cash entry has the same Coins / Cash switch and entry box as the others
R("k.PRIZE - k.FEE)}</b></div></div>`,\n      bal:", "k.PRIZE - k.FEE)}</b></div></div>`.slice(0, 0), stakes: [{ v: k.FEE, lab: '$' + k.FEE, sub: `Win ${m$(k.PRIZE)}` }], sel: k.FEE,\n      bal:")
# the coin results all offer cash in the same words
R("💵 Play for real · win", "Play for cash · win"); R('id="gbCash">💵 Play for cash', 'id="gbCash">Play for cash')
R("won ? 'You win the challenge!'", "won ? 'You win!'", 2); R("winPop(prize, 'gems', 'Coin challenge win')", "winPop(prize, 'gems', 'Photo Duel win')")
# one ribbon for all
i = s.index("<script>/* duelstage2 */"); j = s.index("  const VS = ", i); s = s[:j] + "  window.__dstRib = ribbon;\n" + s[j:]
W = 'html:is(#dsA,#dsB,html) body:is(#dsC,#dsD,body) '
rays = "radial-gradient(circle at 50% 6%,rgba(255,220,120,.55),transparent 34%),repeating-conic-gradient(from 0deg at 50% 6%,rgba(255,255,255,.08) 0 8deg,transparent 8deg 17deg),linear-gradient(#2D63E0,#1C45B5)"
css = '<style>/* pairsstage */\n' + (
 f"{W}#sheet.on:has(.pds),{W}#sheet.on:has(.kg2.dst){{background:{rays}!important}}{W}#sheet.on:has(.pds) #sheetBody,{W}#sheet.on:has(.kg2.dst) #sheetBody{{background:none!important}}"
 f"{W}#sheet.on:has(.pds) #sheetBody{{padding:18px 10px 14px!important}}"
 ".pds{position:relative;background:linear-gradient(180deg,#FFFBF0,#FFF4DE);border-radius:30px;box-shadow:0 0 0 4px #fff,0 -10px 40px rgba(10,20,60,.35);padding:36px 14px 18px;text-align:center}"
 ".pds .dst-rib{position:absolute;left:-18px;right:-18px;top:-62px;z-index:6;pointer-events:none}.pds .dst-rib svg{width:100%;height:auto;display:block;filter:drop-shadow(0 6px 6px rgba(15,40,120,.35))}"
 f"{W}.pds .pds-x{{position:absolute;top:-58px;right:-4px;z-index:8;width:36px;height:36px;border-radius:50%;background:#fff!important;color:#14213D!important;font:900 17px/36px 'Nunito Sans',sans-serif!important;box-shadow:0 2px 6px rgba(0,0,0,.3);padding:0}}"
 f"{W}.pds h2{{font:900 30px/1.1 Fraunces,Georgia,serif!important;color:#14213D!important;margin:8px 0 4px!important;text-align:center}}{W}.pds .pds-l{{font:800 18px/1.3 'Nunito Sans',sans-serif!important;color:#14213D!important;margin:0 0 12px!important}}"
 ".pds-v{position:relative;display:flex;justify-content:center;gap:8px;isolation:isolate}.pds-v::before{content:'';position:absolute;z-index:-1;left:50%;top:30%;width:380px;height:380px;margin:-190px 0 0 -190px;border-radius:50%;background:repeating-conic-gradient(rgba(255,205,80,.34) 0 8deg,transparent 8deg 18deg);-webkit-mask:radial-gradient(#000 20%,transparent 68%);mask:radial-gradient(#000 20%,transparent 68%)}"
 ".pds-s{width:46%;max-width:160px}.pds-f{position:relative;background:#fff;border-radius:4px;padding:8px 8px 6px;box-shadow:0 14px 24px -12px rgba(20,33,61,.6);transform:rotate(-3deg)}.pds-s.pdr .pds-f{transform:rotate(3deg)}.pds-s.pdw .pds-f{box-shadow:0 0 0 4px #FFC93C,0 14px 24px -12px rgba(20,33,61,.6)}"
 ".pds-f img,.pds-i{display:block;width:100%!important;aspect-ratio:1;height:auto!important;object-fit:cover;border-radius:3px}.pds-i{display:grid!important;place-items:center;background:linear-gradient(#5C8EF0,#2D4E86);color:#fff;font:900 64px/1 Fraunces,serif}"
 f"{W}.pds-f b{{display:block;font:900 17px/1.6 Fraunces,serif!important;color:#14213D!important}}.pds-f em{{position:absolute;left:50%;top:14px;transform:translateX(-50%);white-space:nowrap;padding:3px 10px;border-radius:99px;background:#FFF8E4;box-shadow:0 0 0 2px #F0C64E;color:#8A5A00;font:900 13px/1.3 'Nunito Sans',sans-serif;font-style:normal}}"
 f".pds-vs{{position:absolute;left:50%;top:44px;width:84px;height:72px;margin-left:-42px;z-index:3}}.pds-vs svg{{width:100%;height:100%;filter:drop-shadow(0 3px 4px rgba(120,20,10,.35))}}{W}.pds-s strong{{display:block;font:900 46px/1 Fraunces,serif!important;margin:16px 0 0;color:#2A5FDC!important}}{W}.pds-s.pdr strong{{color:#EE5A45!important}}{W}.pds-s span:not(.pds-i){{display:block;font:900 17px/1.2 'Nunito Sans',sans-serif!important;color:#14213D!important}}{W}.pds-s small{{display:block;font:800 15px/1.3 'Nunito Sans',sans-serif!important;color:#14213D!important;margin-top:3px}}"
 f".pds-p{{margin:14px 0 14px;padding:10px 12px;border-radius:16px;border:2px solid #2D4E86;background:rgba(255,255,255,.45)}}{W}.pds-p small{{display:block;font:900 14px/1.3 'Nunito Sans',sans-serif!important;letter-spacing:.05em;text-transform:uppercase;color:#14213D!important}}{W}.pds-p b{{display:flex;align-items:center;justify-content:center;gap:10px;font:900 36px/1.15 Fraunces,serif!important;color:#2D4E86!important}}.pds-p .dx-coin{{width:30px!important;height:30px!important}}{W}.pds-p span{{font:800 15.5px/1.3 'Nunito Sans',sans-serif!important;color:#14213D!important}}"
 f"{W}.pds .pds-b{{position:relative;overflow:hidden;display:block;width:100%;min-height:60px;border:0;border-radius:99px;font:900 22px/1 Fraunces,Georgia,serif!important;color:#fff!important;text-shadow:0 2px 0 rgba(10,30,90,.35);background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;box-shadow:inset 0 0 0 2px #1C45B5,0 6px 0 #142F80,0 12px 18px -8px rgba(15,40,120,.5)!important}}{W}.pds .pds-b.cash{{background:linear-gradient(#5FD38C,#23A05A 55%,#178045)!important;text-shadow:0 2px 0 rgba(0,70,30,.35);box-shadow:inset 0 0 0 2px #1C8A4C,0 6px 0 #116A36,0 12px 18px -8px rgba(10,90,40,.55)!important}}.pds-b::before{{content:'';position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.4)}}"
 f"{W}.pds .pds-k{{display:inline-block;margin:16px 0 0;padding:4px 10px;background:none!important;font:900 19px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important;text-decoration:underline;text-underline-offset:4px}}"
 ".pds .pp-top{margin:4px 0 18px!important}"
 # the other duels
 f"{W}#sheet .kg2.dst #gbCash.vc-up{{position:relative;overflow:hidden;min-height:60px!important;white-space:nowrap;padding:0 8px!important;font:900 22px/1 Fraunces,Georgia,serif!important;color:#fff!important;text-shadow:0 2px 0 rgba(0,70,30,.35);background:linear-gradient(#5FD38C,#23A05A 55%,#178045)!important;box-shadow:inset 0 0 0 2px #1C8A4C,0 6px 0 #116A36,0 12px 18px -8px rgba(10,90,40,.55)!important}}"
 f"{W}#sheet .dx .dx-rib b{{box-shadow:none!important;clip-path:none!important;overflow:visible!important}}{W}#sheet .dxk-pr .dx-rib b,{W}#sheet .dxk-jd .dx-rib b{{position:relative;top:-9px}}"
 f"{W}#coach:has(.cpr.qs3.dst){{grid-template-columns:minmax(0,1fr)!important}}{W}#coach .cpr.qs3.dst{{width:calc(100% - 20px)!important;min-width:0!important;margin-left:auto!important;margin-right:auto!important}}"
) + '\n</style>'
k = s.rindex('</body>'); s = s[:k] + css + s[k:]
open(p, 'w', encoding='utf-8').write(s)
