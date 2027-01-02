# rolltime (Jan 2 2027, 11:41-12:11, Larry: "Daily free roll. Is it clear it is 9pm" -> stays at 8 PM). Runs after votesonly.py, last.
#  The Free Roll's time shows where players first meet it: "$100 / Winners 8 PM" on the mission bar, an "8 PM" tag on its tile on the Missions road (until the result, entered or not). From 8 PM it says tomorrow.
#  Also: locks in Games show the real mission number for the city ("MISSION 3" Pairs Duel, "MISSION 7" Judge Duel), no fixed 4, 6, 8.
#  usage: python3 rolltime.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R(""": `<b class="dy-d">${k.rw}</b>`, we = wd(),""", """: `<b class="dy-d">${k.rw}</b>${x === 'roll' ? /* rolltime */ `<b class="dy-t">${new Date().getHours() < 20 ? 'Winners' : 'Tomorrow'}<br>8 PM</b>` : ''}`, we = wd(),""")
R("""<span class="jn-o"><img src="${k.img()}" alt=""></span>${dn ?""", """<span class="jn-o"><img src="${k.img()}" alt=""></span>${x === 'roll' && (!sk || dn) && (!dn || (S.frEntry && window.__frD && S.frEntry.d === window.__frD())) ? '<i class="jn-tm">8 PM</i>' : ''}${dn ?""")
R("${[0, 4, 6, 8][NEED[k]]}", "${window.__mrNo(NEED[k])}", 2)
R("window.__mrGate = h => {", "window.__mrNo = n => { const L = (M().dy || {}).L || [], i = L.indexOf(['', 'duel', 'pduel', 'judge'][n]); return (i < 0 ? [0, 5, 3, 7][n] : i + 1); };\n  window.__mrGate = h => {")
i = s.rindex('</body>'); s = s[:i] + "<style>/* rolltime */html body #studio .jn .jn-tm{position:absolute;z-index:3;left:-26px;top:-4px;padding:4px 8px;border-radius:99px;background:#0E1F4D;color:#fff;border:2px solid #fff;font:900 14px/1 'Nunito Sans',sans-serif;white-space:nowrap;box-shadow:0 2px 5px rgba(10,20,60,.35)}</style>\n" + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('rolltime ok')
