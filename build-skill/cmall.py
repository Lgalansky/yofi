# cmall (Dec 20, user: coins still not changing, it's the "Animation"): real votes paid out through two other paths that
#  still used the old small coins: votefeel's __vfFly (4 coins to the balance) and gemExplosion without o.mid (bigger
#  rewards like streaks, with the "+15 …" label). Both now use the Coin Master burst from cmburst/cmburst3 (big coins
#  that zoom out of the screen toward the player while the balance counts up). Tiny 'small' bursts stay as they were.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* cmall */' in s: sys.exit('cmall already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("  if (o.mid && !o.small) { /* cmburst */", "  if (!o.small) { /* cmburst */ /* cmall: all but small bursts */")
a = s.index("  for (let k = 0; k < 4; k++) { const f = document.createElement('i'); f.className = 'vf-fly';")
b = s.index("} catch (e) { try { paintGems(); } catch (e2) {} } };", a)
s = s[:a] + "  /* cmall */ if (window.__gemX) { window.__gemX(n, { mid: true, from: im }); return; }\n" + s[a:b] + s[b:]
open(p, 'w', encoding='utf-8').write(s); print('cmall ok')
