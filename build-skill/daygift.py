"""Day 2 welcome (Dec 30, 12:55 "Ok fix one", 13:01 "Ok" to the pictures). Runs last, after allmissions.py.
usage: python3 daygift.py in.html out.html
- The first visit of each new day adds a Daily gift to "While you were away": 250 coins for each day since the last visit, up to 3 days (750). Daily players get the same 250 a day, so staying away never pays more. It also shows for players with no photo yet, and when the app was left open overnight. Nobody gets it on the day they sign up.
- Without a grab scene, a blue panel shows how close the next game is ("Next: open Photo Duel", "3 missions left in Paris").
- Fixed: this pop used to empty the Photo Bank without paying it. It now pays the bank or the overnight votes, whichever is more, and starts the next 3 hours. If the bank had coins, the next 20 votes pay double as after any Collect, without a second pop."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* daygift */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# the pop: a gift row and the next game
R("max = g ? 2 : 3, rows = o.rows.slice(0, max)", "gf = o.gift || 0, max = (g ? 2 : 3) - (gf ? 1 : 0), nx = gf && !sp && window.__mrNext ? window.__mrNext() : null, rows = o.rows.slice(0, max)")
R('<div class="cbk-rows n${rows.length}${sp ? \' sp\' : \'\'}">${rows.map(', '<div class="cbk-rows n${rows.length + (gf ? 1 : 0)}${sp ? \' sp\' : \'\'}">${gf ? `<div class="cbk-row gft" style="--i:0"><u aria-hidden="true">🎁</u><span><b data-f="23">Daily gift</b><small>${o.days} day${o.days === 1 ? \'\' : \'s\'} away</small></span><em>${COIN}+${gf}</em></div>` : \'\'}${rows.map(')
R("<b data-f=\"23\">${esc(alName(x.p))}</b></span><em>${COIN}+${x.c}</em></div>`).join('')}</div>${moreT}", "<b data-f=\"23\">${esc(alName(x.p))}</b>${gf ? `<small>${x.sub}</small>` : ''}</span><em>${COIN}+${x.c}</em></div>`).join('')}</div>${moreT}${nx ? `<div class=\"cbk-nx\"><b>${nx.t}</b><small>${nx.s}</small><u>${[0, 1, 2, 3].map(i => `<i class=\"${i < nx.d ? 'on' : ''}\"></i>`).join('')}</u></div>` : ''}")
# commas, and the total is fitted again once it has counted up
R("<span data-n>+${n}</span>", "<span data-n>+${n.toLocaleString()}</span>")
R("btn.textContent = `Collect ${n} coin", "btn.textContent = `Collect ${n.toLocaleString()} coin")
R("N.textContent = '+' + Math.round(n * (1 - Math.pow(1 - k, 3)));", "N.textContent = '+' + Math.round(n * (1 - Math.pow(1 - k, 3))).toLocaleString();")
R("if (d.isConnected) N.textContent = '+' + n; }, 1300);", "if (d.isConnected) { N.textContent = '+' + n.toLocaleString(); fitT(); } }, 1300);")
# what the first visit of the day pays
i = s.index("window.__cbkDay = (held, O, fly, st) =>"); j = s.index("\n", i)
s = s[:i] + """/* daygift */ window.__cbkDay = (held, O, fly, st, days) => { const gift = 250 * Math.min(3, days || 0), B = bank(), jar = B.n, own = B.rows.length && jar >= O.coins, c = own ? jar : O.coins, rows = own ? B.rows.map(x => ({ ...x, sub: 'Photo Bank' })) : O.list.map(x => ({ p: x.p, sub: `${x.v} new vote${x.v === 1 ? '' : 's'}`, c: x.c }));
    return window.__cbk({ rows, n: c + gift, gift, days, line: gift ? 'Welcome back!' : line(O.votes, O.list.length), grab: held || null, blk: st ? blkP(st) : null, link: O.list.length ? gal : null,
      pay: b => { if (jar > 0) { window.__wbQ = Date.now() + 6000; S.vgJar = c; S.gems = (S.gems || 0) + gift; save(); jarCollect(); } else fly(c + gift, b); } }); };""" + s[j:]
R("S.boostMax = S.boostN; setTimeout(() => { try { if (", "S.boostMax = S.boostN; setTimeout(() => { try { if (window.__wbQ > Date.now()) return; if (")
# who gets it: whole days since the last visit; also when the app was only hidden overnight
R("window.__dbLast = S.lastSeen || 0; const DB_LAST = S.lastSeen || 0, dayOf = t => new Date(t).toDateString(), TODAY = () => dayOf(Date.now());", """window.__dbLast = S.lastSeen || 0; let DB_LAST = S.user ? S.lastSeen || 0 : 0, HID = 0; const dayOf = t => new Date(t).toDateString(), TODAY = () => dayOf(Date.now());
  const daysAway = () => DB_LAST ? Math.max(0, Math.min(3, Math.round((new Date(TODAY()) - new Date(dayOf(DB_LAST))) / 864e5))) : 0;
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden') HID = Date.now(); else if (HID && S.user && dayOf(HID) !== TODAY()) DB_LAST = HID; });""")
R("const O = overnight(hrs); if (!O.list.length && !raidedP) return false;", "const O = overnight(hrs), DA = daysAway(); if (!O.list.length && !raidedP && !DA) return false;")
R("return window.__cbkDay(raidedP, O, fly, bk); }", "return window.__cbkDay(raidedP, O, fly, bk, DA); }")
R("window.__dayPop = () => { if (!S || !S.user ||", "window.__dayPop = () => { if (S && !S.user) DB_LAST = 0; if (!S || !S.user ||")
# the next game on the road
R("    window.__mrDone = () => {", """    window.__mrNext = () => { try { const { m, L, k } = cur(), d = Math.min(4, m.fin != null ? 4 : m.i), l = 4 - d, v = l ? 0 : toGo(k, m); return { d, t: L.win ? `Next: ${L.prize}` : `Next: open ${L.prize}`, s: l ? `${l} mission${l === 1 ? '' : 's'} left in ${L.nm}` : v > 0 && v < 1e6 ? `${v} vote${v === 1 ? '' : 's'} left in ${L.nm}` : `${L.nm} is done` }; } catch (e) { return null; } };
    window.__mrDone = () => {""")
