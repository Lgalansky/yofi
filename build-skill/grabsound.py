"""Sound in grabs, and the balance on navy (Dec 28, 12:20, Larry: "No sound in raids", "I like the balance on navy background like the pre reg"). Runs last, after onejack.py.
usage: python3 grabsound.py in.html out.html
- A grab: a whoosh when it starts, a tick for every number their score spins through, a drum roll before it lands, a thud when it lands, then the reveal sparkle for a win or the soft miss sound for a loss. "You won a photo!" pops. Winning a photo back is the same. The voting win sound is not used: that is for right votes only.
- While you were away: a rustle and the miss sound when a rival took a photo, a sparkle when a Guard Dog stopped one. A phone only plays these once the player has touched the page.
- All of it follows the speaker button on the Vote screen (S.sndOff).
- The cash and coins at the top of every screen are white on the navy of the welcome voting balance (#1E3A6E, white ring)."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* grabsound */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
R("drum: sDrum, win: sWin };", "drum: sDrum, win: sWin, /* grabsound */ miss: sMiss, tick: n => { if (!audio()) return; const t = ac.currentTime + .005; tone(t, 430 + n * 16, .06, .2, 'triangle'); noise(t, .02, .16, 2400); } };\n  window.__snd = (f, ...a) => { try { window.__wReel[f](...a); } catch (e) {} };")
R("RV.fx = { t, me, roll, won, stage: 1 }; renderGalleries();", "RV.fx = { t, me, roll, won, stage: 1 }; renderGalleries(); let tk = 0; window.__snd('fly'); setTimeout(() => { if (RV.fx && RV.fx.t === t) window.__snd('drum', 1050); }, 2200);")
R("if (q) q.textContent = 30 + Math.floor(Math.random() * 70); el += gap;", "if (q) q.textContent = 30 + Math.floor(Math.random() * 70); window.__snd('tick', tk++); el += gap;")
R("RV.fx.stage = 2; renderGalleries(); }, 3300);", "RV.fx.stage = 2; renderGalleries(); window.__snd('land', 0); }, 3300);")
R("RV.fx.stage = 3; renderGalleries(); try { if (won) celebrateFx(); } catch (e) {}", "RV.fx.stage = 3; renderGalleries(); if (won) window.__snd('shine', 1); else window.__snd('miss'); try { if (won) celebrateFx(); } catch (e) {}")
R("window.__rgOk = Date.now() + 1500; celebrate({ src: t.src, score: '', title: back", "window.__snd('pop'); window.__rgOk = Date.now() + 1500; celebrate({ src: t.src, score: '', title: back")
R("const told = () => { const t = q('[data-say]'); if (!t) return; t.classList.add('told');", "const told = () => { const t = q('[data-say]'); if (!t) return; t.classList.add('told'); if (g) { window.__snd('rustle'); setTimeout(() => window.__snd('miss'), 160); } else window.__snd('shine', 0);")
W = 'html body:is(#nvA,#nvB,body) #shell#shell#shell#shell > .wallet'
css = '\n'.join([W + '{background:#1E3A6E!important;border-color:transparent!important;box-shadow:0 0 0 3px #fff,0 6px 14px -4px rgba(10,25,70,.45)!important}', W + '>.wb{background:#1E3A6E!important;color:#fff!important;box-shadow:none!important}', W + '>.wb :is(b,span:not(.gplus),small){color:#fff!important}', W + '{width:max-content!important;max-width:none!important;flex:0 0 auto!important}', W + '>.wb{width:auto!important;min-width:max-content!important;flex:0 0 auto!important;padding-left:12px!important;padding-right:12px!important}', W + '>#gemPill{border-left:1.5px solid rgba(255,255,255,.28)!important}'])
css += '\n@media (max-width:400px){' + W + '>.wb{padding-left:7px!important;padding-right:7px!important}' + W + '>.wb b{font-size:15px!important}' + W + '>.wb .gplus{margin-left:3px!important}}@media (max-width:385px){' + W + '>#wCash>svg{display:none!important}' + W + '>.wb{padding-left:6px!important;padding-right:6px!important}' + W + '>.wb b{font-size:14px!important}}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* navybal css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('grabsound ok')
