# Skill preview (Dec 18, user: "Why no shield icon for raid blocked"). On the "Raid blocked!" pop the shield used to
# crack and fall off the photo, so the pop ended with no shield on it. Now it takes the hit, shakes and cracks in two,
# but stays on the photo, slightly split, next to "✓ Luna is safe".
# Usage: python3 build-skill/shieldcrack.py in.html out.html   (preview: after shieldsplus.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* shieldcrack */' in s: sys.exit('shieldcrack already applied')
for a, b in [("@keyframes shxL{0%{transform:none;opacity:1}100%{transform:translate(-26px,60px) rotate(-32deg);opacity:0}}",
              "/* shieldcrack */@keyframes shxL{0%{transform:none}100%{transform:translate(-3px,2px) rotate(-5deg)}}"),
             ("@keyframes shxR{0%{transform:none;opacity:1}100%{transform:translate(26px,64px) rotate(30deg);opacity:0}}",
              "@keyframes shxR{0%{transform:none}100%{transform:translate(3px,3px) rotate(5deg)}}"),
             ("animation:shxL 1.1s ease-in 1.6s both", "animation:shxL .35s cubic-bezier(.3,1.8,.5,1) 1.55s both"),
             ("animation:shxR 1.1s ease-in 1.6s both", "animation:shxR .35s cubic-bezier(.3,1.8,.5,1) 1.55s both")]:
    assert s.count(a) == 1, a[:60]; s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s); print('shieldcrack ok')
