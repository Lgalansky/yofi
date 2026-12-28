"""The win sound and the coins belong to a right vote (Dec 28, 10:58, Larry). Runs last, after notick.py.
usage: python3 winright.py in.html out.html
- A wrong pick never shows a coin on the reels (it used to stop on coin, heart, something else).
- A mission's prize, its win sound and its three coins only land on a right pick. A wrong pick on the last vote doesn't count, so the bar waits there for the next right one. Same for the card pack.
- The daily streak coins and the "8 of 10 right" coins are also paid on a right pick.
- The five welcome votes have no right or wrong and still pay every time."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* winright */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
R("if (window.__spin) await window.__spin(agree && !noPay); }", "/* winright */ const wait = !agree && !!(D => D && D.left === 1)(window.__mrDlv && window.__mrDlv()); if (window.__spin) await window.__spin(agree && !noPay, wait); if (wait) ['v0', 'fin', 'mid', 'gv'].forEach(k => { if (typeof S.mr[k] === 'number') S.mr[k]++; }); }")
R("window.__spin = hit => new Promise(", "window.__spin = (hit, wait) => new Promise(")
R("dlv = D && D.left === 1 ? D : null; if (dlv) dSY(dlv);", "dlv = D && D.left === 1 && !wait ? D : null; if (dlv) dSY(dlv); if (wait) { armed = null; el.classList.remove('ls-arm'); }")
R(": ['c', 'h', sp || ELSE[spins % ELSE.length]];", ": ['h', ELSE[(spins + 1) % ELSE.length], sp || ELSE[spins % ELSE.length]];")
R("toast(D1.c ? 'Your next vote finishes the mission.' : `Your next vote wins the ${D1.nm}, whichever photo you pick.`);", "toast(D1.c ? 'Your next right pick finishes the mission.' : `Your next right pick wins the ${D1.nm}.`);")
R("if (S.votes >= 10 && ds.D.sn >= 3 &&", "if (agree && !noPay && S.votes >= 10 && ds.D.sn >= 3 &&")
R("  if (b.n >= 10) { if (b.ok >= 8)", "  if (b.n >= 10 && (ok || b.ok < 8)) { if (b.ok >= 8)")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('winright ok')
