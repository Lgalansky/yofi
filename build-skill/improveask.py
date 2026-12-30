"""Nothing suggests Improve unless the player can afford it (Dec 30, 10:55 "we cannot show it if no coins to improve"). Runs last, after improvelock.py.
usage: python3 improveask.py in.html out.html
- The Photo Bank banner already checked. Now also: the welcome-back jar pop (counts the coins about to be collected; otherwise its link is My gallery), the "You've got X coins" pop, the Photo Grab result (just "Back to voting"), and the banner's older "can reach" state."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* improveask */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("return window.__cbkBank(F.some(x => x.s.total >= Q0) ? null : F.sort((x, y) => y.s.total - x.s.total)[0]); }", "/* improveask */ const w0 = (S.gems || 0) + n; return window.__cbkBank(F.some(x => x.s.total >= Q0) ? null : F.filter(x => (fixCost(x) || 0) <= w0).sort((x, y) => y.s.total - x.s.total)[0] || null); }")
R("const tp = p || S.photos.slice().sort((a, b) => b.s.total - a.s.total)[0]; if (!tp) return;", "const can = x => x && x.s && !x.heldBy && (fixCost(x) || 0) <= g, tp = can(p) ? p : S.photos.filter(can).sort((a, b) => b.s.total - a.s.total)[0]; if (!tp) return;")
R("""/* raidback */ RV.win ? `<button class="rv-btn navy" data-vote>Back to voting</button><button class="rv-lk" data-imp="${me.id}">Improve ${esc(alName(me))}</button>`""", """/* raidback */ RV.win || (fixCost(me) || 0) > (S.gems || 0) ? `<button class="rv-btn navy" data-vote>Back to voting</button>${(fixCost(me) || 0) > (S.gems || 0) ? '' : `<button class="rv-lk" data-imp="${me.id}">Improve ${esc(alName(me))}</button>`}`""")
R("    if (g && g.p && (g.ready || /can reach|can score|Get .+ to \\d|Improve/.test(g.t || ''))) {", "    if (g && g.p && (fixCost(g.p) || 0) <= (S.gems || 0) && (g.ready || /can reach|can score|Get .+ to \\d|Improve/.test(g.t || ''))) {")
# Double Coins only pops on the Vote screen, not over Improve (the boost still runs)
R("setTimeout(() => { try { if ($('#coach').classList.contains('on') || $('#sheet').classList.contains('on')) return;\n        celebrate({ src: '', score: '', title: '2× coins is on!'", "setTimeout(() => { try { if ($('#coach').classList.contains('on') || $('#sheet').classList.contains('on') || $('#panes').dataset.at !== 'judge') return;\n        celebrate({ src: '', score: '', title: '2× coins is on!'")
# the welcome-back pop collects the jar before it opens Improve, so the coins check must not step in first
R("b.closest(SKIP) || b.closest('#fv')) return;", "b.closest(SKIP) || b.closest('#fv, #dp')) return;")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('improveask ok')
