"""Get into a cash duel while the votes come in, and use Poison and Reverse there (Dec 29, 14:39, "With duel I was locked out form entering while voting"). Runs last, after onegame.py.
usage: python3 duelopen.py in.html out.html
- My games: a duel being voted on has a blue "Go to duel" button (Photo, Judge, Best of Category). "You're in!" links straight to it once a rival is found.
- The duel opens at the live count; votes keep landing at their real pace. Cards used are kept on the entry (e.d), so leaving and coming back, or watching the reveal later, carries on from the same score.
- Money and stars are settled when the last vote is seen, not when the screen opens. Leaving early keeps the duel in My games.
- The red number also counts a duel being voted on that has not been opened yet."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* duelopen */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
# ---- the duel screen
R("function openGemBattle(stake, after, opt = {}) {\n", "function openGemBattle(stake, after, opt = {}) { /* duelopen */ const W0 = window.__wL || null; window.__wL = null;\n")
R("const prize = win(), my = judgeRate(mine), pWin = opt.revenge", "const D = W0 ? (W0.d || (W0.d = {})) : null, G0 = $('#gb'), shOn = () => $('#sheet').classList.contains('on'), off = () => !!D && $('#gb') !== G0; const prize = win(), my = judgeRate(mine), pWin = opt.revenge")
R("won0 = opt.jp ? opt.jp.won : JD ? JD.won : Math.random() <", "won0 = opt.jp ? opt.jp.won : JD ? JD.won : D && D.won != null ? D.won : Math.random() <")
R("const myVotes = opt.jp ? opt.jp.mv : JD ? JD.mes : won ?", "const myVotes = opt.jp ? opt.jp.mv : JD ? JD.mes : D && D.mv != null ? D.mv : won ?")
R("else if (CASH) { S.cash = +((S.cash || 0) + (won ? prize : 0)).toFixed(2);", "else if (CASH) { if (D) { D.won = won0; D.mv = myVotes; } S.cash = +((S.cash || 0) + (won && !D ? prize : 0)).toFixed(2);")
R("[seq[i], seq[k]] = [seq[k], seq[i]]; }\n    // Poison and Reverse. pm / pr", "[seq[i], seq[k]] = [seq[k], seq[i]]; } if (D) { if (D.seq) seq.splice(0, N, ...D.seq); else D.seq = seq.slice(); }\n    // Poison and Reverse. pm / pr")
R("B = CASH ? { psn: HD.psn, rev: HD.rev } : BG,", "B = CASH ? (D && D.B) || { psn: HD.psn, rev: HD.rev } : BG,")
R("4 + Math.floor(Math.random() * 5)) : 0;\n    const cl = x => Math.max(0, x), fin =", """4 + Math.floor(Math.random() * 5)) : 0;
    if (D) { D.B = B; if (D.plan == null) D.plan = plan; plan = D.plan; pm = D.pm || 0; pr = D.pr || 0; used = D.used || 0; note = D.note || ''; }
    const goal = () => D ? window.__wait.goal(W0, N) : N, keep = () => { if (D) { Object.assign(D, { v, pm, pr, used, note }); save(); } };
    const cl = x => Math.max(0, x), fin =""")
R("const settle = () => { const w = fin()[2]; if (w !== won) { if (CASH) {", "const settle = () => { const w = fin()[2]; keep(); if (w !== won) { if (D) {} else if (CASH) {")
R("U = q => { const g = $('#gb'); return g && g.querySelector('.pdu ' + q); };\n    let asked = 0, mode = '', back = 0, sm = 0, sr = 0;", "U = q => { if (off()) return null; const g = $('#gb'); return g && g.querySelector('.pdu ' + q); };\n    if (D) won = fin()[2];\n    let asked = D && D.v ? 1 : 0, mode = '', back = 0, sm = pm, sr = pr;")
R("const nums = () => { if (!$('#gbMn')) return;", "const nums = () => { if (off() || !$('#gbMn')) return;")
R("const smash = who => { const p = U('.pph');", "const smash = who => { if (D && (off() || !shOn())) return; const p = U('.pph');")
R("if (!has) { hitMe(); show('hit', DC.pan('psn', 'grn', `${X} sent Poison!`", "if (!has) { if (D) D.plan = 0; hitMe(); show('hit', DC.pan('psn', 'grn', `${X} sent Poison!`")
R("const miss = () => { if (done) return; done = 1;", "const miss = () => { if (done || D && (off() || !shOn())) return; done = 1; if (D) D.plan = 0;")
R("const go = () => { if (done) return; if (!own && !(DC.can(HP()) && DC.buy('rev', b))) { miss(); return; } done = 1;", "const go = () => { if (done || D && (off() || !shOn())) return; if (!own && !(DC.can(HP()) && DC.buy('rev', b))) { miss(); return; } done = 1; if (D) D.plan = 0;")
R("tray(); window.__duelGo();\n    const iv = suspInt(() => {\n", """if (D) { const v0 = Math.max(D.v || 0, window.__wait.state(W0) === 'vote' ? goal() : 0); while (v < Math.min(v0, N - 1)) { if (seq[v]) m++; if (JD && JD.th[v]) jr++; v++; } keep(); }
    tray(); window.__duelGo(); if (D && v) nums();
    const iv = suspInt(() => {
      if (D && (off() || !shOn())) { clearInterval(iv); clearTimeout(back); if (!shOn() && window.__wait.state(W0) === 'vote') toast('The duel carries on. We’ll tell you when your result is in.'); return; }
""")
R("else { attack(); return; } }\n      const my1 = seq[v];", "else { attack(); return; } }\n      if (D && v >= goal()) return;\n      const my1 = seq[v];")
R("$('#gbV').textContent = `${v} of ${N} votes`;\n      if (v < N) return;\n      clearInterval(iv); ended(); window.__duelEnd(", "$('#gbV').textContent = `${v} of ${N} votes`; if (v < N) keep();\n      if (v < N) return;\n      if (D) { S.gw = (S.gw || []).filter(x => x.id !== W0.id); if (CASH && won) S.cash = +((S.cash || 0) + prize).toFixed(2); save(); paintWallet(); if (window.__mrPlayed) window.__mrPlayed(); }\n      clearInterval(iv); ended(); window.__duelEnd(")
# ---- Best of Category: trophy and stars settle at the end
R("if (!P || !me) return; S.lgPlayed = (S.lgPlayed || 0) + 1;\n  const their = Math.max(80, P.sc[k])", "const W0 = window.__wL, D0 = W0 ? (W0.d || (W0.d = {})) : null; window.__wL = null; if (!P || !me) return; if (!(D0 && D0.won != null)) S.lgPlayed = (S.lgPlayed || 0) + 1;\n  const their = Math.max(80, P.sc[k])")
R("(me.s.total - their) / 30)), won0 = window.__lgWin", "(me.s.total - their) / 30)), won0 = D0 && D0.won != null ? D0.won : window.__lgWin")
i = s.index("won0 = D0 && D0.won != null"); j = s.index("tv = N - mv;", i)
seg = s[i:j]; assert seg.count("let mv = won ?") == 1; s = s[:i] + seg.replace("let mv = won ?", "let mv = D0 && D0.mv != null ? D0.mv : won ?") + s[j:]
R("save(); setTimeout(paintTop, 0); }; settle();", "save(); setTimeout(paintTop, 0); }; if (!D0) settle();", s.count("save(); setTimeout(paintTop, 0); }; settle();"))
R("onEnd: w => { if (w !== won) { won = w; settle(1); } }, jp: { won: won0, mv, cat: `Best of ${BC.nm(k)}`", "onEnd: w => { if (D0) { won = w; settle(); } else if (w !== won) { won = w; settle(1); } }, jp: { won: won0, mv, cat: `Best of ${BC.nm(k)}`")
R("const go2 = () => {\n    openGemBattle(cur === 'cash'", "const go2 = () => { window.__wL = W0 || null;\n    openGemBattle(cur === 'cash'")
# already being voted on: no 3-2-1 first
R("closeSheet(); vsCountdown({ title: isKing ? `🏅 Photo Duel`", "closeSheet(); if (D0 && (D0.v || window.__wait.can(W0))) { setTimeout(go2, 260); return; } vsCountdown({ title: isKing ? `🏅 Photo Duel`")
# ---- My games
R("function reveal(id) { const e = Q().find(x => x.id === id); if (!e || state(e) !== 'ready') return; S.gw = Q().filter(x => x !== e);", "const can = e => e.kind !== 'pairs' && state(e) === 'vote', need = e => state(e) === 'ready' || can(e) && !e.d, goal = (e, n) => state(e) === 'ready' ? n : Math.max(0, Math.min(n - 1, 1 + Math.floor((Date.now() - e.t1) / (e.t2 - e.t1) * n)));\n    function reveal(id) { const e = Q().find(x => x.id === id); if (!e || !(state(e) === 'ready' || can(e))) return; const pr = e.kind === 'pairs'; if (pr) S.gw = Q().filter(x => x !== e); window.__wL = pr ? null : e;")
R("save(); if (window.__mrPlayed) window.__mrPlayed(); const F = LG_FEE;", "save(); if (pr && window.__mrPlayed) window.__mrPlayed(); const F = LG_FEE;")
R("""data-wrev="${e.id}">Watch the reveal</button>` : ''}</div>`; }).join('');""", """data-wrev="${e.id}">Watch the reveal</button>` : can(e) ? `<button class="wg-b" data-wrev="${e.id}">Go to duel</button>` : ''}</div>`; }).join('');""")
R("if (box.dataset.h !== h) { box.dataset.h = h; box.innerHTML = h; bindW(box); } }\n      const b = document.querySelector('#gallery .gx-my')", "if (box.dataset.h !== h) { const k = Q().map(e => e.id + state(e)).join(); if (box.dataset.k === k && box.children.length) { const n = document.createElement('div'); n.innerHTML = h; [...box.querySelectorAll('.wg')].forEach((r, i) => { const x = n.querySelectorAll('.wg')[i]; if (!x) return; r.querySelector('small').innerHTML = x.querySelector('small').innerHTML; const u = r.querySelector('u i'), y = x.querySelector('u i'); if (u && y) u.style.cssText = y.style.cssText; }); } else { box.innerHTML = h; bindW(box); } box.dataset.h = h; box.dataset.k = k; } }\n      const b = document.querySelector('#gallery .gx-my')")
R("const t = Q().filter(e => state(e) === 'ready').length + ((S.pp || {})", "const t = Q().filter(need).length + ((S.pp || {})")
R("wq.Q().filter(e => wq.state(e) === 'ready').length", "wq.Q().filter(wq.need).length")
R("WAIT.Q().filter(e => WAIT.state(e) === 'ready').length;", "WAIT.Q().filter(WAIT.need).length;")
R("const e = !document.querySelector('#pp .pp-grid') && Q()", "const e = !document.querySelector('#pp .pp-grid, #sheet.on #gb') && Q()")
R("return { Q, rows, bindW, reveal, state,", "return { Q, rows, bindW, reveal, state, can, need, goal,")
R("if (we && window.__wait.state(we) === 'ready')", "if (we && (window.__wait.state(we) === 'ready' || window.__wait.can(we)))")
# ---- "You're in!"
R("""<h2>${f ? 'Finding your match' : 'Voting has started'}</h2>""", """<h2>${f ? 'Finding your match' : ph0 ? 'Voting has started' : `${esc(rvName(e.h))} is playing`}</h2>""")
R(": 'We’ll tell you when your result is in.'}</p>`, 'Keep voting', toVote, 'See my games', () => {", ": go0 ? 'Use your Duel Cards while it’s on.' : 'We’ll tell you when your result is in.'}</p>`, 'Keep voting', toVote, go0 ? 'Go to duel' : 'See my games', () => { if (go0 && Q().includes(e)) { reveal(e.id); return; }")
R("f = state(e) === 'find';\n      pop('You’re in!'", "f = state(e) === 'find', ph0 = e.kind === 'photo' || e.kind === 'jp', go0 = !f && e.kind !== 'pairs';\n      pop('You’re in!'")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('duelopen ok')
