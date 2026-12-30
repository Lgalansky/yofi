"""Raided every day, challenged every day (Dec 30, 21:06, Larry: "You also need to be challenged every day and raided every day"). Runs last, after cardsend.py.
usage: python3 dailyrival.py in.html out.html
- One raid a day, on the first open after 8 AM, never two and never none (it needed 2 hours away before, and was skipped while a photo from an old raid was still out). A shield stops it and is used up, so today's Shield mission guards tomorrow morning. A player's first day has no raid.
- The Photo Duel mission is a rival challenging you: the one who raided you this morning, or else the next rival in turn. "Accept" opens the duel with that rival.
- S.rdD = the day of the last raid, S.rdH = who it was, S.rdG = 1 if they got the photo. Rivals are simulated."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* dailyrival */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("    const popX = f =>", r"""    /* dailyrival */ { const _sd = stealAway; stealAway = function (force) { if (force || !S.user || !M().dy) return _sd.apply(this, arguments); const k = DK(), now = Date.now(), rest = () => { const away = now - (S.lastSeen || now); S.lastSeen = now; if (away >= 2 * 36e5) S.awayNews = { coins: Math.floor(S.vgJar || 0), st: null, at: now }; save(); };
      if ((M().open || 0) < 1 || S.rdD === k) { rest(); return; } S.photos.forEach(x => { if (x.heldBy && now - (x.heldAt || 0) >= 4 * 36e5) { x.heldBy = null; x.heldAt = null; } }); if (S.photos.some(x => x.heldBy) || !mine().length) { rest(); return; }
      S.rdD = k; const r = _sd.call(this, true), st = S.awayNews && S.awayNews.st, b = S.awayNews && S.awayNews.blocked; S.rdH = (st && st.h) || (b && b.h) || ''; S.rdG = st && st.raid ? 1 : 0; save(); return r; }; }
    const chal = () => S.rdD === DK() && S.rdH && RIVALS.some(r => r.h === S.rdH) ? S.rdH : RIVALS[Math.floor((Date.now() - 8 * 36e5 - new Date().getTimezoneOffset() * 6e4) / 864e5) % RIVALS.length].h, chN = () => rvName(chal()), chI = () => (window.__RVIMG || {})[chal()] || CHL_IMG;
    // their only photo is out with a rival: a duel or a grab needs another one
    const needPh = () => { const h = mine().find(p => p.heldBy); if (!h || mine().some(p => !p.heldBy)) return false; window.__rgOk = Date.now() + 1500; celebrate({ src: '', score: '', title: 'You need a photo', text: `<b class="mr-un">Add one to play</b>${esc(rvName(h.heldBy))} still has <i class="mr-nm">${nm(h)}</i>.`, cta: 'Add a photo', onCta: () => setTimeout(anyPh, 260), later: 'Keep voting', onLater: vote }); dress(A.tcam, 'mr-tile'); const bx = document.querySelector('#coach .crbox'); if (bx) bx.classList.add('chl'); return true; };
    const popX = f =>""")
R("tap: rivals, txt:", "tap: () => { if (!needPh()) rivals(); }, txt:")
R("tap: after(() => { window.__h2hMe = null; photoDuel(); }), txt:", "tap: after(() => { if (needPh()) return; window.__h2hMe = null; try { window.__dvSet('h2h', chal()); } catch (e) {} photoDuel(); }), txt:")
R("function show(x) { const k = DS[x]; if (x === 'roll') { rollPop(); return; }", """function show(x) { const k = DS[x]; if (x === 'roll') { rollPop(); return; }
      if (x === 'duel') { const n = esc(chN()), rv = S.rdG && S.rdD === DK() && S.rdH === chal(); celebrate({ src: '', score: '', title: 'You’re challenged!', text: `<b class="mr-un">Beat ${n}!</b>${rv ? `They grabbed your photo today.<br>Time to get even.` : 'Your photo against theirs.<br>Most votes wins.'}`, cta: 'Accept', onCta: () => setTimeout(k.tap, 260), later: 'Keep voting', onLater: () => { vote(); window.__mrSkip(); } }); dress(chI(), 'mr-tile'); const bx = document.querySelector('#coach .crbox'); if (bx) bx.classList.add('chl'); return; }""")
R("else { const x = dNow(), k = DS[x], rw =", "else { const x = dNow(), k = x === 'duel' ? { ...DS.duel, st: `Beat ${esc(chN())}`, img: chI, b: 'Accept' } : DS[x], rw =")
R("const first = !d && (m.lv || 1) === 1 && !(m.open >= 1);", "const first = !d && (m.lv || 1) === 1 && !(m.open >= 1); if (!d && S.rdD === undefined) S.rdD = k;")
P = 'html:is(#cvA,#cvB,#cvC,#cvD,#cvE,#cvF,#cvG,#cvH,html) body:is(#cvI,#cvJ,#cvK,#cvL,#cvM,#cvN,#cvO,#cvP,body) '
i = s.rfind('</body>'); s = s[:i] + '<style>/* dailyrival css */' + P + '#coach .chl .mr-un{white-space:nowrap;font-size:min(27px,6.900vw)!important}' + P + '#coach .chl .mr-nm,' + P + '#coach .chl .cr-t [class],' + P + '#coach .chl p [class]:not(.mr-un){color:#FFD84A!important}' + P + '#coach .chl .mr-un *{display:inline!important}</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('dailyrival ok')
