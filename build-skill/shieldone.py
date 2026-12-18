# Skill preview (Dec 18, user: "Rather use 1 concept"). One shield look: the blue shield badge shows only on a photo
# a won shield is protecting. Diamond 80+ photos no longer carry a gold shield badge (they can't be raided anyway).
# Usage: python3 build-skill/shieldone.py in.html out.html   (preview: after shieldcrack.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* shieldone */' in s: sys.exit('shieldone already applied')
a = "p.shield ? 'b' : p.s.total >= SAFE ? 'd' : null;"
assert s.count(a) == 1
s = s.replace(a, "p.shield ? 'b' : null; /* shieldone */")
open(p, 'w', encoding='utf-8').write(s); print('shieldone ok')
