"""No more "+15, 1-day streak" (Dec 29, 10:33, "Also don't like 15 streak. Remove that"). Runs last, after x2right.py.
usage: python3 nostreak.py in.html out.html
- The 15 coins and the coin burst after the 3rd vote of each session are gone, and so is the "Streak started!" message that would have shown in their place.
- "Need more coins?" promised "15 bonus coins every 3 votes"; it now says what a right pick pays (10 or more)."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* nostreak */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("if (agree && !noPay && S.votes >= 10 && ds.D.sn >= 3 && !ds.D.got.includes(ds.si)) {", "/* nostreak */ if (false) {")
R("save(); paintFlame(); toast(D.streak === 1 ? '🔥 Streak started! Vote 3 tomorrow to keep it' : `🔥 ${D.streak}-day streak!`); }", "save(); paintFlame(); }")
R("const bonus = typeof STREAK_GEMS === 'number' ? STREAK_GEMS : 15;", "const bonus = CFG.VOTE + 5;")
R('<p class="cpx-t1">${bonus} bonus coins every 3 votes</p><p class="cpx-t2">Plus coins for every vote!</p>', '<p class="cpx-t1">${bonus} coins or more</p><p class="cpx-t2">every time you pick the winner</p>')
R("+${STREAK_GEMS}`, sub: 'every session of 3 votes, plus coins for every vote'", "+${CFG.VOTE + 5}`, sub: 'or more every time you pick the winner'")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nostreak ok')
