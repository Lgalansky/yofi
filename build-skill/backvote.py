# Skill preview (Dec 18, user screenshot of "Milo's glow-up!" before sign-up: "Instead of enter improved photo. Back to
# voting"). In the welcome flow's Improve screen the link under "Improve again" now reads "Back to voting": it keeps
# the improved photo and returns to the Vote screen as a guest. Sign-up then comes at the next step that needs an
# account (entering a contest, cash, more touch-ups), as elsewhere in the guest flow.
# Usage: python3 build-skill/backvote.py in.html out.html   (preview: after photobank.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* backvote */' in s: sys.exit('backvote already applied')
a = "onUse: () => signPop(), onSkip: () => signPop(), skipLabel: 'Enter original for free', useLabel: 'Enter improved photo' }"
assert s.count(a) == 2, s.count(a)
s = s.replace(a, "onUse: () => { /* backvote */ try { close(); } catch (e) {} try { go('judge'); renderJudge(); $('#judge').scrollTop = 0; } catch (e) {} }, onSkip: () => signPop(), skipLabel: 'Enter original for free', useLabel: 'Back to voting' }")
open(p, 'w', encoding='utf-8').write(s); print('backvote ok')
