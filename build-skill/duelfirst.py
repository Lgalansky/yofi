"""Duel first, protect when it's home (Jan 1, 09:15, Larry: "After the grab I was asked to improve ... the duel should be the main button", then "Ok" to the pictures). Runs after duelback.py, last.
usage: python3 duelfirst.py in.html out.html
- Right after a grab the rival still has the photo and half the coins are gone, so Protect is no longer offered there.
  Main button: "Duel James" (gold, coins) with "Win Lake back · Free" under it. No duel possible: "Win Lake back" (blue, free) with "Keep voting" under it. Neither: "Keep voting" (blue).
- When the photo comes home, "Lake is back!" offers "Protect Lake" (gold) and "Back to voting". A photo already at 80+ or with a shield keeps the old pop."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* duelfirst */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
a = s.index("if (g) { btn.className = 'cbk-b'; btn.textContent = g.s.total < 80"); z = s.index("btn.dataset.f = 28;", a); old = s[a:z]
assert '/* duelback */' in old and len(old) < 1500
can = old[old.index('can = h &&'):old.index('; if (can)')]
s = s[:a] + """if (g) { /* duelfirst, duelback */ const h = g.heldBy, """ + can + """, main = (t, c, f) => { btn.className = 'cbk-b' + c; btn.textContent = t; btn.onclick = () => close(f); }, back = () => window.__bbBuy(g.id, 0), wb = `Win ${sn(nm) || 'it'} back`;
        if (can) { main(`Duel ${rvName(h)}`, '', () => { window.__dxCur = 'gems'; window.__h2hMe = null; try { window.__dvSet('h2h', h); } catch (e) {} H2H_RV = null; window.__toDuel('h2h'); }); link(free ? wb + ' · Free' : 'Keep voting', free ? back : null); }
        else if (free) { main(wb, ' blue', back); link('Keep voting', null); } else { main('Keep voting', ' blue', null); link(''); }
        """ + s[z:]
R("  celebrate({ src: p.src, score: '🏠', title: `${alName(p)} is back!`, text: `${esc(b.who)}’s 4 hours are up.",
  """  if (p.s && p.s.total < RH_SAFE && !p.shield) { const n = alName(p); celebrate({ src: p.src, score: '🏠', title: `${n} is back!`, text: `Get it to ${RH_SAFE} and nobody can grab <b class="pnm">${esc(n)}</b> again.`, cta: `Protect ${n.length <= 11 ? n : 'it'}`, onCta: () => setTimeout(() => window.__guard(p.id), 60), later: 'Back to voting', onLater: () => {} });
    const gold = () => { const g = document.querySelector('#coach.on #crGo'); if (g && /^Protect/.test(g.textContent)) { g.classList.remove('green', 'blue'); g.classList.add('gold'); } }; gold(); [60, 250, 600].forEach(t => setTimeout(gold, t)); return; }
  celebrate({ src: p.src, score: '🏠', title: `${alName(p)} is back!`, text: `${esc(b.who)}’s 4 hours are up.""")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('duelfirst ok')
