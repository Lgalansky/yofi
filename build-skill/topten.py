"""Best of Category pays the 10 players with the most stars (Dec 28, 12:03, Larry: "1. Yes"). Runs last, after cardbar.py.
usage: python3 topten.py in.html out.html
- First place takes 30% of the jackpot. Places 2 to 10 split the other 70% by their stars. Everyone else gets nothing that day, and every line says so.
- A tie goes to the player who got there first (the other player, in this prototype).
- Simulated: BC.board, nine or more other players whose stars grow through the day."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* topten */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
i = s.index("  share: (jp, y, kn) => y > 0"); j = s.index("\n", i)
s = s[:i] + """  /* topten */ F: [1, .8, .66, .55, .46, .39, .33, .28, .24, .2, .16, .12],
  board: (L, f) => { const t = BC.top(L), g = .15 + .85 * (f == null ? (Date.now() - new Date().setHours(0, 0, 0, 0)) / 864e5 : f), n = LG_NAMES.filter(h => h !== t.h), o = hsh(String(L.d)) % n.length; return BC.F.map((x, i) => ({ h: i ? n[(o + i * 5) % n.length] : t.h, n: Math.max(1, Math.round(t.n * x * g)) })); },
  rank: (L, f, p) => { const y = BC.sum(L), B = BC.board(L, f), jp = p == null ? +Object.values(L.jp)[0] || 0 : p, pos = 1 + B.filter(b => b.n >= y).length, all = B.concat({ h: 'you', n: y, me: 1 }).sort((a, b) => b.n - a.n || (a.me ? 1 : -1)).slice(0, 10), rest = all.slice(1).reduce((a, b) => a + b.n, 0) || 1, on = y > 0 && pos <= 10;
    return { y, pos, on, need: on ? 0 : Math.max(1, B[9].n + 1 - y), first: all[0], win: on ? +(pos === 1 ? jp * LG_KING : jp * (1 - LG_KING) * y / rest).toFixed(2) : 0 }; },
  ord: n => n + (['th', 'st', 'nd', 'rd'][n % 100 > 10 && n % 100 < 14 ? 0 : n % 10] || 'th'), usd: v => '$' + (v >= 10 ? Math.round(v).toLocaleString('en-US') : v.toFixed(2)),
  line: L => { const r = BC.rank(L); return !r.y ? 'The top 10 for stars share it' : r.on ? `You’re ${BC.ord(r.pos)} with ${r.y} ⭐ · about ${BC.usd(r.win)}` : `You have ${r.y} ⭐ · ${r.need} more for the top 10`; },""" + s[j:]
R("T ? +(BC.share(L.jp[k], T, BC.top(L).n) * y / T).toFixed(2) : 0; };", "T ? +(BC.rank(L).win * y / T).toFixed(2) : 0; };")
# ---- the page, the entry sheet and the result
R("<span>${T ? `You have ${T} ⭐ · about ${money(BC.share(L.jp[sel.k], T, BC.top(L).n))} so far` : 'One jackpot for all 7 categories'}</span>", "<span>${BC.line(L)}</span>")
R("At midnight the player with the most stars takes 30% of the jackpot. The other 70% is split by stars.", "At midnight the 10 players with the most stars share the jackpot: 1st takes 30%, and 2nd to 10th split the rest by stars.")
R("const starLine = y ? `Your share now: about <b>${money(share)}</b>` : 'Win a ⭐ to get a share of the pot';", "const starLine = BC.line(L);")
R("s: share.replace(/^\\d+ stars? · /, 'Your share now: ').replace('you’re in · ', '') }", "s: BC.line(lgS()) }")
R("<p class=\"gs-what\">Win stars, share tonight’s prize</p>", "<p class=\"gs-what\">The top 10 for stars share it</p>")
R("'Every win is 1 ⭐. Most stars takes 30%, stars share the rest'", "'Every win is 1 ⭐. The top 10 for stars share the jackpot'")
R("<p>At midnight the player with the <b>most stars</b> wins <b>30%</b> of the jackpot.</p>", "<p>At midnight the <b>10 players with the most stars</b> share the jackpot.</p>")
R("<p>Every star you win gets a share of the other <b>70%</b>: more stars, bigger share.</p>", "<p><b>1st</b> takes <b>30%</b>. <b>2nd to 10th</b> split the rest by stars.</p>")
R("<p>🏆 Most stars takes <b>30%</b></p><p>⭐ <b>70%</b> split by stars · more stars, more cash</p>", "<p>🏆 1st place takes <b>30%</b></p><p>⭐ 2nd to 10th split <b>70%</b> by stars</p>")
R("sub: 'One jackpot, seven categories'", "sub: 'The top 10 share one jackpot'")
# ---- the morning after
R("K = BC.top(O), me = y > K.n, won = BC.share(jp, y, K.n);", "r = BC.rank(O, 1, jp), K = BC.board(O, 1)[0], me = r.on && r.pos === 1, won = r.win;")
R("S.jpNews = { d: O.d, k, jp, y, me: me ? 1 : 0,", "S.jpNews = { d: O.d, k, jp, y, pos: r.pos, need: r.need, me: me ? 1 : 0,")
R("small: N.won ? 'You won last night' : 'Paid out last night',", "small: N.won ? `You finished ${BC.ord(N.pos)}` : 'Paid out last night',")
R("line: N.won ? `Your share of ${mo(N.jp)} for ${st(N.y)}` : `Shared by ${N.qn} players`,", "line: N.won ? `Your share of ${mo(N.jp)} for ${st(N.y)}` : `You had ${st(N.y)}, ${N.need} short of the top 10`,")
R("<p class=\"tp-p\">Most stars last night: ${N.kingN} ⭐</p>`;", "<p class=\"tp-p\">1st place with ${N.kingN} ⭐</p>`;")
# ---- start page
R("<p>Pick your category · <b class=\"bc-lp\">$' + pot.toLocaleString() + '</b> jackpot at midnight</p>", "<p>Pick your category · Top 10 share <b class=\"bc-lp\">$' + pot.toLocaleString() + '</b></p>")
R("<span class=\"ljp-big\"><i class=\"ljp-st\">🏆 <u>★</u> ${lead}</i></span><em class=\"ljp-sub\">to beat today</em>", "<em class=\"ljp-sub\">Beat its best photo</em>")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('topten ok')
