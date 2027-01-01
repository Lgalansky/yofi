"""One set of sounds for the whole app, from real instruments (Jan 1, 12:01-12:03, Larry: "I don't love the sound effects they could be better", "consistent with whole app"). Runs after awayone.py, last.
usage: python3 soundkit.py in.html out.html
- sounds/*.mp3 are mixed by sounds/mix.py from VCSL recordings (github.com/sgossner/VCSL, CC0: free to use, no credit needed): marimba, harp, saxophone, timpani, bells, cymbal, woodblock.
- The shared sound names (`__snd`: pop, fly, land, good, fan, lose, draw, coins, shine, miss, tick, drum) now play the set, so Photo Grab, the duels, pops and coins match. The Photo Grab names: step, heart, roll / rollx, over, hold, unlock, glide.
- Kept as they were: the voting reels and their win sound (approved), the music, and the Daily Quiz voice.
- If a sound isn't ready or can't play, the old made-in-code one plays instead. All follow the speaker button."""
import sys, os, base64, json, glob
s = open(sys.argv[1], encoding='utf8').read()
if '/* soundkit */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sounds')
kit = {os.path.basename(f)[:-4]: base64.b64encode(open(f, 'rb').read()).decode() for f in sorted(glob.glob(D + '/*.mp3'))}
a = s.index("  let dsAt = 0; window.__duelEnd = r =>"); assert s.count("  let dsAt = 0; window.__duelEnd = r =>") == 1
js = r'''  /* soundkit */ { const KIT = %s, B = {}, W = window.__wReel, old = { ...W }; let asked = 0, roll = null;
    const load = () => { if (asked || !ac) return; asked = 1; Object.keys(KIT).forEach(k => { try { const b = Uint8Array.from(atob(KIT[k]), c => c.charCodeAt(0)); const p = ac.decodeAudioData(b.buffer, x => { B[k] = x; }, () => {}); if (p && p.catch) p.catch(() => {}); } catch (e) {} }); };
    const wake = () => { if (audio()) load(); }; ['click', 'touchend'].forEach(k => document.addEventListener(k, wake, { passive: true, capture: true }));
    const play = (k, v = 1, r = 1, low) => { if (!audio()) return 1; load(); const x = B[k]; if (!x) return 0; const n = ac.createBufferSource(), g = ac.createGain(); n.buffer = x; n.playbackRate.value = r; g.gain.value = v * 1.5; n.connect(g); g.connect(out); if (low) try { dip(low); } catch (e) {} n.start(ac.currentTime + .005); window.__sfxN = (window.__sfxN || 0) + 1; return { n, g }; };
    const MAJ = [0, 2, 4, 7, 9], up = i => Math.pow(2, (MAJ[i %% 5] + 12 * Math.floor(i / 5) - 12) / 12), stop = () => { if (!roll || roll === 1) { roll = null; return; } const { n, g } = roll, t = ac.currentTime; roll = null; g.gain.cancelScheduledValues(t); g.gain.setTargetAtTime(0, t, .05); try { n.stop(t + .35); } catch (e) {} };
    const K = (k, v, low, o) => (...a) => { if (!play(k, v, 1, low) && o && old[o]) old[o](...a); };
    Object.assign(W, { pop: K('tap', .8, 0, 'pop'), fly: K('swish', .8, 0, 'fly'), land: (i = 0) => { if (!play('land', .8, i ? 1.122 : 1)) old.land(i); }, good: K('good', .8, 0, 'good'), fan: K('win', .95, 3, 'fan'), lose: K('sad', .8, 2.4, 'lose'), draw: K('draw', .8, 1, 'draw'), coins: K('coin', .75, 1.2, 'coins'), shine: K('shine', .8, 1.2, 'shine'), miss: K('miss', .8, .8, 'miss'),
      tick: n => { if (!play('step', .6, up(Math.min(14, n | 0)))) old.tick(n); }, drum: ms => { stop(); roll = play('roll', .9); if (!roll) { old.drum(ms); return; } setTimeout(stop, (ms || 1050) + 60); },
      step: i => { if (!play('step', .75, up(Math.max(0, Math.min(14, i | 0))))) old.tick(i); }, heart: (v = 1, r = 1) => { if (!play('heart', v, r) && old.beat) old.beat(); }, roll: () => { stop(); roll = play('roll', 1.1, 1, 4) || null; }, rollx: stop, over: K('over', .9, 1, 'uhoh'), hold: K('hold', .8, 1, 'clank'), unlock: K('open', .9, 1.6, 'unlock'), glide: K('glide', 1, 1.6, 'fly') }); }
''' % json.dumps(kit)
s = s[:a] + js + s[a:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('soundkit ok', sum(map(len, kit.values())) // 1024, 'KB')
