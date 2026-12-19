# catpick (Dec 20, user: "Not sure about upload any photo CTA. I do like select a category to compete in"):
#  the home loses "Or choose any photo", "Get your first photo scored free" and "Tap a category to open your photos";
#  the subline reads "Select a category to compete in." (today's Free Roll stays on its tile's ribbon).
#  The bottom "Choose your photo" button becomes "Pick a category", which scrolls back up to the grid.
import sys, re
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* catpick */' in s: sys.exit('catpick already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
a = s.index('        <p class="ca-tap">Tap a category to open your photos</p>')
b = s.index('<p class="ca-free">Get your first photo scored free.</p>', a); b = s.index('\n', b)
s = s[:a] + '        <!-- catpick: no any-photo button -->' + s[b:]
m = re.search(r'<div class="cs-end"><h2>Your next favourite photo is already on your phone\.</h2><button class="btn block ca-any" onclick="window\.__preCat=null;yWL\(\)">.*?</button><p>Your first photo score is free\.</p></div>', s)
assert m
s = s[:m.start()] + '<div class="cs-end"><h2>Your next favourite photo is already on your phone.</h2><button class="btn block" onclick="document.querySelector(\'#landing .ca-grid\').scrollIntoView({behavior:\'smooth\',block:\'center\'})">Pick a category</button></div>' + s[m.end():]
R("if (sub) sub.dataset.frt = 1; if (sub) sub.innerHTML = 'Today’s <b>$100 Free Roll</b> is <b>' + String(nm || c).replace(/[›<>&]/g, '').trim() + '</b>. Add a photo to enter.';",
  "if (sub) sub.dataset.frt = 1; if (sub) sub.textContent = 'Select a category to compete in.'; /* catpick */")
open(p, 'w', encoding='utf-8').write(s); print('catpick ok')
