"""Sounds for the slide effects (Dec 31, 12:33, Larry: "Yes"). Runs after slidefx.py.
usage: python3 slidesnd.py in.html out.html
- open: a rising whoosh that ends in three small sparkles (games, missions, Free Roll, day page)
- vs: a light, very quiet tock as the VS lands
- pop: a soft boop as a pop-up card bounces in
- deal: quick quiet ticks as the cards rise on Games and Gallery, with the soft tab whoosh
- The photos sliding in stay silent, so the right-vote sound stands out. All follow the speaker button.
- The sound engine wakes on the player's own tap, which iPhones require."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* slidesnd */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
i = s.index("  let ac = null, last = 0;\n  const whoosh = v =>"); j = s.index("  const EASE = 'cubic-bezier(.55", i)
s = s[:i] + r'''  /* slidesnd */ let ac = null; const last = {};
  const kit = (c, k, t, out) => {
    const air = (v, d, a, b, e) => { const n = c.createBufferSource(), u = c.createBuffer(1, Math.ceil(c.sampleRate * d), c.sampleRate), x = u.getChannelData(0); for (let i = 0; i < x.length; i++) x[i] = Math.random() * 2 - 1; const f = c.createBiquadFilter(), g = c.createGain(); f.type = 'bandpass'; f.Q.value = 1.1; f.frequency.setValueAtTime(a, t); f.frequency.exponentialRampToValueAtTime(b, t + d * .65); f.frequency.exponentialRampToValueAtTime(e, t + d); g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(v, t + d * .45); g.gain.exponentialRampToValueAtTime(.0001, t + d); n.buffer = u; n.connect(f); f.connect(g); g.connect(out); n.start(t); };
    const ping = (v, at, d, a, b, type) => { const o = c.createOscillator(), g = c.createGain(), q = t + at; o.type = type || 'sine'; o.frequency.setValueAtTime(a, q); if (b !== a) o.frequency.exponentialRampToValueAtTime(b, q + d * .7); g.gain.setValueAtTime(.0001, q); g.gain.exponentialRampToValueAtTime(v, q + .006); g.gain.exponentialRampToValueAtTime(.0001, q + d); o.connect(g); g.connect(out); o.start(q); o.stop(q + d + .02); };
    if (k === 'open') { air(.36, .5, 320, 2600, 1300); ping(.035, .36, .3, 1568, 1568); ping(.03, .43, .3, 2093, 2093); ping(.026, .5, .42, 2637, 2637); }
    if (k === 'tab') air(.24, .3, 420, 1900, 900);
    if (k === 'vs') { ping(.075, 0, .08, 980, 620, 'triangle'); ping(.03, 0, .05, 2300, 1700); }
    if (k === 'pop') ping(.1, 0, .2, 420, 760);
    if (k === 'deal') for (let i = 0; i < 5; i++) ping(.055, i * .07, .045, 1500 + i * 130, 1100 + i * 130, 'triangle'); };
  const wake = () => { try { if (!window.__sndOn || !window.__sndOn()) return; ac = ac || new (window.AudioContext || window.webkitAudioContext)(); if (ac.state !== 'running') ac.resume(); } catch (e) {} };
  ['pointerup', 'touchend', 'click'].forEach(e => addEventListener(e, wake, { capture: true, passive: true }));
  const snd = (k, at) => { try { if (!window.__sndOn || !window.__sndOn() || document.hidden || performance.now() - (last[k] || -9e9) < 250) return; if (!ac || ac.state === 'closed') return; last[k] = performance.now(); (window.__fxHeard = window.__fxHeard || []).push(k); if (window.__fxHeard.length > 40) window.__fxHeard.shift(); kit(ac, k, ac.currentTime + (at || 0), ac.destination); } catch (e) {} };
  window.__fxKit = kit;
''' + s[j:]
R("whoosh(.09);", "snd('open');")
R("whoosh(.045);", "snd('tab');")
R("  const drop = el => el.animate(", "  const drop = el => { snd('pop', .16); return el.animate(")
R("{ duration: 420, easing: SPRING });", "{ duration: 420, easing: SPRING }); };")
R("if (v) v.animate([{ scale: '0', rotate: '-140deg' }", "if (v) snd('vs', .46); if (v) v.animate([{ scale: '0', rotate: '-140deg' }")
R("done = new WeakSet(); rise(e); } })", "done = new WeakSet(); rise(e); snd('deal', .13); } })")
assert 'whoosh(' not in s[s.index('/* slidesnd */'):]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('slidesnd ok')
