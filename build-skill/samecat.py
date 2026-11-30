# Skill preview: rival photos always come from the same category, and a photo isn't filed by default (user feedback).
#  1. Photo Duel, Jackpot Duel and the duel cards picked rivals with a fallback to the WHOLE library when the category
#     ran short (Home and Kitchen have one sample each), and kept rivals chosen under the old category tags in saved
#     data, and an older patch (compete.py) re-pointed Garden to Nature photos and Home to Travel photos.
#     Now the fallback stays in the same category, saved rivals from another category are dropped, and Garden / Home
#     use their own photos.
#  2. The upload sheet no longer preselects your last category (that sent a profile picture into Pets): the photo
#     scan picks the category, or the player picks it. Claude is told selfies, profile pictures and portraits are Family.
# Usage: python3 build-skill/samecat.py in.html out.html  (run after shieldtip.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a)); s = s.replace(a, b)
SAME = "SEED.filter(x => x.cat === BATTLE_POOL[%s])"
R("pool = SEED.filter(x => x.cat === BATTLE_POOL[k] && !mineS.has(x.src)), list = pool.length ? pool : SEED;",
  "pool = SEED.filter(x => x.cat === BATTLE_POOL[k] && !mineS.has(x.src)), list = pool.length ? pool : (" + SAME % 'k' + ".length ? " + SAME % 'k' + " : SEED);")
R("pool = SEED.filter(x => x.cat === BATTLE_POOL[cat] && !mineS.has(x.src));\n  const list = pool.length ? pool : SEED;",
  "pool = SEED.filter(x => x.cat === BATTLE_POOL[cat] && !mineS.has(x.src));\n  const list = pool.length ? pool : (" + SAME % 'cat' + ".length ? " + SAME % 'cat' + " : SEED);")
R("same = pool.filter(x => x.cat === BATTLE_POOL[cat]), list = same.length ? same : pool;",
  "same = pool.filter(x => x.cat === BATTLE_POOL[cat]), list = same.length ? same : (" + SAME % 'cat' + ".length ? " + SAME % 'cat' + " : pool);")
R("BATTLE_POOL, { night: 'Nature', fitness: 'Nature', style: 'Travel' }", "BATTLE_POOL, { night: 'Nature', fitness: 'Garden', style: 'Home' }")
R("let cat = window.__preCat || S.lastCat || null, typed = false;", "let cat = window.__preCat || null, typed = false;")
R("Which categories does the photo clearly fit? A photo may fit more than one (a dog in a garden fits Pets and Garden).",
  "Which categories does the photo clearly fit? A photo may fit more than one (a dog in a garden fits Pets and Garden). Photos of people (selfies, profile pictures, portraits, groups) are Family; Pets only when an animal is a main subject.")
JS = r'''
// rivals saved under another category are dropped (they're re-dealt from the right one)
(() => { try { const catOf = src => (SEED.find(x => x.src === src) || {}).cat; let ch = 0;
  Object.keys(S.kings || {}).forEach(c => { const k = S.kings[c], want = BATTLE_POOL[c]; if (k && want && catOf(k.src) && catOf(k.src) !== want) { delete S.kings[c]; ch = 1; } });
  if (ch) save();
  const _h2 = h2hSheet; h2hSheet = function () { try { const me = fighters()[0], want = me && BATTLE_POOL[me.cat || 'any'], c = H2H_RV && catOf(H2H_RV); if (want && c && c !== want) H2H_RV = null; } catch (e) {} return _h2.apply(this, arguments); };
} catch (e) {} })();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
open(p, 'w').write(s); print('samecat ok')
