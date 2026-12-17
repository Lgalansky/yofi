# Skill preview (Dec 17, user screenshot: "clean up. Remove tap to earn bar. The banner 2x voting should go below
# the coin balance").
#  - Vote screen: the pill under the photos ("Tap a photo to earn 5", then "N% picked this too") is gone. The cards
#    already show the crowd's % after a vote and the coins fly to the balance, so it repeated what's on screen.
#    (The welcome flow's own "Tap a photo to vote" pill is a different element and stays.)
#  - The 2× Voting / 2× Photos badge sits centred just below the coin balance (was on the pill's top edge).
# Usage: python3 build-skill/votetidy.py in.html out.html   (preview: after improveflow.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* votetidy */' in s: sys.exit('votetidy already applied')
CSS = """<style>/* votetidy */
html body #shell #judge .vt-pillw{display:none!important}
html body #shell#shell#shell#shell#shell > .wallet > #gemPill{position:relative!important;overflow:visible!important}
html body #shell#shell#shell#shell#shell > .wallet > #gemPill > #x2Chip,html body #shell#shell#shell#shell#shell > .wallet > #gemPill > #x2pChip{top:auto!important;bottom:-11px!important;right:auto!important;left:50%!important;transform:translateX(-50%)!important;z-index:6!important;white-space:nowrap!important}
</style>
"""
i = s.rfind('</body>'); assert i > 0
s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('votetidy ok')
