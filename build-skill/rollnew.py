"""The Daily Free Roll takes a new photo (Dec 31, 09:38, Larry: "make the free roll use a new photo", after "Every day needs a new photo to be added. In missions."). Runs after starroll.py.
usage: python3 rollnew.py in.html out.html
- Replaces "best photo" from rollany.py: only a photo added in the last 24 hours that has not played can enter. No new photo yet: the page and the mission ask for one, and it goes straight in.
- The mission is only done by entering (any added photo used to tick it) and says "You're in for $100!".
- Any category still counts, and the stars rule from starroll.py is unchanged."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* rollnew */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
R("/* rollany */ const ANY = [];", "/* rollany */ /* rollnew */ window.__frNew = p => (p.at || 0) > Date.now() - 864e5; window.__frReady = () => (S.photos || []).some(p => p.src && p.s && !p.card && !p.heldBy && window.__frNew(p) && !tnUsed('fr', p)); const ANY = [];")
R("mine = (S.photos || []).filter(p => p.src && p.s && !p.card && !p.heldBy && !tnUsed('fr', p)).sort((a, b) => b.s.total - a.s.total).slice(0, 8);", "mine = (S.photos || []).filter(p => p.src && p.s && !p.card && !p.heldBy && window.__frNew(p) && !tnUsed('fr', p)).sort((a, b) => b.s.total - a.s.total).slice(0, 8);")
R("filter(p => p.src && p.s && !p.heldBy && fit.includes(p.cat) && !tnUsed('fr', p))", "filter(p => p.src && p.s && !p.card && !p.heldBy && window.__frNew(p) && !tnUsed('fr', p))")
# page
R("${inn ? 'Your photo is in!' : window.__frUsedUp && window.__frUsedUp() && !ent.querySelector('.frp-th') ? 'Enter a new photo' : 'Enter your best photo'}", "${inn ? 'Your photo is in!' : ent.querySelector('.frp-th') ? 'Enter your new photo' : 'Add a new photo'}")
R("<i>+</i>Add a new photo'", "<i>+</i>Use a different photo'")
R("!th ? `Add a ${window.__frUsedUp && window.__frUsedUp() ? 'new ' : ''}photo` : 'Enter free'", "!th ? 'Choose a photo' : 'Enter free'")
R("<i>📷</i>Enter your best photo, free. Each photo gets one go", "<i>📷</i>Add a new photo every day. It’s free to enter")
R("Enter your best photo, free. Each photo gets one go. Your photo only", "Add a new photo every day, free. Your photo only")
# Games row, start of the day pop, add a photo pop
R("· Best photo'", "· New photo'", 2)
R("'Your best photo · top 3 win'", "'Add a new photo · top 3 win'")
R(": 'Your best photo'}</b>", ": 'A new photo'}</b>")
# mission
R("b: 'Enter free', v: m => mine().length > (m.p0 || 0) || frIn(),", "b: 'Add photo', v: m => frIn(),")
R("if (x === 'roll' && (frIn() || newToday()))", "if (x === 'roll' && frIn())")
R('<b class="mr-un">Enter your best photo</b>Winners ', '<b class="mr-un">${window.__frReady() ? \'Enter your new photo\' : \'Add a new photo\'}</b>Winners ')
R("cta: 'Enter free', onCta: () => setTimeout(() => window.__frPage(), 260), later: ''", "cta: window.__frReady() ? 'Enter free' : 'Choose a photo', onCta: () => { const y = window.__frReady(); setTimeout(() => y ? window.__frPage() : window.__frRoll(), 260); }, later: ''")
R("okCard('Photo added!', '+50 coins', 1900); else toast('Photo added · +50 coins')", "okCard('You’re in for $100!', '+50 coins', 1900); else toast('You’re in for $100! +50 coins')")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('rollnew ok')
