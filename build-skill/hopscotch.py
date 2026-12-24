"""Background music is the user's own upload, "Hopscotch Loop" (Dec 25, 00:36), instead of the loop written in code. Runs last, after spinpay.py.
usage: python3 hopscotch.py in.html out.html
128 BPM, 16 bars, 30.000 s. The MP3 has 0.25 s of the loop wrapped onto each end; playback loops 0.2 to 30.2 s, so it repeats with no gap. Plays on the Vote screen, dips while the reels spin, picks up where it left off."""
import sys, os, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* hopscotch */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def cut(a, b, new):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); i = s.index(a); j = s.index(b, i); assert j - i < 9000, j - i; s = s[:i] + new + s[j:]
M = base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'home-assets', 'sound', 'hopscotch-loop.mp3'), 'rb').read()).decode()
JS = r"""  // ---- background music: Hopscotch Loop, dips while the reels spin ---- /* hopscotch */
  const MUS = '__MP3__', VOL = .75, LOW = .3; let mg = null, mb = null, mq = 0, src = null, at0 = 0, pos = 0;
  const load = () => { if (mb || mq || !ac) return; mq = 1; try { const t = atob(MUS), u = new Uint8Array(t.length); for (let i = 0; i < t.length; i++) u[i] = t.charCodeAt(i); ac.decodeAudioData(u.buffer, b => { mb = b; }, () => {}); } catch (e) {} };
"""
cut("  // ---- background music: an original 8-bar loop", "  const playing = () =>", JS.replace('__MP3__', M))
cut("  const music = () => {", "  const dip = d =>", r"""  const music = () => { if (!ac || !out) return; load(); if (!mg) { mg = ac.createGain(); mg.gain.value = .0001; mg.connect(out); } const p = playing(), T = ac.currentTime;
    if (!p) { if (src) { const o = src; src = null; pos = (pos + T - at0) % 30; mg.gain.cancelScheduledValues(T); mg.gain.setTargetAtTime(.0001, T, .06); try { o.stop(T + .35); } catch (e) {} } return; }
    if (!src && mb) { src = ac.createBufferSource(); src.buffer = mb; src.loop = true; src.loopStart = .2; src.loopEnd = 30.2; src.connect(mg); src.start(T + .4, .2 + (pos + .07) % 30); at0 = T + .4; mg.gain.cancelScheduledValues(T); mg.gain.setTargetAtTime(VOL, T + .4, .25); } };
  setInterval(() => { try { music(); } catch (e) {} }, 120);
""")
cut("  const dip = d =>", "  ['click', 'touchend']", "  const dip = d => { if (!mg || !src) return; const T = ac.currentTime; mg.gain.cancelScheduledValues(T); mg.gain.setTargetAtTime(LOW, T, .05); mg.gain.setTargetAtTime(VOL, T + d, .25); };\n")
cut("  window.__sndTest = async", "  // the approved star-coin burst", "")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('hopscotch ok')
