"""First grab in level 1 instead of the Daily Free Roll (Dec 26, 19:38, user: "Let's bring raids into level 1 instead of daily free roll"). Runs last, after duelcards.py.
usage: python3 grablv1.py in.html out.html
- Paris: vote 20, grab a rival's photo (win or lose, it counts), vote 20 (card pack), Pairs, vote 10 to unlock Photo Duel. The same for everyone, so missionfree.py's other path is switched off.
- Grabs open when mission 1 is done. Rivals can't grab from a player until Paris is finished.
- Lake Como unlocks Judge Duel (it was Photo Grabs); The Alps pays 500 coins (it was Judge Duel).
- The Free Roll stays on the start page and in Games."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* grablv1 */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("    // two patterns take turns", "    /* grablv1 */ const GR1 = () => Object.assign(GR(), { st: 'First grab', t: () => 'Grab a rival’s photo', n: 1, v: m => m.ev.gr1 ? 1 : 0, s: () => 'Win it and it earns for you.', rw: 50, gr1: 1 });\n    // two patterns take turns")
R("mk: games(20, () => frStep, () => pairsStep)", "mk: games(20, () => GR1(), () => pairsStep)")
R("prize: 'Photo Grabs', img: () => ST_IMG, next: 'Vote 30 times, then play it.'", "prize: 'Judge Duel', img: () => JDL_IMG, next: 'Vote 30 times, then play it.'")
R("{ nm: 'The Alps', bg: 'alps', prize: 'Judge Duel', img: () => JDL_IMG, next:", "{ nm: 'The Alps', bg: 'alps', next:")
R("if (place(f.lv).nm === 'Paris' && !f.i && f.fe !== f.lv && frIn()) { f.fe = f.lv; save(); }", "if (f.fe) { f.fe = 0; save(); }")
R("act: n.fr ? 'Tap to enter free' : 'Tap to play'", "act: n.fr ? 'Tap to enter free' : /Grab|grab/.test(n.st) ? 'Tap to grab a photo' : 'Tap to play'")
R("window.__mrGrab = () => !!window.__rlT || window.__mrOpen() >= 3;", "window.__mrGrab = () => { if (window.__rlT || window.__mrOpen() >= 1) return true; const m = M(); return m.lv > 1 || m.i >= 1; };")
R("window.__mrLock('Photo Grabs', 3)", "window.__mrLock('Photo Grabs', 1)", 2)
R("'🔒 Photo Grabs open after Lake Como'", "'🔒 Vote 20 times to open grabs'", 2)
R("'Photo Grab': [3, rivals], 'Photo Grabs': [3, rivals], 'Judge Duel': [4, judgeDuel]", "'Photo Grab': [0, rivals], 'Photo Grabs': [0, rivals], 'Judge Duel': [3, judgeDuel]")
R("pp: 2, cpp: 2, qs: 4, cqs: 4 }", "pp: 2, cpp: 2, qs: 3, cqs: 3 }", 2)
R("2: 'Pairs Duel', 4: 'Judge Duel' }", "2: 'Pairs Duel', 3: 'Judge Duel' }")
R("if (window.__mrOpen && window.__mrOpen() < 4) return;", "if (window.__mrOpen && window.__mrOpen() < 3) return;")
R("if (window.__mrGrab && !window.__mrGrab()) return; /* lv2grab */", "if (window.__mrOpen && window.__mrOpen() < 1 && !window.__rlT) return; /* lv2grab */")
R("stlDay().n++;\n    const roll", "stlDay().n++; if (!back) try { window.__mrEv('gr1'); } catch (e) {}\n    const roll")
# grabs come first now, so a new player starts 0-0 with four rivals (it was a sample history)
i = s.index("S.rv = { maya: { me: 1, them: 1 }"); j = s.index("const held = (S.photos || []).find(p => p.heldBy); if (held) log(", i)
s = s[:i] + "S.rv = {}; S.rvLog = []; S.rvMet = ['maya', 'james', 'sophie', 'david'];\n    " + s[j:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('grablv1 ok')
