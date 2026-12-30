"""Photo Duel and Free Roll are missions; at least 10 votes between anything (Dec 30, 11:41 "should they not be mission based ??", 11:59 "Rule at least 10 votes"). Runs last, after spaceout.py.
usage: python3 allmissions.py in.html out.html
- Santorini is now: play a Photo Duel (coins or cash, counts when you enter) -> vote 20 (card pack at 10, Free Roll at 20) -> enter the $100 Free Roll -> vote 10 -> new photo -> vote 10 -> Pairs Duel. Already in today's Free Roll before that step: a free round of Pairs takes its place.
- The two game missions stay on the bar until entered, with a small Skip (no coins for skipping; "Not today, next mission" on the Free Roll page skips too).
- The Free Roll tile and page no longer open by themselves. A finished duel no longer pops up while voting: it shows on the DUEL icon, and on the bar when the bar fills; its result then needs 10 votes before the next game."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* allmissions */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# the road
R("mk: photo(20, NEWPD) },\n      { nm: 'Lake Como'", "mk: () => [Object.assign(PD(), { t: () => 'Play a Photo Duel', b: 'Enter duel', rw: 50, skip: 1 }), voteStep(20, 50), Object.assign({}, frStep, { gap: 1, skip: 1, pop: Object.assign({}, frStep.pop, { line: () => 'Enter a photo free for a share of $100.' }) }), addStep()] },\n      { nm: 'Lake Como'")
R("next: 'Vote, add a new photo, then duel with it.', mk: () =>", "next: 'Play it, then win a card pack.', mk: () =>")
R("L.pk = L.m[1].ph ? 0 : 2;", "/* allmissions */ L.pk = lv === 2 ? 1 : L.m[1].ph ? 0 : 2;")
R("const placeM = lv => { const L = place(lv); if (M().fe !== lv) return L;", "const placeM = lv => { const L = place(lv); if (lv === 2 && M().frx) return PF.s || (PF.s = Object.assign({}, L, { fin: null, mid: null, m: [L.m[0], L.m[1], Object.assign({}, pairsStep, { gap: 1 }), L.m[3]] })); if (M().fe !== lv) return L;")
R("m.mid != null && k.gold ? midStep(L) : k,", "m.mid != null && (k.gold || k.gap) ? midStep(L) : k,")
R("{ t: () => `Vote ${FINN}, then ${/Grab/.test(L.m[3].st) ? 'grab' : 'duel'}`,", "{ t: () => L.m[3].ph ? `Vote ${FINN} times` : `Vote ${FINN}, then ${/Grab/.test(L.m[3].st) ? 'grab' : 'duel'}`,")
R("mid: 1, nx: L.m[3] }));", "mid: 1, nx: L.m[3].ph ? Object.assign({}, L.m[3], { ic: () => A.tcam }) : L.m[3] }));")
R("if (k.gold) { m.mid = S.votes || 0; ownT = Date.now(); save(); pay(k.rw); if (at !== 'judge') vote(); return; }", "if (k.gold || k.gap) { const sk0 = m.ev.skip; m.mid = S.votes || 0; m.ev = {}; ownT = Date.now(); save(); if (!sk0) { pay(k.rw); if (k.gap && at === 'judge') okCard(k.fr ? 'You’re in for $100!' : 'Mission done!', k.fr ? `+${k.rw} coins · Winners at 8 PM` : `+${k.rw} coins`, k.fr ? 2600 : 1700); } if (at !== 'judge') vote(); return; }")
R("const head = m.fin, had = gotPk(k);", "const head = m.fin, had = gotPk(k), skp = m.ev.skip;")
R("if (!had) pay(k.rw); const nk = L.m[m.i];", "if (skp) return; if (!had) pay(k.rw); const nk = L.m[m.i];")
R("    let ownT = 0;\n", """    let ownT = 0;
    const okCard = (t, l, ms) => { const w = document.querySelector('#gmV .mr-v'); if (!w) return; w.classList.add('ok'); w.innerHTML = `<span class="mr-tick">✓</span><div class="mr-tx"><h3>${t}</h3><p>${l}</p></div>`; setTimeout(() => { w.classList.remove('ok'); w.dataset.h = ''; }, ms); };
    window.__mrSkip = () => { const c = cur(); if (!c.k.skip) { window.__mrEv('fr'); return; } c.m.ev.skip = 1; save(); };
""")
R("function tick() { if (!S || !S.user) return; welcome();", """function tick() { if (!S || !S.user) return; welcome();
      { const m = M(); if (m.wl === 4 && !m.am) { m.am = 1; if (m.lv === 2 && m.fin == null) { if (m.i === 0) m.i = 1; else { m.i = 3; m.mid = null; m.p0 = mine().length; m.ev = {}; } } save(); } // older saves in Santorini move to the matching stop
        if (m.lv === 2 && m.i < 2) { const x = frIn() ? 1 : 0; if ((m.frx || 0) !== x) { m.frx = x; save(); } } }""")
# done when skipped
R("done = (k, m) => (k.v(m) || 0) >= k.n && !hold(k, m);", "done = (k, m) => (k.skip && m.ev.skip) || ((k.v(m) || 0) >= k.n && !hold(k, m));")
# Skip on the bar
R("<span class=\"mr-mb${/coins/.test(k.b) ? '' : ' mbfree'}\">${k.gold ? 'Choose photo' : k.b}</span>`}</div>`;", "<span class=\"mr-row\"><span class=\"mr-mb${/coins/.test(k.b) ? '' : ' mbfree'}\">${k.gold ? 'Choose photo' : k.b}</span>${k.skip ? '<u class=\"mr-skip\" data-mrskip>Skip</u>' : ''}</span>`}</div>`;")
R("w.onclick = e => { e.stopPropagation(); const q = cur(),", "w.onclick = e => { e.stopPropagation(); if (e.target.closest('[data-mrskip]')) { window.__mrSkip(); return; } const q = cur(),")
R("no.onclick = () => { window.__mrEv('fr');", "no.onclick = () => { window.__mrSkip();")
# nothing opens by itself while voting
R("      if (onV && !inP && dv >= 10 && S.frReveal !== td && !VF_BUSY &&", "      if (1) return;\n      if (onV && !inP && dv >= 10 && S.frReveal !== td && !VF_BUSY &&")
R("asked = 0; return; }\n      if (!asked)", "asked = 0; return; }\n      if ((S.mr || {}).lv) return; // on the DUEL icon and the mission bar instead\n      if (!asked)")
# the pack lands when its bar fills (missions are 10 votes apart by themselves now), and winning 2x photo earnings only shows on the Photo Bank tab
R("5 - ((S.votes || 0) - popV))", "1 - ((S.votes || 0) - popV))")
R("(S.votes || 0) - popV < 5 ||", "(S.votes || 0) - popV < 1 ||", 2)
R("try { window.__x2pPop(); } catch (e) {}", "", s.count("try { window.__x2pPop(); } catch (e) {}"))
P = "html:is(#amA,#amB,#amC,#amD,#amE,#amF,html) body:is(#amG,#amH,#amI,#amJ,#amK,#amL,body) #gmV .mr-v "
CSS = '<style>/* allmissions */\n' + P + '.mr-row{display:flex;align-items:center;gap:16px}\n' + P + '.mr-skip{padding:8px 4px;font:800 15px/1 "Nunito Sans",sans-serif;color:#2D4E86;text-decoration:underline;cursor:pointer}\n</style>\n'
i = s.rfind('</body>'); s = s[:i] + CSS + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('allmissions ok')
