"""Sound in every duel (Dec 28, 12:29, Larry: "All the duels need sound"). Runs last, after grabsound.py.
usage: python3 duelsound.py in.html out.html
- Photo, Judge, Friend and Best of Category duels share one live screen: a whoosh and a thud at the start, a bright note for each vote or point you get and a low one for your rival's, a drum roll before the last one, then a fanfare (win) or a soft falling sound (loss).
- Pairs and Pairs Duel: a tick each second of Memorise, a card tick on every flip, two bells for a match, a soft low note for a miss, then the same win, loss or draw sounds.
- Judging inside a Judge Duel, Crowd Championship and Streak Championship: two bells for right, the soft miss for wrong; results use the same win and loss sounds, and a thud when your run is only just in.
- The winnings pop has coin pings while the number counts up. "Your result is in!" pops.
- The voting win sound is not used: that is for right votes only. Everything follows the speaker button (S.sndOff)."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* duelsound */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert '/* grabsound */' in s
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
N = """/* duelsound */ vote: (mine, k = 0) => { if (!audio()) return; const t = ac.currentTime + .005; if (mine) { const f = 587 * Math.pow(1.0595, Math.min(12, k)); tone(t, f, .13, .3, 'triangle', f * 1.12); tone(t, f * 2, .07, .08); } else tone(t, 247, .13, .28, 'triangle', 208); },
    good: () => { if (!audio()) return; const t = ac.currentTime + .005; [784, 1175].forEach((f, i) => { tone(t + i * .08, f, .24, .26, 'triangle'); tone(t + i * .08, f * 2, .12, .07); }); },
    fan: () => { if (!audio()) return; const t = ac.currentTime + .03; [[0, 392, .14], [.13, 523, .14], [.26, 659, .14], [.39, 784, .2], [.6, 659, .12], [.73, 1047, .7]].forEach(([d, f, l]) => { tone(t + d, f, l + .08, .28, 'triangle'); tone(t + d, f / 2, l + .08, .2); tone(t + d, f * 1.5, l, .07); }); noise(t, .08, .4, 500); noise(t + .73, .2, .3, 5200); [2093, 2637, 3136].forEach((f, i) => tone(t + .85 + i * .08, f, .2, .07)); },
    lose: () => { if (!audio()) return; const t = ac.currentTime + .03; [[0, 392], [.17, 349], [.34, 262]].forEach(([d, f]) => tone(t + d, f, d > .3 ? .5 : .2, .22, 'triangle', f * .95)); },
    draw: () => { if (!audio()) return; const t = ac.currentTime + .03; [0, .18].forEach(d => tone(t + d, 523, .2, .24, 'triangle')); },
    coins: () => { if (!audio()) return; const t = ac.currentTime + .02; for (let i = 0; i < 14; i++) { const f = 1568 + i * 74; tone(t + i * .075, f, .09, .11); tone(t + i * .075 + .012, f * 1.5, .06, .05); } },
    miss: sMiss,"""
R("/* grabsound */ miss: sMiss,", "/* grabsound */ " + N)
# one result sound per result, whichever screen draws it: 1 won, 0 lost, 2 draw, 3 your run is in
R("  window.__snd = (f, ...a) => {", "  let dsAt = 0; window.__duelEnd = r => { if (Date.now() - dsAt < 2500) return; dsAt = Date.now(); window.__snd(['lose', 'fan', 'draw', 'land'][r]); }; window.__duelGo = () => { window.__snd('fly'); setTimeout(() => window.__snd('land', 0), 330); };\n  window.__snd = (f, ...a) => {")
# the shared live duel
R("    tray();\n    const iv = suspInt(() => {", "    tray(); window.__duelGo();\n    const iv = suspInt(() => {")
R("if (seq[v]) m++; if (JD && JD.th[v]) jr++; v++;", "const my1 = seq[v]; if (seq[v]) m++; if (JD && JD.th[v]) jr++; v++; window.__snd('vote', my1, m); if (v === N - 1) setTimeout(() => { if ($('#gbV') && !hold) window.__snd('drum', 1150); }, 420);")
R("clearInterval(iv); ended(); if (opt.jp) {", "clearInterval(iv); ended(); window.__duelEnd(fin()[2] ? 1 : 0); if (opt.jp) {")
# Pairs
R("msg.textContent = `Memorise · ${n}s`; n--;", "msg.textContent = `Memorise · ${n}s`; window.__snd('tick', 6 - n * 2); n--;")
R("msg.textContent = 'Flip two cards'; G.lock = false;", "msg.textContent = 'Flip two cards'; window.__snd('fly'); G.lock = false;")
R("c.classList.add('up'); G.pick.push(i);", "c.classList.add('up'); window.__snd('tick', G.pick.length * 4); G.pick.push(i);")
R("if (match) { G.got.add(G.deck[a]);", "setTimeout(() => window.__snd(...(match ? ['good'] : ['vote', 0])), 160); if (match) { G.got.add(G.deck[a]);")
R("function stage(title, body, main, back) { close();", "function stage(title, body, main, back) { window.__duelEnd(title === 'You won!' || /Board cleared/.test(body) ? 1 : /draw/.test(title) ? 2 : 0); close();")
# judging in a Judge Duel and in the championships
R("res.push(win); if (win) right++; i++;\n      P.classList.add('done');", "res.push(win); window.__snd(win ? 'good' : 'miss'); if (win) right++; i++;\n      P.classList.add('done');")
R("res.push(win); if (win) { run++; pts +=", "res.push(win); window.__snd(win ? 'good' : 'miss'); if (win) { run++; pts +=")
R("  draw(); }\nfunction sprDone(", "  draw(); window.__duelGo(); }\nfunction sprDone(")
R("function gsResultSheet(o) {", "function gsResultSheet(o) { window.__duelEnd(o.won ? 1 : /final/i.test(o.sub || '') ? 0 : 3);")
# winnings, and the result waiting for you
R("  const el = $('#wpN'), t0 = performance.now(), D = 1100;", "  window.__snd('coins'); const el = $('#wpN'), t0 = performance.now(), D = 1100;")
R("pop('Your result is in!',", "window.__snd('pop'); pop('Your result is in!',")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('duelsound ok')
