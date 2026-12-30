"""Day complete shows how your photo did (Dec 30, 20:30, Larry: "Next mission should be daily mission 1/7 etc. Also day complete should show you your photo voting results for the day and earning etc"). Runs last, after dayroad.py.
usage: python3 dayresult.py in.html out.html
- The tab on the Vote bar says "Daily mission 1/7", in every state.
- Day complete: today's best photo with how many voters picked it, your own voting (right of all), and the coins of the day by source with a total. Tap the bar afterwards to see it again.
- Counted per day in S.mr.dy: ph = { photo id: { v: votes, c: coins } } (the Photo Bank's own simulated votes, plus the ones that came in overnight), vn / vr / ve = your votes, right ones, coins from them, jc = coins collected from the Photo Bank, inn = every coin that came in. Games and extras = what came in, less voting, the Photo Bank and the quiz.
- "13 of 22 voters": the votes are the Photo Bank's, the 22 comes from the photo's win rate (judgeRate), so it is simulated until there are real voters."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* dayresult */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert '/* dayroad */' in s
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# ---- the tab ----
R("lab = d.fin ? L.nm : d.gap ? (!d.cu && d.i >= d.L.length ? 'Finish your day' : 'Next mission') : d.cu ? 'Finish your day' : `Mission ${d.i + 1} of ${d.L.length}`;",
  "nT = d.L.length, nI = d.cu || d.i >= nT ? (d.sk.length ? d.L.indexOf(d.sk[0]) + 1 : nT) : d.i + 1, lab = /* dayresult */ d.fin ? `Daily missions ${nT}/${nT}` : `Daily mission ${nI}/${nT}`;")
R("${place((m.lv || 1) + 1).nm} opens at 8 AM</p></div>`;", "Tap to see how you did</p></div>`;")
R("const q = dy(); if (q.fin || q.gap) window.__rvOpen('photos');", "const q = dy(); if (q.fin) { results(); return; } if (q.gap) window.__rvOpen('photos');")
# ---- counting the day ----
R("function jarAdd(n, p) { if (!(n > 0)) return;", "/* dayresult */ const dyAdd = (p, v, c) => { const d = S.mr && S.mr.dy; if (!d || !p) return; const old = d.fin || d.k !== new Date(Date.now() - 8 * 36e5).toDateString(), M = old ? (S.dyN = S.dyN || {}) : (d.ph = d.ph || {}), o = M[p.id] = M[p.id] || { v: 0, c: 0 }; o.v += v; o.c += c; }; // after the day is done, and overnight, votes count for the next day\nfunction jarAdd(n, p) { if (!(n > 0)) return; if (p) dyAdd(p, Math.max(1, Math.round(n / (GAL.BASE * galMult(p.s.total)))), n);")
R("S.jarVF[p.id] = f - k; got += k * u; });", "S.jarVF[p.id] = f - k; if (k) dyAdd(p, k, Math.max(0, Math.min(k * u, room - got))); got += k * u; });")
R("S.gems += n; S.vgJar = 0; S.vgJarN = 0;", "if (S.mr && S.mr.dy && !S.mr.dy.fin) S.mr.dy.jc = (S.mr.dy.jc || 0) + n; S.gems += n; S.vgJar = 0; S.vgJarN = 0;")
R("S.gems += earn; meterAdd(earn);", "S.gems += earn; meterAdd(earn); if (S.mr && S.mr.dy && !S.mr.dy.fin) { const d = S.mr.dy; d.vn = (d.vn || 0) + 1; if (agree) d.vr = (d.vr || 0) + 1; d.ve = (d.ve || 0) + earn; }")
R("const gift = 250 * Math.min(3, days || 0), B = bank(),", "S.dyNt = { t: Date.now(), L: O.list.filter(x => x.p).map(x => [x.p.id, x.v || 0, x.c || 0]) }; const gift = 250 * Math.min(3, days || 0), B = bank(),")
R("first: first ? 1 : 0 }; m.v0 = m.dy.v0;", "first: first ? 1 : 0 }; m.v0 = m.dy.v0; m.dy.ph = S.dyN || {}; S.dyN = null; lastG = null;")
R("const d = M().dy, m = M(); if (!d || d.fin) { since = 0; return; }", "const d = M().dy, m = M(); if (d && !d.fin && S.dyNt) { if (!Object.keys(d.ph = d.ph || {}).length) S.dyNt.L.forEach(([i, v, c]) => { if (v) d.ph[i] = { v, c }; }); S.dyNt = null; } if (d && !d.fin) { const g = Math.floor(S.gems || 0); if (lastG != null && g > lastG) d.inn = (d.inn || 0) + g - lastG; lastG = g; } if (!d || d.fin) { since = 0; return; }")
R("let bin = 0; /* dayroad */", "/* dayroad */")
# ---- the results ----
i = s.index("    function finish() { const d = dy(), m = M(),"); j = s.index('\n', i)
s = s[:i] + r"""    let lastG = null;
    function finish() { const d = dy(), m = M(); d.fin = 1; ownT = Date.now(); m.open = Math.max(m.open || 0, d.first ? 1 : 3); d.qz = S.d10 && S.d10.d === new Date().toDateString() ? S.d10.got || 0 : 0; save(); results(1); }
    function results(pays) { const d = dy(), m = M(), N = place((m.lv || 1) + 1), F = n => Math.round(n).toLocaleString('en-US');
      const L = mine().map(p => ({ p, ...((d.ph || {})[p.id] || { v: 0, c: 0 }) })).sort((a, b) => b.v - a.v || b.p.s.total - a.p.s.total), top = L[0], pv = L.reduce((n, x) => n + x.v, 0), pc = L.reduce((n, x) => n + x.c, 0);
      const seen = top ? Math.max(top.v, Math.round(top.v / Math.max(.2, judgeRate(top.p) / 100))) : 0, pct1 = seen ? Math.round(top.v / seen * 100) : 0, vn = d.vn || 0, vr = d.vr || 0, ve = d.ve || 0, qz = d.qz || 0, gm = Math.max(0, (d.inn || 0) - ve - (d.jc || 0) - qz), tot = pc + ve + qz + gm + FIN;
      const row = (t, n) => n > 0 ? `<li><span>${t}</span><b>${COIN}${F(n)}</b></li>` : '';
      const ph = top ? `<div class="dz-p"><img src="${top.p.src}" alt=""><div>${top.v ? `<b><i class="mr-nm">${nm(top.p)}</i> got ${top.v} vote${top.v === 1 ? '' : 's'}</b><span class="mr-bar"><i style="width:${Math.max(4, pct1)}%"></i></span><small>${pct1}% of ${seen} voters picked it</small>${L.length > 1 && pv > top.v ? `<small>All your photos: ${pv} votes</small>` : ''}` : `<b><i class="mr-nm">${nm(top.p)}</i> is in the voting</b><small>First results tomorrow morning</small>`}</div></div>` : '';
      const you = vn ? `<div class="dz-y"><b>You picked ${vr} of ${vn} right</b><em>${Math.round(vr / vn * 100)}%</em></div>` : '';
      window.__rgOk = Date.now() + 1500; celebrate({ src: '', score: '', title: 'Day complete!', text: `<div class="dz">${ph}${you}<ul>${row('Your photos', pc)}${row('Your voting', ve)}${row('Daily Quiz', qz)}${row('Games and extras', gm)}${row('Day complete', FIN)}<li class="t"><span>Today</span><b>${COIN}${F(tot)}</b></li></ul></div><span class="dz-n">${N.nm} opens ${new Date().getHours() < 8 ? 'at 8 AM' : 'tomorrow'}.</span>`, cta: pays ? `Collect ${FIN} coins` : 'Keep voting', onCta: () => { if (!pays) { vote(); return; } pay(FIN); if (window.__albMore && window.__albMore()) setTimeout(() => window.__albMission(), 1700); }, later: '', onLater: null });
      dress(A[N.bg], 'mr-view', 1); const b = document.querySelector('#coach .crbox'); if (b) b.classList.add('dzb'); if (!pays) popX(vote); }""" + s[j:]
P = 'html:is(#dyA,#dyB,#dyC,#dyD,#dyE,#dyF,#dyG,#dyH,#dyQ,html) body:is(#dyI,#dyJ,#dyK,#dyL,#dyM,#dyN,#dyO,#dyP,#dyR,body) '
F = "font-variation-settings:'opsz' 9"; Nu = '"Nunito Sans",sans-serif'
css = ['#coach .dzb .cr-photo,#coach .dzb .mr-star{display:none!important}', '#coach .dzb .mr-cf{z-index:0!important}', '#coach .dzb .dz{position:relative;z-index:3}', '#coach .dzb p,#coach .dzb .cr-t{position:relative;z-index:2}', '#coach .dzb .dz{box-sizing:border-box;width:100%;margin:4px 0 10px;padding:13px 14px 6px;border-radius:20px;background:#FFFDF4;color:#0B1550;text-align:left;text-shadow:none}',
 '#coach .dz .dz-p{display:flex;align-items:center;gap:13px;padding-bottom:12px}', '#coach .dz .dz-p>img{flex:none;width:92px;height:92px;border-radius:14px;object-fit:cover;box-shadow:0 2px 8px rgba(20,40,100,.3)}', '#coach .dz .dz-p>div{flex:1;min-width:0}', '#coach .dz .dz-p b{display:block;margin:0;font:900 20px/1.15 Fraunces,Georgia,serif;' + F + ';color:#0B1550}', '#coach .dz .mr-nm{color:#8E2530;font-style:italic}', '#coach .dz .mr-bar{display:block;height:13px;margin:8px 0 6px;border-radius:9px;background:#D5E3FB;overflow:hidden}', '#coach .dz .mr-bar>i{display:block;height:100%;border-radius:9px;background:linear-gradient(#3F86FF,#0A46DB)}', '#coach .dz small{display:block;font:800 14px/1.3 ' + Nu + ';color:#2D4E86}',
 '#coach .dz .dz-y{display:flex;align-items:center;justify-content:space-between;padding:10px 13px;border-radius:13px;background:#E4EEFF}', '#coach .dz .dz-y b{margin:0;font:900 16px/1.2 ' + Nu + ';color:#0B1550}', '#coach .dz .dz-y em{font:900 20px/1 Fraunces,Georgia,serif;' + F + ';color:#0A3FD4}',
 '#coach .dz ul{list-style:none;margin:8px 0 0;padding:0}', '#coach .dz li{display:flex;align-items:center;justify-content:space-between;padding:6px 2px;font:800 16px/1.2 ' + Nu + ';color:#2D4E86}', '#coach .dz li b{display:inline-flex;align-items:center;gap:6px;margin:0;font:900 16px/1 ' + Nu + ';color:#0B1550}', '#coach .dz li.t{margin-top:4px;padding:9px 2px 8px;border-top:2px solid #E9DDBF;font:900 20px/1 Fraunces,Georgia,serif;' + F + ';color:#0B1550}', '#coach .dz li.t b{font:900 22px/1 Fraunces,Georgia,serif;' + F + '}',
 '#coach .dz-n{display:block;font:800 16px/1.3 ' + Nu + ';color:#fff}', '#gmV .gm-mis{white-space:nowrap}']
css = '\n'.join(','.join(P + x for x in c.split('{', 1)[0].split(',')) + '{' + c.split('{', 1)[1] for c in css)
i = s.rfind('</body>'); s = s[:i] + '<style>/* dayresult css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('dayresult ok')
