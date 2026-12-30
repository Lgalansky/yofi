"""Duel result alert (Dec 30, 13:13, Larry: "Great" to adding it). Runs last, after grabalert.py.
usage: python3 duelalert.py in.html out.html
- A fourth alert: "Did Milo win?" / "Your Photo Duel with Emma is in. Tap to see the result." A tap opens that duel's reveal. It never says who won.
- The ask bar also comes 3 votes after a first cash duel is entered: "Get duel alerts?". Once.
- One setting for all alerts: the Guard switch is now called "Alerts" and covers grabs and duel results.
- Simulated: profile > Settings > "Test: duel result alert". It uses a finished duel if there is one, or adds a test Photo Duel (no entry is taken)."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* duelalert */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert '/* grabalert */' in s
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# words
R("window.__gaMsg = (k, p, h) => { const n = alName(p), r = rvName(h);\n    return k === 'grab'", """/* duelalert */ const DN = { photo: 'Photo Duel', pairs: 'Pairs Duel', judge: 'Judge Duel', jp: 'Best of Category duel' };
  window.__gaMsg = (k, p, h, e) => { const n = alName(p), r = rvName(h);
    return k === 'duel' ? { t: e.pid ? `Did ${n} win?` : `Did you beat ${r}?`, b: `Your ${DN[e.kind]} with ${r} is in. Tap to see the result.` } : k === 'grab'""")
# one switch for everything
R("<b>Grab alerts</b><small>${S.gaOn ? 'On. We’ll tell you when a rival strikes' : 'Know when a rival strikes'}</small>", "<b>Alerts</b><small>${S.gaOn ? 'On for grabs and duel results' : 'For grabs and duel results'}</small>")
R('aria-label="Grab alerts" data-gasw', 'aria-label="Alerts" data-gasw')
R("<b>Grab alerts are on</b>", "<b>Alerts are on</b>")
# the ask after a first cash duel
R("if (g.b == null && grabbed()) { g.b = v; save(); }", "if (g.b == null && grabbed()) { g.b = v; save(); } if (g.c == null && window.__wait && window.__wait.Q().length) { g.c = v; save(); }")
R("const k = g.b != null && !g.bx ? 'b' :", "const k = g.c != null && !g.cx ? 'c' : g.b != null && !g.bx ? 'b' :")
R("<b>Get grab alerts?</b><small>${k === 'b' ?", "<b>${k === 'c' ? 'Get duel alerts?' : 'Get grab alerts?'}</b><small>${k === 'c' ? 'Know if you won' : k === 'b' ?")
# a waiting duel fills the mission bar's place, so the "voting mission" test doesn't apply to it
R("|| over || !d) return drop();", "|| over || !d && k !== 'c') return drop();")
# the lock screen
R("    window.__rlT = 1; let p = own().find(x => x.heldBy); const h = (p && p.heldBy) || RIVALS[0].h;", """    let ev = null; if (k === 'duel') { const W = window.__wait; ev = W.Q().find(e => W.state(e) === 'ready');
      if (!ev) { const q = best(own().filter(x => !x.heldBy)) || best(own()), rv = battleRival(q.cat), t = Date.now(); ev = { id: uid(), kind: 'photo', st: 1, pid: q.id, rs: (SEED.find(x => x.src === rv.src) || {}).id, h: RIVALS[1 % RIVALS.length].h, hand: { psn: 1, rev: 1 }, at: t - 6e4, t1: t - 5e4, t2: t - 1e3, ask: 1 }; W.Q().push(ev); save(); } }
    if (k !== 'duel') window.__rlT = 1; let p = ev ? own().find(x => x.id === ev.pid) || best(own()) : own().find(x => x.heldBy); const h = ev ? ev.h : (p && p.heldBy) || RIVALS[0].h;""")
R("    if (k !== 'grab') { if (p) {", "    if (k !== 'grab' && k !== 'duel') { if (p) {")
R("const m = window.__gaMsg(k, p, h), now", "const m = window.__gaMsg(k, p, h, ev), now")
R("${k === 'home' ? 'Close' : 'See the next alert'}", "${k === 'duel' ? 'Close' : 'See the next alert'}")
R("k === 'home' ? shut() : window.__gaLock(k === 'grab' ? 'dog' : 'home')", "k === 'duel' ? shut() : window.__gaLock(k === 'grab' ? 'dog' : k === 'dog' ? 'home' : 'duel')")
R("try { if (k === 'grab') { if (window.__ghCan(p.id))", "try { if (ev) window.__wait.reveal(ev.id); else if (k === 'grab') { if (window.__ghCan(p.id))")
R('id="mGa">Test: grab alerts on a lock screen</button>', 'id="mGa">Test: grab alerts on a lock screen</button><button class="btn quiet block" id="mGd">Test: duel result alert</button>')
R("  if ($('#mGa')) $('#mGa').onclick =", "  if ($('#mGd')) $('#mGd').onclick = () => { closeSheet(); setTimeout(() => window.__gaLock('duel'), 260); };\n  if ($('#mGa')) $('#mGa').onclick =")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('duelalert ok')
