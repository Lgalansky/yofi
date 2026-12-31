"""New players see "Add your first photo" on the Free Roll page (Dec 31, 12:18, Larry: "Ok"). Runs after afterreg.py.
usage: python3 firstphoto.py in.html out.html
- Heading only: with no photos of your own it says "Add your first photo"; from the first photo on it says "Add a new photo"."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* firstphoto */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
b = "return { signed: !!(S.user && !S.user.guest), nm: id =>"
assert s.count(b) == 1
s = s.replace(b, "return { signed: !!(S.user && !S.user.guest), n: S.photos.length, nm: id =>")
a = "? 'Enter your new photo' : 'Add a new photo'}</b></span>`;"
assert s.count(a) == 1
s = s.replace(a, "? 'Enter your new photo' : /* firstphoto */ FI.n !== 0 ? 'Add a new photo' : 'Add your first photo'}</b></span>`;")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('firstphoto ok')
