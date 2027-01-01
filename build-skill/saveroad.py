# saveroad (Jan 1 2027, 22:45, Larry: "we just simplify and you save your progress and move through as you progress"). Runs after grabown.py, INSTEAD of citysteps.py.
#  The missions no longer start again at 8 AM. A player carries on at the mission they stopped at, in the same city, until all eight are done.
#  Then 500 coins and a card pack, and the next city opens at 8 AM (so at most one city a day; the quiz and Free Roll are once a day anyway).
#  The Daily Quiz stays daily: a row on top of Tonight in Games, every day. The Free Roll is already there.
#  Words: "Mission 5/8", "4 more missions open Santorini", "Paris complete". No "today", "Day 1".
#  usage: python3 saveroad.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# a new morning in an unfinished city: same road, same place
R("const m = M(), k = DK(), d = m.dy; if (d && d.k === k) {", "const m = M(), k = DK(), d = m.dy; if (d && d.k !== k && !d.fin && d.L.length) { /* saveroad */ d.k = k; d.gi = 0; if (S.dyN) { const P = d.ph = d.ph || {}; Object.entries(S.dyN).forEach(([i, o]) => { const q = P[i] = P[i] || { v: 0, c: 0 }; q.v += o.v || 0; q.c += o.c || 0; }); S.dyN = null; } delete m.cn; save(); } if (d && d.k === k) {")
R("    /* globemoment */ function globe(", "    const cityT = (d, nm) => { const l = d.L.length - d.dn.length; return l > 0 ? `${l} more mission${l === 1 ? '' : 's'} open${l === 1 ? 's' : ''} ${nm}` : `10 more votes open ${nm}`; };\n    /* globemoment */ function globe(")
R("f = d.fin ? 1 : Math.min(.9, d.dn.length / (T + 1));", "f = d.fin ? 1 : Math.min(.92, d.dn.length / T);")
R("`One city a day. Finish today to open ${PL[nx].nm}.`", "`${cityT(d, PL[nx].nm)}.`")
R("<b>Day ${q + 1} of ${N}${d.fin ? ' done' : ''}</b>", "<b>City ${q + 1} of ${N}${d.fin ? ' done' : ''}</b>")
R("`Day complete. ${place(lv + 1).nm} opens at 8 AM` : `${d.dn.length} of ${T} done today`", "`${place(lv + 1).nm} opens at 8 AM` : cityT(d, place(lv + 1).nm)")
R("<b>${d.fin ? 'Day complete' : 'Win a card pack'}</b>", "<b>${d.fin ? `${L.nm} complete` : 'Win a card pack'}</b>")
R("See my day</u>", "See my results</u>")
R("d.fin ? `Daily missions ${nT}/${nT}`", "d.fin ? `${L.nm} complete`")
R(": `Daily mission ${nI}/${nT}`", ": `Mission ${nI}/${nT}`")
R("left today` : 'New missions today', s: d.fin ? 'Day complete' : `Finish the day for ${FIN} coins`", "left` : 'New missions', s: d.fin ? `${place(M().lv || 1).nm} complete` : `Finish ${place(M().lv || 1).nm} for ${FIN} coins`")
R("title: 'Day complete!'", "title: `${place(M().lv || 1).nm} complete!`")
R("${row('Day complete', FIN)}", "${row(`${place(M().lv || 1).nm} complete`, FIN)}")
R("<li class=\"t\"><span>Today</span>", "<li class=\"t\"><span>Total</span>")
R("'Today’s road' : 'Today’s missions'", "'My road' : 'My missions'")
s = s.replace("${d.dn.length} of ${d.L.length} today`", "${d.dn.length} of ${d.L.length} done`")
s = s.replace("Day complete!</h3>", "City complete!</h3>")
# the quiz, every day, in Games
R("${frRow()}${chRow('crowd', 9)}${chRow('streak', 10)}</div>`;", "${qzRow()}${frRow()}${chRow('crowd', 9)}${chRow('streak', 10)}</div>`;\n  const qzRow = () => { const D = window.__d10, _h = 0; if (!D || !(S.photos || []).length || phase() === 'over') return ''; const a = new Date(Date.now() - 288e5), on = S.d10 && S.d10.d === `${a.getFullYear()}-${a.getMonth() + 1}-${a.getDate()}`, dn = on && (S.d10.p || []).length >= 10; return row(8, 'Daily Quiz', dn ? 'New quiz at 8 AM' : 'Up to <u>100</u> coins', dn ? inn('quiz', 'Done ✓') : btn('quiz', 'Play free', 'b s'), '').replace(/PM/, 'AM'); };")
R("else if (k === 'fr') window.__frPage();", "else if (k === 'quiz') { const q = window.__d10; if (q.ready()) q.final(); else { document.querySelector('#segJudge').click(); setTimeout(() => q.start(), 350); } } else if (k === 'fr') window.__frPage();")
# Jan 2 2027, 06:34, Larry: "What happened to the daily quizz." A road made before 8 AM had no quiz (it was closed at night), and a saved road never got it back.
#  The quiz day now runs 8 AM to 8 AM like everything else, so there is always one to play, and every road has it. A saved road without it gets it as the next mission.
R("today = () => $d(new Date()), hr = () => new Date().getHours(),", "today = () => $d(new Date(Date.now() - 288e5)), hr = () => { const h = new Date().getHours(); return h < 8 ? h + 24 : h; },")
R("qzDay = () => { const d = new Date(); return", "qzDay = () => { const d = new Date(Date.now() - 288e5); return")
R("if (mine()) { D().d = $d(new Date(Date.now() - 864e5));", "if (mine()) { D().d = $d(new Date(Date.now() - 864e5 - 288e5));")
R("ALL.filter(x => x !== 'quiz' || new Date().getHours() >= 8); // nights, the quiz is closed", "ALL.slice();")
R("if (d && d.k === k) {", "if (d && !d.fin && d.L.length && !d.L.includes('quiz')) { d.L.splice(d.i + (d.gap ? 0 : 1), 0, 'quiz'); save(); } if (d && d.k === k) {")
R("`Finish today to open ${JD.nx}`", "`Finish ${JD.nm} to open ${JD.nx}`")
R("? 'Tomorrow' : 'Tonight'}</b><em>${head()}", "? 'Tomorrow' : 'Today'}</b><em>${head()}")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('saveroad ok')
