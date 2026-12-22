# Skill preview (Dec 22, user's own road design and four clean pictures; "we can upload definitely these new missions one by one"):
#  the missions road. Gallery opens on Missions: a road through Paris, Santorini, Lake Como and the Alps, four missions each, one at a time.
#  Finishing a place opens one game: Photo Duel, Pairs Duel, Photo Grabs, Judge Duel. Jackpot Duel is always open (real cash, never a mission).
#  The Vote card shows the same mission. Special vote tiles are bonus voting only (coins, 2x). My photos is a plain list of every photo.
#  Code in roadmap.js / roadmap.css, pictures in road-assets/road.json.
# Usage: python3 build-skill/roadmap.py in.html out.html   (preview: after jarclear.py)
import sys, os, re
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
D = os.path.dirname(os.path.abspath(__file__)) + '/'; rd = lambda f: open(D + f, encoding='utf-8').read()
s = open(src, encoding='utf-8').read()
if '/* roadmap */' in s: sys.exit('roadmap already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# engine, inside the app's own scope (next to the photo, duel and special-tile code)
a = "  shownGems = S.gems;\n})();\n\n  // ---------- missions (missionflow.py) ----------"
R(a, rd('roadmap.js') + a)
# levels come from the road; every photo earns
R("window.__GM.state = () => { const st = state(); let ml = 0; try { ml = Math.min(G.length - 1, Math.max(0, ((S.ms && S.ms.lv) || 1) - 1)); } catch (e) {} return ml > st.open ? Object.assign({}, st, { open: ml }) : st; };",
  "window.__GM.state = () => { const st = state(), o = window.__mrOpen ? window.__mrOpen() : 0; st.rows.forEach(r => { r.open = r.i === 0 || r.list.length > 0; }); return Object.assign({}, st, { open: o, cur: st.rows[Math.min(o, st.rows.length - 1)] }); };\n  { const RA = window.__MRA || {}; ['paris', 'santorini', 'como', 'alps', 'alps'].forEach((k, i) => { if (RA[k] && G[i]) G[i].img = RA[k]; if (G[i]) G[i].nm = 'My photos'; }); }")
R("function backdrop() { const img = G[state().open].img;", "function backdrop() { const img = G[Math.min(G.length - 1, window.__GM.state().open)].img;")
R("pool = st.rows.filter(r => r.open).flatMap(r => r.list)", "pool = st.rows.flatMap(r => r.list)")
R("if (!document.getElementById('fv')) celebrate(o); }", "}")
# gallery tab
R("renderGalleries = function () { WALL = false;\n    const g = $('#studio'); const st = state();", "renderGalleries = function () { WALL = false;\n    const g = $('#studio'); if (window.__mrRender) { window.__mrRender(g, window.__rvTab ? window.__rvTab() : 'photos'); return; } const st = state();")
R("const openGal = id => { GM.view = id || 'map';", "const openGal = id => { GM.view = id || 'map'; if (window.__rvTab) window.__rvTab(id && id !== 'map' ? 'mine' : 'photos');")
R("function tabs() { return `<div class=\"rv-tabs\">${[['photos', 'My photos']]", "window.__rvTab = t => { if (t) RV.tab = t; return RV.tab; };\n  function tabs() { return `<div class=\"rv-tabs\">${[['photos', 'Missions'], ['mine', 'My photos']]")
R("if (RV.tab === 'photos') { const r = _rg.apply(this, arguments);", "if (RV.tab === 'photos' || RV.tab === 'mine') { const r = _rg.apply(this, arguments);")
R("const t = `‹ ${nm || 'Gallery'}`;", "if (nm) nm = 'My photos'; const t = `‹ ${nm || 'Gallery'}`;")
# special vote tiles: bonus voting only
R("function vfTile(kind) { if (window.__msL1 && window.__msL1()) return;", "function vfTile(kind) { if (!window.__vfForce && !(/^(coins|x2|x2p)$/.test(kind) || (kind === 'shield' && window.__mrGrab && window.__mrGrab()))) return; if (window.__msL1 && window.__msL1()) return;")
R("if (!G0 || G0.open < 1) return; } if (!window.__vfForce && S.vfLastN", "} if (!window.__vfForce && S.vfLastN")
# Jackpot Duel is always open; the hourly games come after the last place
R("if (lv < 2) { let nm = 'Level 3';", "if (lv < 0) { let nm = 'Level 3';")
R("{ at: 2, nm: 'Jackpot Duels'", "{ at: 0, nm: 'Jackpot Duels'"); R("{ at: 3, nm: 'Sit and go Tournaments'", "{ at: 4, nm: 'Sit and go Tournaments'")
R("const SECS = (coin ?", "const SECS = (window.__mrGate || (x => x))(coin ?")
R("<small>You’re on Level ${lvl + 1}</small><b>Unlock ${SECN[at] || 'more games'} at Level ${at + 1}</b><button class=\"gx-lv2b\" data-gx=\"map\">Open gallery ›</button>",
  "<small>You’re in ${window.__mrHere()}</small><b>Finish ${window.__mrPlace(at)} to open ${at === 1 ? 'Photo Duel' : 'more games'}</b><button class=\"gx-lv2b\" data-gx=\"map\">See missions ›</button>")
R("style=\"--lv:'🔒  LEVEL ${x.at + 1}'\"", "style=\"--lv:'🔒  ${window.__mrPlace(x.at).toUpperCase()}'\"")
R("style=\"--lv:'🔒  LEVEL 2'\"><div class=\"gx-q3 gxc\">", "style=\"--lv:'🔒  PARIS'\"><div class=\"gx-q3 gxc\">")
i = s.index("const k = Math.min(4 * at, (S.photos || [])"); j = s.index("celebrate({ title: `${nm || 'This game'} opens at Level", i); k = s.index("}); });", j)
s = s[:i] + "const own = { h2h: 1, cph: 1, cfr: 1, friend: 1, pp: 2, cpp: 2, qs: 4, cqs: 4 }[b.dataset.gx] || at; window.__mrLock(nm || 'This game', own); " + s[k:]
# grabs wait for Lake Como
R("if (window.__lv1 && window.__lv1()) return; /* lv2grab: no grabs on you at Level 1 */", "if (window.__mrGrab && !window.__mrGrab()) return; /* lv2grab */")
R("if (!back && (window.__lv1 && window.__lv1())) { toast('Photo grabs open at Level 2'); return; }", "if (!back && window.__mrGrab && !window.__mrGrab()) { window.__mrLock('Photo Grabs', 3); return; }")
R("const l1 = window.__lv1 && window.__lv1(); document.querySelectorAll('.shr')", "const l1 = window.__mrGrab && !window.__mrGrab(); document.querySelectorAll('.shr')")
R("🔒 Photo grabs open at Level 2", "🔒 Photo Grabs open after Lake Como", 2)
# what counts for a mission
R("go: () => coinPlay(CC_COIN, () => { openGemBattle", "go: () => coinPlay(CC_COIN, () => { window.__mrEv && window.__mrEv('pd'); openGemBattle")
R("window.__dxO = { h, n: rvName(h) }; o.onGo(); }", "window.__dxO = { h, n: rvName(h) }; const c0 = S.cash; o.onGo(); if ((S.cash || 0) < (c0 || 0)) window.__mrEv && window.__mrEv('pd'); }")
R("openGemBattle(CP_COIN); },", "window.__mrEv && window.__mrEv('pd'); openGemBattle(CP_COIN); },")
R("go: () => coinPlay(25, () => { S.gems", "go: () => coinPlay(25, () => { window.__mrEv && window.__mrEv('prd'); S.gems")
R("S.gxPaid = 1; save(); try { paintWallet(); } catch (e) {}\n        if (inv)", "S.gxPaid = 1; window.__mrEv && window.__mrEv('prd'); save(); try { paintWallet(); } catch (e) {}\n        if (inv)")
R("const a = P(); a.coinDone = 1; save(); paintBadge();", "const a = P(); a.coinDone = 1; window.__mrEv && window.__mrEv('prs'); save(); paintBadge();")
R("window.__GM.state().open < 1 ? 'hidden' : ''", "window.__GM.state().open < 2 ? 'hidden' : ''")
R("const op = !window.__GM || window.__GM.state().open >= 1;", "const op = !window.__GM || window.__GM.state().open >= 2;")
# the coin Photo Duel really costs what its page says (the first one was silently free, then said "No cost")
R("openGemBattle(CC_COIN, null, { photo: me })", "openGemBattle(CC_COIN, null, { photo: me, free: false })")
# the voting backdrop is the place you're in, not the newest open game
R("const img = G[Math.min(G.length - 1, window.__GM.state().open)].img;", "const img = G[Math.min(G.length - 1, window.__mrAt ? window.__mrAt() : window.__GM.state().open)].img; /* roadmap: the place you're in */")
# the coin milestone pop sells Judge Duel: hold it until that game is open
R("function coinMoment() { if (COIN_POPPED || !S.user || $('#panes').dataset.at !== 'judge') return;", "function coinMoment() { if (COIN_POPPED || !S.user || $('#panes').dataset.at !== 'judge') return; if (window.__mrOpen && window.__mrOpen() < 4) return; /* roadmap: it sells Judge Duel, so it waits until that's open */")
# pictures first, then styles
h = s.index('</head>') if '</head>' in s else None
b = s.index('<script'); s = s[:b] + '<script>/* roadmap pictures */window.__MRA = ' + rd('road-assets/road.json').strip() + ';</script>\n' + s[b:]
k = s.rindex('</body>'); s = s[:k] + '<style>' + rd('roadmap.css') + '</style>\n' + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('roadmap ok')
