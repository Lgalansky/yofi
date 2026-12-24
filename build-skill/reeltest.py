"""Tester's shortcut (Dec 25, 08:56, user: "Let's play the new voting with the new elements"). Runs last, after raidback.py.
usage: python3 reeltest.py in.html out.html
Profile > Settings > "Test: play every reel win" goes to voting, where each crowd match lands the next special in turn: Joker, 2x votes, 2x photos, Guard Dog, Photo Raid (skipped if the player has no scored photo). TESTING ONLY: leave this step out of the build before pushing live."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* reeltest */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
R("""<button class="btn quiet block" id="mS">Spend coins</button>""", """<button class="btn quiet block" id="mS">Spend coins</button><button class="btn quiet block" id="mRl">Test: play every reel win</button>""")
R("""$('#mS').onclick = () => openStore();\n  if ($('#pfAv'))""", """$('#mS').onclick = () => openStore();
  /* reeltest */ if ($('#mRl')) $('#mRl').onclick = () => { window.__rlT = 1; S.rlSp = null; S.boostN = 0; S.x2p = 0; S.rlQ = ['coins', 'x2', 'x2p', 'shield'].concat((S.photos || []).some(p => p.s && !p.card && !p.heldBy) ? ['steal'] : []); save(); closeSheet(); $('#segJudge').click(); };
  if ($('#pfAv'))""")
R("setInterval(() => { try { place(); } catch (e) {} }, 200);\n})();\nasync function vote(pick)", "setInterval(() => { try { place(); if (!busy && !S.rlSp && S.rlQ && S.rlQ.length) { const k = S.rlQ.shift(); S.rlSp = { k, n: k === 'coins' ? 100 : 0 }; save(); } } catch (e) {} }, 200);\n})();\nasync function vote(pick)")
R('window.__mrGrab = () => window.__mrOpen() >= 3;', 'window.__mrGrab = () => !!window.__rlT || window.__mrOpen() >= 3;') # raids are open while testing, until the app reloads
open(sys.argv[2], 'w', encoding='utf8').write(s); print('reeltest ok')
