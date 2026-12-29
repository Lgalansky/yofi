"""Pairs Duel is a race: the rival's pairs climb as you play (Dec 29, 15:17, "Agreed" to showing them instead of "?"). Runs last, after poisonshow.py.
usage: python3 pairslive.py in.html out.html
- After each of your turns the rival's score moves to what they had after the same number of turns, half a second later, with "David found a pair!". Simulated: the run's final pairs and turns are the same as before, only spread over the turns.
- Poison stops the rival's count at turn 10, and the result uses the same run.
- When you are behind, the Poison bar says so ("David is 2 ahead!").
- A cash game with no match yet keeps "?": there is no rival to show."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* pairslive */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("<em data-me>0</em> – <em>?</em></span><b class=\"pp-rn\">", "<em data-me>0</em> – <em data-rv>${o.wait || !o.bot ? '?' : 0}</em></span><b class=\"pp-rn\">")
R("  function meter(d) { const n = G.got.size; d.querySelector('[data-pr]')", """  /* pairslive */
  // the rival's pairs after each of 12 turns; pairs get easier to find late in a run
  const runHist = b => { const L = 12, T = Math.min(L, b.t), at = new Set(b.p >= 8 || b.t < L ? [T] : []); while (at.size < Math.min(b.p, T)) { const k = 1 + Math.floor(T * Math.pow(Math.random(), .75)); if (k > 1 || Math.random() < .3 || b.p >= T) at.add(Math.min(T, k)); } let n = 0; return [...Array(L)].map((_, i) => at.has(i + 1) ? ++n : n); };
  const rvN = g => { if (!g.bot || g.wait) return null; if (!g.bh) g.bh = runHist(g.bot); const k = Math.min(g.used, g.pr ? 10 : 12); return k ? g.bh[k - 1] : 0; };
  function race() { const g = G; if (!g || g.mode !== 'duel' || g.wait || !g.bot) return; clearTimeout(g.rt); g.rt = setTimeout(() => { if (G !== g) return; const e = document.querySelector('#pp [data-rv]'), n = rvN(g); if (!e) return; const was = +e.textContent; if (n === was) { if (!g.hold && !g.over) PX.lead(); return; }
      e.textContent = n; if (e.animate && !matchMedia('(prefers-reduced-motion:reduce)').matches) { e.style.display = 'inline-block'; e.animate([{ transform: 'scale(1.7)' }, { transform: 'none' }], 420); const a = document.querySelector('#pp .pp-score>.rv-av:last-child'); if (a) a.animate([{ transform: 'none' }, { transform: 'translateY(-7px) scale(1.12)' }, { transform: 'none' }], 420); }
      try { window.__snd('tick', 2); } catch (x) {} const m = document.querySelector('#pp [data-msg]'), nm = (RIVALS.find(x => x.h === g.h) || { n: 'Your rival' }).n; if (m && !g.hold) { m.textContent = n >= g.pairs ? `${nm} found them all!` : n - was > 1 ? `${nm} found ${n - was} pairs!` : `${nm} found a pair!`; clearTimeout(g.mt); g.mt = setTimeout(() => { if (G === g && !g.hold && !g.over && m.isConnected) m.textContent = g.turns === 1 ? 'Last turn!' : 'Flip two cards'; }, 1300); }
      if (!g.hold && !g.over) PX.lead(); }, 520); }
  function meter(d) { race(); const n = G.got.size; d.querySelector('[data-pr]')""")
R("if (px.pr) Object.assign(b, cutRun(b));", "if (px.pr) Object.assign(b, cutRun(b, o.bh));")
R("G.lock = true; setTimeout(finish, 900); }", "G.lock = true; setTimeout(finish, G.mode === 'duel' && !G.wait ? 1700 : 900); }")
R("<b>${G.free ? 'A free Poison for you!' : `Poison ${N()}`}</b><small>Takes away 2 turns</small>", "<b data-ld>${ldT()}</b><small>${ahead() > 0 ? 'Poison takes 2 turns off' : 'Takes away 2 turns'}</small>")
R("    // the bar under the board\n", """    const ahead = () => { const n = rvN(G); return n == null || !G.used ? 0 : n - G.got.size; }, ldT = () => ahead() > 0 ? `${N()} is ${ahead()} ahead!` : G.free ? 'A free Poison for you!' : `Poison ${N()}`;
    const lead = () => { const b = el('[data-ld]'), f = el('[data-pxb]'); if (!b || (f && f.querySelector('.sure'))) return; if (b.innerHTML !== ldT()) bar(); };
    // the bar under the board
""")
R("return { init, bar, turn, settle, cut: cutRun }", "return { init, bar, turn, settle, lead, cut: cutRun }")
R("msg.textContent = G.turns === 1 ? 'Last turn!' : 'Flip two cards'; }", "msg.textContent = G.got.size === G.pairs ? 'You found them all!' : G.turns < 1 ? 'No turns left' : G.turns === 1 ? 'Last turn!' : 'Flip two cards'; }")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('pairslive ok')
