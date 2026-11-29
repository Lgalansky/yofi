# Skill preview: a player never meets their own photo as someone else's (user feedback: no duplicate photos).
#  A player can upload one of Yofi's sample photos (from the landing screen or a saved copy). The upload is re-encoded,
#  so the app didn't know it was the same picture and could show it back as a rival's photo, a capture target or in
#  the tutorial. Now, after each upload, the photo is compared with the sample library by its look (a small 8x8
#  brightness fingerprint); a match is remembered on the photo (p.seedSrc) and every "is this the player's photo?" check
#  (captures, jackpot and duel rivals, Vote pairs, the tutorial) treats that sample as the player's own.
# Usage: python3 build-skill/dupseed.py in.html out.html  (run after catcheck.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
a = "S.photos.flatMap(p => [p.src, p.orig])"
n = s.count(a); assert n >= 5, n
s = s.replace(a, "S.photos.flatMap(p => [p.src, p.orig, p.seedSrc])")
JS = r'''
// ---- spot uploads that are Yofi sample photos ----
(() => {
  const H = new Map();
  const hash = src => H.has(src) ? H.get(src) : (H.set(src, new Promise(res => { const im = new Image(); im.onload = () => { try { const c = document.createElement('canvas'); c.width = c.height = 8; const g = c.getContext('2d'); g.drawImage(im, 0, 0, 8, 8);
      const d = g.getImageData(0, 0, 8, 8).data, v = []; for (let i = 0; i < 64; i++) v.push(d[i * 4] * .3 + d[i * 4 + 1] * .59 + d[i * 4 + 2] * .11); const m = v.reduce((x, y) => x + y, 0) / 64; res(v.map(x => x > m ? 1 : 0)); } catch (e) { res(null); } };
      im.onerror = () => res(null); im.src = src; })), H.get(src));
  const dist = (a, b) => { let n = 0; for (let i = 0; i < 64; i++) if (a[i] !== b[i]) n++; return n; };
  let busy = false;
  const run = async () => { if (busy || !S || !S.photos) return; const todo = S.photos.filter(p => !p.seedChk && (p.orig || p.src)); if (!todo.length) return; busy = true;
    try { for (const p of todo) { const h = await hash(p.orig || p.src); let best = null, bd = 99;
        if (h) for (const x of SEED) { if (!x.src) continue; const k = await hash(x.src); if (!k) continue; const d = dist(h, k); if (d < bd) { bd = d; best = x; } }
        p.seedChk = 1; if (best && bd <= 8) p.seedSrc = best.src; }
      save(); } catch (e) {} busy = false; };
  setInterval(run, 1500); setTimeout(run, 300);
  // Vote pairs skip the player's own photos
  const _sp = seedPair; seedPair = function () { const mine = new Set(S.photos.flatMap(p => [p.src, p.orig, p.seedSrc]));
    let pr = _sp.apply(this, arguments), guard = 0; const j0 = S.jIdx;
    while (pr[0] && (mine.has(pr[0].src) || mine.has(pr[1] && pr[1].src)) && guard++ < 40) { S.jIdx++; pr = _sp.apply(this, arguments); }
    if (guard >= 40) { S.jIdx = j0; pr = _sp.apply(this, arguments); } return pr; };
})();
'''
a2 = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a2) == 1
s = s.replace(a2, JS + a2)
open(p, 'w').write(s); print('dupseed ok', n)
