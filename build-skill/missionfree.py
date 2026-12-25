"""Already in the Free Roll: mission 2 is a game (Dec 25, 23:30, user: "a good load of people will hit missions 2 and have nothing to do", 23:40: "Pairs is suppose to appear in the slot like all games"). Runs last, after signart.py.
usage: python3 missionfree.py in.html out.html
- Paris, for a player who is in today's Free Roll before mission 1 ends: vote 20, Pairs, vote 20 (card pack), get your photo up a level (70, 80 or 90). Then vote 10 to unlock Photo Duel, as before. Pairs lands on the reels on the 20th vote, then opens.
- Everyone else keeps vote, Free Roll, vote, Pairs. The choice is stored in S.mr.fe (the level), so it never switches halfway. Later Paris levels do the same, ending with a Judge Duel."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* missionfree */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("    const cur = () => { const m = M(), L = place(m.lv),", """    /* missionfree */ // Paris for someone who entered the Free Roll before mission 2: vote, Pairs, vote, get your photo up a level
    const PF = {}; const tgt = p => { const v = p.s.total; return v < 70 ? 70 : v < 80 ? 80 : v < 90 ? 90 : 0; };
    const upStep = Object.assign(goldStep(), { rw: 50, last: 1, st: 'Level up', t: () => { const p = newP(), m = M(); return p ? `Get ${nm(p)} to ${m.tg || tgt(p) || 90}` : 'Get a photo to 70'; }, v: m => { const p = newP(); if (!p) return 0; if (m.i !== 3) return 0; if (m.tg == null) { m.tg = tgt(p); try { save(); } catch (e) {} } return p.s.total >= m.tg ? 1 : 0; },
      s: () => { const p = newP(), m = M(), t = m.tg || 70; return !p ? 'Add a photo to start.' : p.s.total >= t ? 'Done!' : `Just ${t - p.s.total} point${t - p.s.total === 1 ? '' : 's'} to go.`; }, pct: () => { const p = newP(); return p ? Math.min(100, Math.round(p.s.total / (M().tg || 70) * 100)) : 0; }, pg: () => { const p = newP(); return `${p ? p.s.total : 0}/${M().tg || 70}`; } });
    const placeM = lv => { const L = place(lv); if (M().fe !== lv) return L; return PF[lv] || (PF[lv] = Object.assign({}, L, { fin: null, m: [L.m[0], pairsStep, L.m[2], lv === 1 ? upStep : Object.assign({}, JD(), { last: 1 })] })); };
    const cur = () => { const m = M(), L = placeM(m.lv),""")
R("function road() { const m = M(), li = m.lv - 1, L = place(m.lv),", "function road() { const m = M(), li = m.lv - 1, L = placeM(m.lv),")
R("      if ((window.__dlvHold || 0) > Date.now()) { since = 0; return; }", "      { const f = M(); if (place(f.lv).nm === 'Paris' && !f.i && f.fe !== f.lv && frIn()) { f.fe = f.lv; save(); } }\n      if ((window.__dlvHold || 0) > Date.now()) { since = 0; return; }")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('missionfree ok')
