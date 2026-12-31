"""Duel the rival who grabbed your photo (Jan 1, 02:08, Larry: "I like challenge after a raid", then "That's good" to the pictures). Runs after rollopen.py, last.
usage: python3 duelback.py in.html out.html
- The "While you were away" pop after a grab: the link under Protect is "Duel James", a coin Photo Duel with that rival already picked. X still just closes.
- It shows only when it can be played: Photo Duel unlocked, another photo at 70+ that isn't grabbed or poisoned, and the 100 coins for the entry. Otherwise the link is what it was ("Win Lake back · Free" or "Keep voting"). Win back stays in the Photo Bank, the Gallery and Guard.
- The Poison offer in a duel ("You're 2 behind!") was written once and went out of date as votes came in. It now follows the score."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* duelback */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("link(free ? `Win ${sn(nm) || 'it'} back · Free` : 'Keep voting', free ? () => window.__bbBuy(g.id, 0) : null); btn.dataset.f = 28;",
  "/* duelback */ { const h = g.heldBy, can = h && (!window.__mrOpen || window.__mrOpen() >= 1) && (S.gems || 0) >= CC_COIN && (S.photos || []).some(p => p.s && p.s.total >= CFG.QUALIFY && !p.retired && !p.card && !p.heldBy && !(p.psn > Date.now())); if (can) link(`Duel ${rvName(h)}`, () => { window.__dxCur = 'gems'; window.__h2hMe = null; try { window.__dvSet('h2h', h); } catch (e) {} H2H_RV = null; window.__toDuel('h2h'); }); else link(free ? `Win ${sn(nm) || 'it'} back · Free` : 'Keep voting', free ? () => window.__bbBuy(g.id, 0) : null); } btn.dataset.f = 28;")
# the Poison offer follows the score
R("const nudge = () => { if (asked || used", """let nud = 0; const gap = () => cl(rc() - T3 * sr) - cl(m - T3 * sm), say = d => d > 0 ? [`You’re ${d} behind!`, `Take ${T3} ${W}s off ${X} to ${d === T3 ? 'tie' : d < T3 ? 'lead' : 'catch up'}.`] : [d ? 'You’re ahead!' : 'It’s a tie!', `Take ${T3} ${W}s off ${X} to ${d ? 'stay ahead' : 'lead'}.`];
    const nudge = () => { if (nud && mode === 'ask' && !used) { const p = U('.pbt .ppn'), t = say(gap()); if (p) { p.querySelector('h4').textContent = t[0]; p.querySelector('p').innerHTML = t[1]; } return; } nud = 0; if (asked || used""")
R("const d = cl(rc() - T3 * sr) - cl(m - T3 * sm); if (d < T3 - 1) return; asked = 1; try { vib(20); } catch (e) {} ask(`You’re ${d} behind!`, `Take ${T3} ${W}s off ${X} to ${d === T3 ? 'tie' : d < T3 ? 'lead' : 'catch up'}.`); };",
  "const d = gap(); if (d < T3 - 1) return; asked = 1; try { vib(20); } catch (e) {} ask(...say(d)); nud = 1; };")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('duelback ok')
