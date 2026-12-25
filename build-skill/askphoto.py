"""Free voters are asked for a photo (Dec 25, 23:02, user: "When I started to vote for free. I still need to prompt for to upload a photo"). Runs last, after comebackhero.py.
usage: python3 askphoto.py in.html out.html
- After five free votes and signing up, the "Add your photo" pop opens straight away (it replaces the welcome toast, which sat on top of the Add button).
- "Keep voting without signing up": the same pop after five more votes.
- Closed without a photo: asked once more later (10 more votes, 15 for a guest), then never again. It waits for a quiet moment on Vote, so it never lands on another pop."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* askphoto */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("  function addFor(i) { rollT(i); }", """  /* askphoto */
  window.__askPhoto = (now, gap) => { S.adAsk = { v: (S.votes || 0) + (now ? 0 : 5), gap, n: 2 }; try { save(); } catch (e) {} };
  setInterval(() => { try { const A = S.adAsk; if (!A || !(A.n > 0) || !S.user || S.fvStage !== 'done') return;
    if ((S.photos || []).some(p => p.s && !p.card)) { S.adAsk = null; save(); return; }
    { const c = document.querySelector('#coach.on'); if (c && /Add a photo/.test(c.textContent)) A.v = Math.max(A.v, (S.votes || 0) + 6); } // another pop just asked
    if ((S.votes || 0) < A.v || judging || $('#panes').dataset.at !== 'judge' || document.querySelector('#fv, #dp, #alp, .jb-pop, .gm-pop, .dlv-o, .dx, .dxs, #coach.on, #sheet.on, #flow.on, #vfTile, #ppTile') || (window.__mrBusy && window.__mrBusy())) { A.q = 0; return; }
    if (!(A.q = (A.q || 0) + 1) || A.q < 2) return; // two quiet looks in a row
    A.q = 0; A.n--; A.v = (S.votes || 0) + A.gap; save(); addPop({}); } catch (e) {} }, 450);
  function addFor(i) { rollT(i); }""")
R("close(); setTimeout(() => { try { toast(`Welcome! Your ${S.gems} coins are safe`); } catch (e) {} }, 500); return; }", "window.__askPhoto(1, 10); close(); return; }")
R("S.fvLater = 1; if (!P) { save(); close(); return; }", "S.fvLater = 1; if (!P) { save(); window.__askPhoto(0, 15); close(); return; }")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('askphoto ok')
