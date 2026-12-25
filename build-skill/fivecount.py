"""The five welcome votes count (Dec 25, 12:12, user: "Ok" to the suggestion). Runs last, after startroutes.py.
usage: python3 fivecount.py in.html out.html
After the welcome voting a new player sees 5 of 20 in the Daily Free Roll and in the first Paris mission "Vote 20 times", instead of 0 of 20."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* fivecount */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("S.fvV = Math.min(GOAL, (S.fvV || 0) + 1); S.votes = (S.votes || 0) + 1;", "/* fivecount */ { const fd = window.__frD && window.__frD(); if (fd && (!S.dt || S.dt.d !== fd)) S.dt = { d: fd, b: S.votes || 0 }; } S.fvV = Math.min(GOAL, (S.fvV || 0) + 1); S.votes = (S.votes || 0) + 1;")
R("if (m.p0 == null) m.p0 = mine().length; m.wl = 4; save(); }", "if (m.p0 == null) m.p0 = mine().length; m.wl = 4; if (m.lv === 1 && m.i === 0 && S.fvV && (S.votes || 0) <= S.fvV) m.v0 = 0; save(); }")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('fivecount ok')
