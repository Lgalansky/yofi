# pairscoin (Jan 2 2027, 08:02, Larry: "In the pair duel I did not see the betting at the start", "It was a slot reveal", "The free game should be a coins game"). Runs after saveroad.py.
#  Solo Pairs is no longer free: it opens on the same entry card as the duels (50 coins in, clear all 6 pairs to win 100), from the slot reveal, Missions and the coin menu.
#  The Pairs tile says WIN 100 (art/pairs100-tile.jpg).
#  usage: python3 pairscoin.py in.html out.html
import sys, re, base64, os
s = open(sys.argv[1], encoding='utf8').read(); D = os.path.dirname(os.path.abspath(__file__))
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("COIN_REWARD = 50, FEE = 1,", "COIN_REWARD = 100, /* pairscoin */ FEE = 1,")
R("board({ mode: 'coin', pairs: 6, turns: 9 })", "window.__ppCoin()", 3)
R("window.__ppCoin = paid => board({ mode: 'coin', pairs: 6, turns: 9, paid: !!paid });", "window.__ppCoin = () => window.__ppEntry(50, COIN_REWARD, [IMG.biscuit, IMG.biscuit], () => board({ mode: 'coin', pairs: 6, turns: 9 }));")
R("REW = o.paid ? COIN_REWARD * 2 : COIN_REWARD;", "REW = COIN_REWARD;")
R("  // Pairs Duel (setup screen lives in its own overlay)", """  // solo Pairs: same entry card as the duels, no rival
  window.__ppEntry = (fee, win, im, go) => {
    openSheet(D2.card('k-ps co', 'Pairs', `<h3 class="du2-w">${D2.st('l')}<span>Win</span><b>${win}</b><span>coins</span>${D2.coin}${D2.st('r')}</h3><p class="du2-l">Find all 6 pairs in 9 turns.</p>${D2.pair(`<img src="${im[0]}" alt="">`, `<img src="${im[1]}" alt="">`, 'Find', 'Match', '', '')}<div class="du2-row"><span>${D2.coin}Balance ${(S.gems || 0).toLocaleString('en-US')}</span><button type="button" data-d2how>${D2.q}How to play</button></div><button type="button" class="du2-go gold" data-go>Enter for ${fee} coins</button><div class="dx-rvrow du2-ov" hidden></div><div class="du2-ov du2-how" hidden><h4>How to play</h4><ol><li>Look at the board for 2 seconds.</li><li>Flip two cards a turn to find the pairs.</li><li>Find all 6 pairs in 9 turns to win ${win} coins.</li><li>Miss any and your ${fee} coins are spent.</li></ol><button type="button" class="du2-ok" data-d2how>Got it</button></div>`), { full: true, cover: true });
    const b = document.querySelector('#sheetBody'); b.closest('#sheet').classList.add('dxs');
    b.querySelector('[data-dxclose]').onclick = () => closeSheet();
    b.querySelector('[data-go]').onclick = () => { const g = S.gems || 0; if (g < fee) { closeSheet(); runOut('gems', `You need ${fee - g} more coins`, null, fee - g); return; } S.gems = g - fee; save(); try { paintGems(); } catch (e) {} closeSheet(); setTimeout(go, 260); };
  };
  // Pairs Duel (setup screen lives in its own overlay)""") if "  // Pairs Duel (setup screen lives in its own overlay)" in s else sys.exit('anchor')
R("win 50 🟡</small></span><button class=\"cn-go${dn ? ' need' : ''}\" data-cnpp ${dn ? 'disabled' : ''}>${dn ? 'Tomorrow' : 'Free'}", "win 100 🟡</small></span><button class=\"cn-go${dn ? ' need' : ''}\" data-cnpp ${dn ? 'disabled' : ''}>${dn ? 'Tomorrow' : '50 🟡'}")
R("`Play for ${COIN} ${COIN_REWARD} coins`", "`Win ${COIN} ${COIN_REWARD} coins`")
R("match 6 pairs, win 50 coins", "match 6 pairs, win 100 coins")
R("line: () => 'Match the photos and win 50 coins.', cta: 'Play free'", "line: () => 'Match the photos and win 100 coins.', cta: 'Play Pairs'")
R("s: () => 'Free. Match the photos.', b: 'Play free'", "s: () => 'Match the photos.', b: 'Play'")
R("rw: '50', b: 'Play free', open: 2, v: m => m.ev.prs", "rw: 'Win 100', b: 'Play', open: 2, v: m => m.ev.prs")
R("txt: 'Match the photos<br>and win 50 coins.', cta: 'Play free'", "txt: 'Match the photos<br>and win 100 coins.', cta: 'Play Pairs'")
R("<h2>${win ? 'Board cleared!' : 'So close!'}</h2>", "<h2>${win ? 'Board cleared!' : me.p >= o.pairs - 2 ? 'So close!' : 'Not this time'}</h2>")
m = re.search(r"PPC_IMG = '(data:image/jpeg;base64,[^']+)'", s)
s = s.replace(m[1], 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(D, 'art', 'pairs100-tile.jpg'), 'rb').read()).decode())
c = "html:is(#d2A,#d2B,#d2C,html) body:is(#d2D,#d2E,#d2F,body) #sheet#sheet .du2.du2.k-ps "
i = s.rindex('</body>'); s = s[:i] + f"<style>/* pairscoin */{c}.du2-vs,{c}.du2-u{{display:none}}{c}.du2-row{{margin-top:22px}}</style>\n" + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('pairscoin ok')
