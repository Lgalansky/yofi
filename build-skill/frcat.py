# frcat (Dec 19, user: "Free roll category changes daily"): the Daily Free Roll's category now uses the app's own
#  category names (Pets, Travel, Nature, Family, Garden, Kitchen, Home: the ones the photo flow and website use), one
#  per day in turn. It was a separate list (Landscapes, Food, Night, Style, People), so "Food" on the Free Roll was
#  "Kitchen" everywhere else.
#  The Level 1 photo mission asks for today's category: "Add a Kitchen photo, get it to 70". Only a photo in today's
#  category counts and is entered in tonight's Free Roll. The Yofi demo photo comes from today's category.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* frcat */' in s: sys.exit('frcat already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
R("const CATS = ['Landscapes', 'Pets', 'Food', 'Travel', 'Night', 'Style', 'People'];",
  "const CATS = ['Pets', 'Travel', 'Nature', 'Family', 'Garden', 'Kitchen', 'Home']; /* frcat */")
R("const FRC = { Landscapes: ['night', 'travel', 'landscape', 'sunrise', 'golden'], Pets: ['pets', 'wildlife'], Food: ['food'], Travel: ['travel', 'arch', 'city', 'street'], Night: ['night'], Style: ['style'], People: ['selfie', 'portrait'] };",
  "const FRC = { Pets: ['pets', 'wildlife'], Travel: ['travel', 'arch', 'city', 'street'], Nature: ['night', 'landscape', 'sunrise', 'golden'], Family: ['selfie', 'portrait'], Garden: ['fitness'], Kitchen: ['food'], Home: ['style'] };")
# the demo photo for each category (Free Roll page link and the mission's demo link)
R("const DEMO = { Landscapes: ['cove', 'travel'], Pets: ['goldie', 'pets'], Food: ['feast', 'food'], Travel: ['city', 'travel'], Night: ['city', 'night'], Style: ['disco', 'style'], People: ['hugs', 'portrait'] };",
  "const DEMO = { Pets: ['goldie', 'pets'], Travel: ['cove', 'travel'], Nature: ['pineroad', 'night'], Family: ['hugs', 'selfie'], Garden: ['almond', 'fitness'], Kitchen: ['feast', 'food'], Home: ['villa', 'style'] };", 2)
# mission 2: today's category
R("{ ic: '📸', t: () => best() ? 'Get your photo to 70' : 'Add a photo, get it to 70', n: 70, p: () => (best() ? best().s.total : 0), lab: v => best() ? `${v}/70` : 'No photo yet', fr: 1, tap: improve, nx: 'Reward: your photo in the $100 Free Roll',",
  "{ ic: '📸', t: () => `Get a ${frC()} photo to 70`, n: 70, p: () => (bestFit() ? bestFit().s.total : 0), lab: v => bestFit() ? `${v}/70` : 'No photo yet', fr: 1, tap: () => { const b = bestFit(); if (b) { S.cur = b.id; save(); try { go('studio'); } catch (e) {} } else { window.__preCat = (window.__frFit ? window.__frFit()[0] : null) || null; addPhoto(); } }, nx: 'Reward: your photo in the $100 Free Roll',")
R("win: () => { const p = mine().filter(q => q.s.total >= 70).sort((a, b) => b.s.total - a.s.total)[0]; const m = M(); m.frOn = 1; m.frDay0 = td();",
  "win: () => { const p = fitPh().filter(q => q.s.total >= 70).sort((a, b) => b.s.total - a.s.total)[0]; const m = M(); m.frOn = 1; m.frDay0 = td();")
R("    const best = () => mine().reduce((a, p) => (!a || p.s.total > a.s.total ? p : a), null);",
  """    const best = () => mine().reduce((a, p) => (!a || p.s.total > a.s.total ? p : a), null);
    const frC = () => (window.__frCat ? window.__frCat() : 'Pets'), fitPh = () => { const f = window.__frFit ? window.__frFit() : []; return mine().filter(p => !f.length || f.includes(p.cat)); };
    const bestFit = () => fitPh().reduce((a, p) => (!a || p.s.total > a.s.total ? p : a), null);""")
R("text: `<b>+100 coins.</b> ${best() ? 'Spend them on your photo to get it to 70' : 'Add a photo to spend them'} and unlock tonight’s <b>$100 Free Roll</b>.`,\n          cta: best() ? 'Improve my photo' : 'Add my photo', onCta: () => best() ? improve() : addPhoto(), later: best() ? 'Keep voting' : 'Use a Yofi demo photo', onLater: () => { if (!best()) demoPhoto(); } }); } },",
  "text: `<b>+100 coins.</b> ${bestFit() ? `Spend them getting your ${frC()} photo to 70` : `Today’s Free Roll is <b>${frC()}</b>. Add a ${frC().toLowerCase()} photo to spend them on`} and unlock tonight’s <b>$100 Free Roll</b>.`,\n          cta: bestFit() ? 'Improve my photo' : 'Add my photo', onCta: () => { const b = bestFit(); if (b) { S.cur = b.id; save(); try { go('studio'); } catch (e) {} } else addPhoto(); }, later: bestFit() ? 'Keep voting' : 'Use a Yofi demo photo', onLater: () => { if (!bestFit()) demoPhoto(); } }); } },")
open(p, 'w', encoding='utf-8').write(s); print('frcat ok')
