# Skill preview: a grabbed photo comes home free after 4 hours (was 24), matching "all grab timings are 4 hours".
#  The buy-back price stays 1,000 coins (user decision, Dec 22: "$1,000", "It's four"). Also fixes copy still saying 24 or 48 hours.
# Usage: python3 build-skill/grab4h.py build-skill/preview.html   (run after roadmap.py)
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
R("const RH_MS = 24 * 36e5,", "const RH_MS = 4 * 36e5,")
R("// ---- raids hold a photo for 24 hours ----", "// ---- raids hold a photo for 4 hours (grab4h.py) ----")
R("’s 24 hours are up.", "’s 4 hours are up.")
R("Photo Grab: take a rival’s photo for 48 hours", "Photo Grab: take a rival’s photo for 4 hours")
R("<b>Rivals can grab ${nm}</b> for 48 hours", "<b>Rivals can grab ${nm}</b> for 4 hours")
open(p, 'w', encoding='utf-8').write(s); print('ok')
