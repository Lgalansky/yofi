"""Coins for the player's own grabs (Dec 30, 18:41, Larry: "Ok"). Runs last, after shieldprice.py.
usage: python3 grabcoins.py in.html out.html
- Winning a rival's photo also takes 100 to 300 of their coins, by the photo's score: harder photos carry more. Three grabs a day, so at most 900 coins.
- The amount shows before the player picks (rival's photo list, pick your photo), when they win, and in History. A lost grab and winning your own photo back pay nothing.
- The coins are kept in S.grOwe while the score is being revealed, so the balance never gives the result away and closing the app never loses them.
- Simulated: the rivals' coins."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* grabcoins */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert '/* shieldprice */' in s
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("  // one fight, in place: their score on the day is revealed, the higher score wins\n", """  /* grabcoins */ const loot = sc => Math.max(100, Math.min(300, Math.round((100 + (sc - 45) / 34 * 200) / 10) * 10));
  const payLoot = show => { const n = S.grOwe || 0; if (!n) return; S.grOwe = 0; S.gems = (S.gems || 0) + n; save(); if (show) { window.__snd('coins'); try { gemExplosion(n, { mid: 1, from: document.querySelector('#studio .rv-pp.them img') }); return; } catch (e) {} } try { paintGems(); } catch (e) {} };
  setInterval(() => { try { if (S && S.user && S.grOwe && !RV.fx) payLoot(0); } catch (e) {} }, 1000);
  // one fight, in place: their score on the day is revealed, the higher score wins
""")
R("if (!back) { S.rvLog[0].key = t.key; S.rvLog[0].src = t.src; }", "if (!back) { S.rvLog[0].key = t.key; S.rvLog[0].src = t.src; if (won) { S.grOwe = (S.grOwe || 0) + loot(t.sc); S.rvLog[0].c = loot(t.sc); } }")
R("if (won) window.__snd('shine', 1); else window.__snd('miss');", "if (won) window.__snd('shine', 1); else window.__snd('miss'); payLoot(1);")
R("<span><b>${COIN}+${cardRate(t.sc)}</b><small>every vote it gets</small></span><span><b>${back ? 'Yours' : '4 hours'}</b><small>${back ? 'to keep' : 'to earn with it'}</small></span>",
  "${back ? '' : `<span><b>${COIN}+${loot(t.sc)}</b><small>coins you took</small></span>`}<span><b>${COIN}+${cardRate(t.sc)}</b><small>${back ? 'every vote it gets' : 'a vote for 4 hours'}</small></span>${back ? '<span><b>Yours</b><small>to keep</small></span>' : ''}")
R(": `Earns you ${COIN} ${cardRate(t.sc)} every vote it gets`)", ": `You took ${COIN} ${loot(t.sc)} from ${esc(rvName(t.h))}`)")
R(": `Win ${pn(t.nm)} for 4h · ${COIN} ${cardRate(t.sc)} per vote`}", ": `Win ${pn(t.nm)} for 4h and ${COIN} ${loot(t.sc)} coins`}")
R("<b>${esc(t.nm)}</b><small>${COIN} ${cardRate(t.sc)} coin${cardRate(t.sc) > 1 ? 's' : ''} per vote</small>", "<b>${esc(t.nm)}</b><small>${safe ? 'Can’t be grabbed' : mine ? 'You have it' : `Win ${COIN} ${loot(t.sc)} coins`}</small>")
R("Harder photos pay more per vote, and a photo you win earns for you for 4 hours.", "Harder photos carry more coins, and a photo you win earns for you for 4 hours.")
R("raidWon: l => `You raided ${pn(l.nm)}`", "raidWon: l => `You raided ${pn(l.nm)}${l.c ? ` · +${l.c} coins` : ''}`")
n = s.count("Win a rival’s photo and it earns for you."); assert n >= 1; s = s.replace("Win a rival’s photo and it earns for you.", "Win a rival’s photo and up to 300 of their coins.")
R("s: () => 'Win it and it earns for you.'", "s: () => 'Win it and take their coins.'")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('grabcoins ok')
