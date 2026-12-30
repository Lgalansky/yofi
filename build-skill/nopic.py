"""No "Add your profile photo" step (Dec 30, 11:24, screenshot, "Remove this selfie step not needed"). Runs last, after improveask.py.
usage: python3 nopic.py in.html out.html
- Challenging a friend goes straight on. A profile photo can still be added from the profile."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* nopic */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
a = "if (!(S.user && (S.user.pic || S.picSkip))) { needPic("
assert s.count(a) == 5, s.count(a); s = s.replace(a, "if (false) { needPic(")
b = "function needPic(then) {"; assert s.count(b) == 1; s = s.replace(b, "/* nopic */ " + b)
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nopic ok')
