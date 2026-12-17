# Skill preview (Dec 17, user: "Daily free roll add a photo not working").
#  - "+ Add a photo" on the Daily Free Roll page called a function that doesn't exist, so it only closed the page.
#    It now opens the photo picker with today's category already chosen, and the new photo goes straight into
#    today's Free Roll (toast "📸 <Milo> is in today's Free Roll"), so step 1 is done.
#  - Today's category now matches the app's own photo categories (Nature, Pets, Kitchen, Travel, Home, Family);
#    the old list used retired names, so e.g. a Nature photo could never enter "Landscapes".
# Usage: python3 build-skill/frfix.py in.html out.html   (preview: after improvegap.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if 'window.__frAdd' in s: sys.exit('frfix already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)
R("const FRC = { Landscapes: ['landscape', 'sunrise', 'golden'], Pets: ['pets', 'wildlife'], Food: ['food'], Travel: ['travel', 'arch', 'city', 'street'], Night: ['night'], Style: ['style'], People: ['portrait', 'selfie'] };",
  "const FRC = { Landscapes: ['night', 'travel', 'landscape', 'sunrise', 'golden'], Pets: ['pets', 'wildlife'], Food: ['food'], Travel: ['travel', 'arch', 'city', 'street'], Night: ['night'], Style: ['style'], People: ['selfie', 'portrait'] };\n  window.__frFit = () => FRC[cat()] || [];")
R("ad.onclick = () => { closeSheet(); setTimeout(() => { try { openUpload(); } catch (e) { try { go('gallery'); } catch (e2) {} } }, 280); };",
  "ad.onclick = () => { closeSheet(); window.__frAdd = Date.now(); window.__preCat = (window.__frFit()[0]) || null; setTimeout(() => { try { pickPhoto(false); } catch (e) { try { go('studio'); } catch (e2) {} } }, 280); };")
a = "  shownGems = S.gems;\n})();\n})();"
JS = r'''
/* frfix: a photo added from the Free Roll page enters today's Free Roll */
setInterval(() => { try { const t0 = window.__frAdd; if (!t0) return; if (Date.now() - t0 > 30 * 60e3) { window.__frAdd = 0; return; }
  const fit = window.__frFit ? window.__frFit() : [], p = (S.photos || []).find(x => x.src && x.s && (x.at || 0) >= t0 && !x.card && fit.includes(x.cat)); if (!p) return;
  window.__frAdd = 0; S.frEntry = { d: new Date().toDateString(), id: p.id }; save(); setTimeout(() => { try { toast(`📸 ${alName(p)} is in today’s Free Roll`); } catch (e) {} }, 1500); } catch (e) {} }, 800);
'''
R(a, JS + a)
open(p, 'w').write(s); print('frfix ok')
