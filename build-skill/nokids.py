"""No photos of children: the four feed photos that showed a child (Best friends, Disco star, Big eyes, Pine road), and their
wide versions, become pets, an adult couple and the same road without the walkers. Pictures in art/feed (make.py makes them).
usage: python3 nokids.py in.html out.html"""
import sys, os, re, io, base64, hashlib
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); s = open(sys.argv[1], encoding='utf8').read()
MARK = '<!-- nokids -->'
if MARK in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already there'); sys.exit()
def enc(im, q):
    b = io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
Y = {'hugs': .34, 'disco': .42, 'bike': .33, 'pineroad': .45}  # where the wide crop is centred
OLD = {'76b20851c64ad25e8e2fc205f853d844': ('hugs', 't'),
       '28d436d13fe2e8e9bd36f5b57537e677': ('hugs', 'w'),
       'e45bbf7f650e0f2852f8974e1770c5f0': ('disco', 't'),
       'b8e113e7316547dbd51da8fbaf0cfc33': ('disco', 'w'),
       '95e27603818dfa7c81454c1c635e88e1': ('bike', 't'),
       'd2c0f000391cec97847dd8ce1fb75d1f': ('bike', 'w'),
       'f529f9990b42114319fb8b215c693077': ('pineroad', 't'),
       '485905819e7baec15412823585eb9224': ('pineroad', 'w')}
new = {}
for k, y in Y.items():
    m = Image.open(f'{H}/art/feed/{k}.jpg').convert('RGB'); w, h = m.size; c = w * 225 / 420; t = max(0, min(h - c, h * y - c / 2))
    new[k, 't'] = enc(m, 86); new[k, 'w'] = enc(m.crop((0, int(t), w, int(t + c))).resize((420, 225), Image.LANCZOS), 84)
n = [0]
def sub(m):
    k = OLD.get(hashlib.md5(m.group(1).encode()).hexdigest())
    if not k: return m.group(0)
    n[0] += 1; return new[tuple(k)]
s = re.sub(r'data:image/\w+;base64,([A-Za-z0-9+/=]{1500,})', sub, s); assert n[0] == 8, n
assert s.count('"title":"Disco star"') == 1; s = s.replace('"title":"Disco star"', '"title":"Sunset smiles"')
i = s.rfind('</body>'); s = s[:i] + MARK + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nokids ok')
