"""Win sound is the user's own upload, "Hopscotch Win" (Dec 25, 00:38, "Win sound"), instead of the jingle made in code. Runs last, after hopscotch.py.
usage: python3 hopwin.py in.html out.html
Starts the moment the third coin stops; the music stays low until it has finished."""
import sys, os, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* hopwin */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
M = base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'home-assets', 'sound', 'hopscotch-win.mp3'), 'rb').read()).decode()
R("const sWin = n => { if (!audio()) return; const t = ac.currentTime + .05;", "/* hopwin */ const WIN = '" + M + "'; let wb = null, ws = null;\n  const sWin = n => { if (!audio()) return; if (wb) { if (ws) try { ws.stop(); } catch (e) {} const g = ac.createGain(); g.gain.value = 1.15; g.connect(out); ws = ac.createBufferSource(); ws.buffer = wb; ws.connect(g); ws.start(ac.currentTime, .008); try { dip(1.15); } catch (e) {} return; } const t = ac.currentTime + .05;")
R("ac.decodeAudioData(u.buffer, b => { mb = b; }, () => {});", "ac.decodeAudioData(u.buffer, b => { mb = b; }, () => {}); const t2 = atob(WIN), u2 = new Uint8Array(t2.length); for (let i = 0; i < t2.length; i++) u2[i] = t2.charCodeAt(i); ac.decodeAudioData(u2.buffer, b => { wb = b; }, () => {});")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('hopwin ok')
