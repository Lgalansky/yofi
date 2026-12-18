# Skill preview (Dec 18, user: "Rather use 1 colour, makes no diff"). One shield colour: Diamond 80+ photos show the
# same blue shield badge as a photo protected by a won shield (was gold).
# Usage: python3 build-skill/shieldone.py in.html out.html   (preview: after shieldcrack.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* shieldone */' in s: sys.exit('shieldone already applied')
a = "p.shield ? 'b' : p.s.total >= SAFE ? 'd' : null;"
assert s.count(a) == 1
s = s.replace(a, "p.shield || p.s.total >= SAFE ? 'b' : null; /* shieldone */")
open(p, 'w', encoding='utf-8').write(s); print('shieldone ok')
