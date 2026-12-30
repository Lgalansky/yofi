"""Larry's own shield, everywhere (Dec 30, 23:55, his picture, art/guard-larry.png). Runs last, after shieldbig.py.
usage: python3 larryshield.py in.html out.html
- His German shepherd shield, unchanged, on the reels and the Guard tab (guard-reel), "Shield won!" (guard-shield), the Shield mission tile (shield-tile) and every badge (guard-badge). The same dog, cut from it (guard-larry-cut.py), holds the photo on "Milo is safe!" (guard-body, guard-front). Supersedes the drawings of newguard.py and shieldbig.py."""
import sys, re, base64, os
s = open(sys.argv[1], encoding='utf8').read()
if '/* larryshield */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
B = lambda f: base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art', f), 'rb').read()).decode()
def X(pre, f, n=1):
    global s
    m = re.search(re.escape(pre) + r'([A-Za-z0-9+/=]+)', s); assert m, pre
    assert s.count(m.group(1)) == n, (pre, s.count(m.group(1))); s = s.replace(m.group(1), B(f))
X('"shield": "data:image/webp;base64,', 'guard-reel.webp', 2)
X("window.__dogB = 'data:image/webp;base64,", 'guard-badge.webp'); X('shb-b gdx"><img src="data:image/webp;base64,', 'guard-shield.webp'); X("const SHT = 'data:image/jpeg;base64,", 'shield-tile.jpg')
X(", DB = 'data:image/webp;base64,", 'guard-body.webp'); X(", DF = 'data:image/webp;base64,", 'guard-front.webp')
assert s.count('/* shieldbig */') == 1; s = s.replace('/* shieldbig */', '/* shieldbig */ /* larryshield */')
open(sys.argv[2], 'w', encoding='utf8').write(s); print('larryshield ok')
