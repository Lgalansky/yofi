"""Ten votes between a duel and the next unlock (Dec 25, 15:35, user: "After the photo dual. The pairs unlocked immediately. Thats not the rule. It needs to reveal in voting so it needs at least 10 votes."). Runs last, after welreel.py.
usage: python3 duelgap.py in.html out.html
The 10 votes were counted from the moment a duel was entered. A cash duel's result arrives while you vote (about 45 s later), so the next game could open one or two votes after it; a duel replayed from Games did the same.
Now any vote mission that opens a game needs 10 votes after the last duel result (S.mr.gv = the vote count at that moment)."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* duelgap */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("const FINN = 10, finStep", "/* duelgap */ const gap = (m, n, v) => m.gv == null ? v : Math.max(0, Math.min(v, n - 10 + (S.votes || 0) - m.gv));\n    window.__mrPlayed = () => { try { M().gv = S.votes || 0; save(); } catch (e) {} };\n    const FINN = 10, finStep")
R("v: m => (S.votes || 0) - m.fin,", "v: m => gap(m, FINN, (S.votes || 0) - m.fin),")
R("v: m => (S.votes || 0) - m.mid,", "v: m => gap(m, FINN, (S.votes || 0) - m.mid),")
R("L.endRw = L.win ? L.coins", "L.m.forEach((k, j) => { if (k.tap === vote && L.m[j + 1] && L.m[j + 1].pop) { const v0 = k.v; k.v = m => gap(m, k.n, v0(m)); } }); L.endRw = L.win ? L.coins")
R("window.__mrEv = k => { try { M().ev[k] = 1; save(); } catch (e) {} };", "window.__mrEv = k => { try { M().ev[k] = 1; if (/^(pd|prd|jd|prs)$/.test(k)) M().gv = S.votes || 0; save(); } catch (e) {} };")
R("S.gw = Q().filter(x => x !== e); save(); const F = LG_FEE;", "S.gw = Q().filter(x => x !== e); save(); if (window.__mrPlayed) window.__mrPlayed(); const F = LG_FEE;")
R("m.fin = (S.votes || 0) - 7; save();", "m.fin = (S.votes || 0) - 7; m.gv = null; save();")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('duelgap ok')
