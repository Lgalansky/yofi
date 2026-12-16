# Skill preview: gallery card wording from the user's edited screenshot (Dec 16).
#  - The card under a gallery's photos now reads "Complete Level N" with "Get 4 photos to 70+ each to unlock
#    <next gallery>." (or "...to complete <gallery>." on the last open one). Button unchanged
#    ("+ Add photo", or "↑ Improve <photo>" when all four spots are filled).
# Usage: python3 build-skill/wording.py in.html out.html   (preview: after swapbars.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if 'Complete Level ${' in s: sys.exit('wording already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
R("<h3>${left === 1 ? 'One photo' : `${left} photos`} to go!</h3><p>Reach 70 to ${goal}.</p>",
  "<h3>Complete Level ${r.i + 1}</h3><p>Get 4 photos to 70+ each to ${r.opens ? `complete ${r.g.nm}` : `unlock ${nx ? nx.nm : ''}`}.</p>")
R("<h3>${left === 1 ? 'One photo' : `${left} photos`} to go!</h3><p>Get ${esc(alName(low))} to 70 to ${goal}.</p>",
  "<h3>Complete Level ${r.i + 1}</h3><p>Get 4 photos to 70+ each to ${r.opens ? `complete ${r.g.nm}` : `unlock ${nx ? nx.nm : ''}`}.</p>")
open(p, 'w').write(s); print('wording ok')
