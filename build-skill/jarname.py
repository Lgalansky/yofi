"""The Photo Bank names the photo it pictures (Dec 30, 22:35, found while showing Larry the screen after the Daily Free Roll). Runs last, after quiznodog.py.
usage: python3 jarname.py in.html out.html
- With coins in the bank, the name is the photo that earned them ("Milo earned 70 coins"), not the newest or best photo; "Your photos" when several did. An empty bank still names the photo on show now."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* jarname */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
a = "const one = h.length === 1 ? h[0] : null;"
assert s.count(a) == 1, s.count(a)
s = s.replace(a, "/* jarname */ let one = h.length === 1 ? h[0] : null; if (S.vgJar > 0) try { one = S.vgJarMix ? null : jarPhoto() || one; } catch (e) {}")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('jarname ok')
