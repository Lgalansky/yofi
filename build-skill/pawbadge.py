# pawbadge (Dec 19, user chose B): the Guard Dog badge is the blue shield with a white paw print inside (was a star).
# Also: the demo photo no longer enters the Free Roll (user: it's a way to skip the Free Roll and get voting), and the
# Level 1 friend challenge reveal is 25 coins to win 50 (art/fch-tile reads WIN 50 COINS).
import sys, base64, os, re
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* pawbadge */' in s: sys.exit('pawbadge already applied')
d = os.path.dirname(os.path.abspath(__file__))
def R(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b, 1)
R('<path d="M20 13.2l2.2 4.6 5 .6-3.7 3.4 1 5-4.5-2.5-4.5 2.5 1-5-3.7-3.4 5-.6z" fill="#fff"/>',
  '<g fill="#fff"><ellipse cx="20" cy="26" rx="5.6" ry="4.6"/><ellipse cx="13.6" cy="19.4" rx="2.3" ry="2.9"/><ellipse cx="17.8" cy="15.6" rx="2.3" ry="2.9"/><ellipse cx="22.2" cy="15.6" rx="2.3" ry="2.9"/><ellipse cx="26.4" cy="19.4" rx="2.3" ry="2.9"/></g>')
# demo photo: just to get started, not a Free Roll entry
s = s.replace("window.__frWant = 1; closeSheet(); setTimeout(() => { if (window.__fvDemo)", "window.__frWant = 0; closeSheet(); setTimeout(() => { if (window.__fvDemo)")
R("m.onclick = e => { e.preventDefault(); window.__frWant = 1; window.__fvDemo(dm.src, dm.cat, dm.nm); };", "m.onclick = e => { e.preventDefault(); window.__frWant = 0; window.__fvDemo(dm.src, dm.cat, dm.nm); };")
# friend challenge reveal: 25 coins, win 50
R("S.frSt = 'gem'; S.frGemAmt = 100; save(); window.__dxFriend && window.__dxFriend('gems', 100);", "S.frSt = 'gem'; S.frGemAmt = 25; save(); window.__dxFriend && window.__dxFriend('gems', 25);")
R('alt="Friend challenge: win 200 coins against a friend"', 'alt="Friend challenge: win 50 coins against a friend"')
m = re.search(r"const FCH_IMG = '(data:image/jpeg;base64,[A-Za-z0-9+/=]+)'", s); assert m
s = s[:m.start(1)] + 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(d, 'art', 'fch-tile.jpg'), 'rb').read()).decode() + s[m.end(1):]
s = s.replace('</body>', '<style>/* pawbadge */</style>\n</body>', 1)
open(p, 'w', encoding='utf-8').write(s); print('pawbadge ok')
