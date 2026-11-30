# Skill preview: every capture always has at least one card you can win (user request).
#  - The wall always holds a card from a collection you've started: if none is left in the usual pool (all taken
#    already), one is dealt from that category again rather than showing three locked cards.
#  - The surprise shield only lands when two or more cards are open, so one open card always stays winnable.
# Usage: python3 build-skill/capone.py in.html out.html  (run after stakelab.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("if (!a.length) return sh.slice(0, 3);",
  "if (!a.length) { const mine = new Set(S.photos.flatMap(p => [p.src, p.orig, p.seedSrc])), oc = GAL.PATH.filter(c => ok(c)); for (const c of oc) { const x = SEED.find(z => z.src && z.cat === BATTLE_POOL[c] && !mine.has(z.src)); if (x) { a.push({ key: x.id, src: x.src, nm: x.title || 'Photo', cat: c, sc: 68 + hsh(x.id) % 22 }); break; } } }\n    if (!a.length) return sh.slice(0, 3);")
R("const free = cs.filter(c => !c.dataset.lk); if (!free.length) return;", "const free = cs.filter(c => !c.dataset.lk); if (free.length < 2 && !window.__shForce) return; if (!free.length) return;")
open(p, 'w').write(s); print('capone ok')
