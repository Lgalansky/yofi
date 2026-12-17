# Skill preview (Dec 17, user: "Please add: Select a rival to raid" on Your rivals).
# Subtitle under "Your rivals": "Select a rival to raid · 4 raids left today" (was "4 raids ready today · your score first").
# Usage: python3 build-skill/rivalsub.py in.html out.html   (preview: after diamondshield.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
a = "<p class=\"rv-sub\">${n ? `${n} raid${n === 1 ? '' : 's'} ready today` : 'No raids left today · back tomorrow'} · your score first</p>"
b = "<p class=\"rv-sub\">${n ? `Select a rival to raid · ${n} raid${n === 1 ? '' : 's'} left today` : 'No raids left today · back tomorrow'}</p>"
assert s.count(a) == 1, s.count(a)
s = s.replace(a, b)
open(p, 'w').write(s); print('rivalsub ok')