P = 'html:is(#ckA,#ckB,#ckC,#ckD,#ckE,#ckF,#ckG,html) body:is(#ckH,#ckI,#ckJ,#ckK,#ckL,#ckM,#ckN,body) #dp#dp.cbk '
css = '\n'.join([P + '.cbk-row.gft>u,' + P + '.cbk-row.gft~.cbk-row>img{width:74px!important}', P + '.cbk-row small{white-space:nowrap}', P + '.cbk-row em{min-width:0;padding-left:10px}', P + '.cbk-row.gft span b{white-space:nowrap}', '@media (max-width:380px){' + P + '.cbk-row em{font-size:20px;gap:4px;padding-left:7px}' + P + '.cbk-row.gft>u,' + P + '.cbk-row.gft~.cbk-row>img{width:62px!important}}', P + '.cbk-row.gft>u{width:96px;height:64px;flex:none;display:grid;place-items:center;font-size:42px;line-height:1;text-decoration:none}', P + '.sp .cbk-row.gft>u{height:52px;font-size:36px}',
 P + '.cbk-nx{margin:4px 0 2px;padding:11px 14px 13px;border-radius:17px;background:#E6EFFD;border:1.5px solid #A9C6F5;text-align:left}', P + ".cbk-nx b{display:block;font:900 20px/1.15 Fraunces,serif;font-variation-settings:'opsz' 9;color:#1E2F55}",
 P + '.cbk-nx small{display:block;margin-top:2px;font:800 15px/1.2 "Nunito Sans",sans-serif;color:#3D5078}', P + '.cbk-nx u{display:flex;gap:6px;margin-top:9px;text-decoration:none}', P + '.cbk-nx i{flex:1;height:9px;border-radius:9px;background:#C5D6F2}', P + '.cbk-nx i.on{background:linear-gradient(#5B95FF,#2A5FDC)}'])
i = s.rfind('</body>'); s = s[:i] + '<style>/* daygift css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('daygift ok')
