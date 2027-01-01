# citysteps (Jan 1 2027, 22:22, Larry asked where a player starts after 5/8; "Yes let's preview"). Runs after grabown.py.
#  The eight missions still start again at 8 AM, but each one done counts towards the next city (S.mr.cn): 8 open it, in one day or several.
#  Never more than one city a day; what is over 8 carries on. Finishing all 8 in one day still wins the 500 coins and card pack.
#  A city opened this way unlocks the same games in the Games tab as one finished in a day (m.open).
#  The globe's plane sits as far along as the player is, and the globe and the road say how many more missions open the next city.
#  usage: python3 citysteps.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# 22:28, Larry ("Yes that seems better"): every day starts with the Daily Quiz and the Free Roll, then picks up at the first mission not played yet; the ones already played come last
R("const L = /* parissame */ ALL.filter(x => x !== 'quiz' || new Date().getHours() >= 8);", "const RS = (d && d.L.length && !d.fin ? d.L : ALL).filter(x => x !== 'quiz' && x !== 'roll'), r0 = d && !d.fin ? Math.max(0, RS.findIndex(x => !d.dn.includes(x))) : 0, L = /* parissame */ ['quiz', 'roll'].concat(RS.slice(r0), RS.slice(0, r0)).filter(x => x !== 'quiz' || new Date().getHours() >= 8);")
R("if (d.L[2] === 'duel' && !d.fin", "if (d.L[2] === 'duel' && !d.rt && !d.fin")
R("m.dy = { k, L, i: 0, gap: 1,", "m.dy = { k, L, rt: 1, i: 0, gap: 1,")
R("if (d && d.fin) m.lv = (m.lv || 1) + 1;", "if (d) { m.cn = (m.cn || 0) + (d.fin ? 8 : Math.min(8, d.dn.length)); if (m.cn >= 8) { m.cn -= 8; m.open = Math.max(m.open || 0, (m.lv || 1) >= 2 ? 4 : 3); m.lv = (m.lv || 1) + 1; } } /* citysteps */")
R("    /* globemoment */ function globe(", "    const cityN = d => Math.min(8, (M().cn || 0) + (d.fin ? 8 : d.dn.length)), cityT = (d, nm) => { const l = 8 - cityN(d); return l > 0 ? `${l} more mission${l === 1 ? '' : 's'} open${l === 1 ? 's' : ''} ${nm}` : `${nm} opens at 8 AM`; };\n    /* globemoment */ function globe(")
R("f = d.fin ? 1 : Math.min(.9, d.dn.length / (T + 1));", "f = d.fin ? 1 : Math.min(.92, cityN(d) / 8);")
R("`One city a day. Finish today to open ${PL[nx].nm}.`", "`${cityT(d, PL[nx].nm)}.`")
R("<b>Day ${q + 1} of ${N}${d.fin ? ' done' : ''}</b>", "<b>City ${q + 1} of ${N}${d.fin ? ' done' : ''}</b>")
R("`${d.dn.length} of ${T} done today`}</p><div class=\"jn-m\"", "cityT(d, place(lv + 1).nm)}</p><div class=\"jn-m\"")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('citysteps ok')
