# Skill preview: every sample photo sits in the right category (user request).
#  The 21 sample photos are retagged with the app's own categories, and every screen looks them up the same way
#  (BATTLE_POOL), so captures, jackpots, Photo Duel rivals, landing samples and the tutorial all follow:
#    Pets    Sunset smile, Beach buddy, Stare-down, Sunbather, Puppy eyes, Adventure pup
#    Family  Best friends, Disco star, Big eyes
#    Travel  Quiet cove, Infinity sunset, Skyline glow, Inside the barrel
#    Nature  Pine road, Sun through cloud, Hilltop village, Eye contact
#    Garden  Palm garden, Almond blossom
#    Home    Pool with a view
#    Kitchen Night market
#  (Before: Nature, Garden and Home showed people photos; the surfer was "Best Garden & Flowers".)
#  Vote pairs now come from the same category as their heading ("Best Family Moments" = two family photos);
#  a category with fewer than 3 photos sits out of voting (so the same pair doesn't repeat) until it has more.
#  The food category is called Kitchen everywhere (it was Baking in the gallery and upload, Kitchen on Compete and in
#  the vote heading "Best Kitchen & Table"). The landing samples are Pets (Sunset smile), Family (Best friends) and Nature (Pine road), all upright photos.
# Usage: python3 build-skill/catfix.py in.html out.html  (run after rename.py)
import sys, json, re
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a)); s = s.replace(a, b)
TAG = {'goldie': 'Pets', 'beachdog': 'Pets', 'tabby': 'Pets', 'shades': 'Pets', 'kitten': 'Pets', 'hatdog': 'Pets',
       'hugs': 'Family', 'disco': 'Family', 'bike': 'Family',
       'cove': 'Travel', 'infinity': 'Travel', 'city': 'Travel', 'surf': 'Travel',
       'pineroad': 'Nature', 'sunburst': 'Nature', 'hilltop': 'Nature', 'tiger': 'Nature',
       'palms': 'Garden', 'almond': 'Garden', 'villa': 'Home', 'feast': 'Kitchen'}
i = s.find('const SEED = ['); j = s.find('];', i)
arr = json.loads(s[i + len('const SEED = '):j + 1])
assert {x['id'] for x in arr} == set(TAG), set(TAG) ^ {x['id'] for x in arr}
for x in arr: x['cat'] = TAG[x['id']]
s = s[:i] + 'const SEED = ' + json.dumps(arr, separators=(',', ':'), ensure_ascii=False) + s[j + 1:]
bp = re.search(r"BATTLE_POOL = \{[^}]*\}", s); assert bp
s = s.replace(bp.group(0), "BATTLE_POOL = { pets: 'Pets', selfie: 'Family', portrait: 'Family', style: 'Home', fitness: 'Garden', garden: 'Garden', food: 'Kitchen', travel: 'Travel', cars: 'Travel', city: 'Travel', street: 'Travel', arch: 'Travel', surf: 'Travel', action: 'Travel', night: 'Nature', wildlife: 'Nature', landscape: 'Nature', sunrise: 'Nature', golden: 'Nature', hiking: 'Nature' }")
ch = re.search(r"const CHAL = \{[^}]*\}", s); assert ch
s = s.replace(ch.group(0), "const CHAL = { Pets: 'Best Pet', Family: 'Best Family Moments', Travel: 'Best Travel & Cottage', Nature: 'Best Nature & Seasons', Garden: 'Best Garden & Flowers', Home: 'Best Home & Handmade', Kitchen: 'Best Kitchen & Table' }")
R("food: 'Baking', style: 'Home' }", "food: 'Kitchen', style: 'Home' }")
R("const pick = ['Pets', 'Baking', 'Family'].map(n => tiles.find(t => t.nm === n)).filter(Boolean), smp = (pick.length >= 3 ? pick : tiles).slice(0, 3);",
  "const smp = [['pets', 'Pets', 'goldie'], ['selfie', 'Family', 'hugs'], ['night', 'Nature', 'pineroad']].map(([k, nm, id]) => ({ k, nm, src: (SEED.find(z => z.id === id) || {}).src })).filter(t => t.src);")
R("try { smp.forEach(t => { const pool = BATTLE_POOL[t.k], x = SEED.find(z => z.src && z.cat === pool && !smp.some(o => o.src === z.src)); if (x) t.src = x.src; }); } catch (e) {}", "")
JS = r'''
// vote pairs come from one category (the heading is that category); a category with fewer than 3 photos sits out
seedPair = function () { if (!S.order) return [null, null]; const n = S.order.length, at = k => SEED[S.order[((S.jIdx + k) % n + n) % n]];
  const cnt = {}; SEED.forEach(x => { cnt[x.cat] = (cnt[x.cat] || 0) + 1; });
  let s0 = 0; while (s0 < n && (cnt[at(s0).cat] || 0) < 3) s0++; if (s0 >= n) s0 = 0; const a = at(s0);
  let k = s0 + 1; while (k < s0 + n && (at(k) === a || at(k).cat !== a.cat)) k++; const b = at(k) !== a ? at(k) : at(s0 + 1);
  return [a, b]; };
seedAt = function () { const pr = seedPair(); return pr[0]; };
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
open(p, 'w').write(s); print('catfix ok')
