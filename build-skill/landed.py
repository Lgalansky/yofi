# landed (Jan 2 2027, 16:11, Larry: "if you carry on playing it says Santorini open tomorrow?" -> "Yes"). Runs after stop50.py.
#  After landing, the Vote bar says where you are and when missions start: "You're in Santorini!" / "Missions start tomorrow, 8 AM" ("today" between midnight and 8 AM). Same words on the welcome screen, map, Missions page and profile.
#  usage: python3 landed.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
W = "${window.__at8()}"
R("window.__cfFly = () =>", "window.__at8 = () => `${new Date().getHours() < 8 ? 'today' : 'tomorrow'}, 8 AM`; const inC = n => n.replace(/^The /, 'the '); window.__cfFly = () =>")
R("<h3>City complete!</h3><p>${place((m.lv || 1) + 1).nm} missions start at 8 AM</p>", "<h3>You’re in ${inC(place((m.lv || 1) + 1).nm)}!</h3><p>Missions start " + W + "</p>")
R("lab = /* dayresult */ d.fin ? `${L.nm} complete` :", "lab = /* dayresult */ d.fin ? `City ${(m.lv || 1) % PL.length + 1} of ${PL.length}` :")
R("'New missions start at 8 AM'", "`Missions start " + W + "`")
R("`${PL[nx].nm} missions start at 8 AM.`", "`${PL[nx].nm} starts " + W + "`")
R("`${place(lv + 1).nm} missions start at 8 AM`", "`${place(lv + 1).nm} starts " + W + "`")
R("`${JD.nx} missions start at 8 AM`", "`${JD.nx} starts " + W + "`")
# 16:16, Larry: "Should read Jackpot duel $729, Play 1"
R("<h3>${of} jackpot</h3>", "<h3>Jackpot Duel ${of}</h3>")
# 16:18, Larry: "That's not the jackpot duel icon": his Jackpot Duel icon (assets/jackpotduel.jpg) in place of the trophy
i = s.index("JPD_IMG = 'data:") + 11; IMG = s[i:s.index("'", i)]
s = s.replace("window.__at8 = () =>", "window.__jpdIc = '" + IMG + "'; window.__at8 = () =>", 1)
R('<span class="mr-tl c dy-cup">${CUP}</span>', '<span class="mr-tl c jpd-t"><img src="${window.__jpdIc}" alt=""></span>')
i = s.rfind('</body>'); s = s[:i] + '<style>/* landed css */html body #shell #gmV#gmV .mr-tl.jpd-t{padding:0!important;background:none!important;border:0!important;overflow:hidden!important;border-radius:16px!important;box-shadow:0 3px 8px rgba(10,20,70,.3)!important}html body #shell #gmV#gmV .mr-tl.jpd-t img{display:block;width:100%!important;height:100%!important;max-width:none!important;object-fit:cover!important;border-radius:16px!important;transform:scale(1.02)}</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('landed ok')
