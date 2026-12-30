"""The first pair on opening the app (Dec 30, 13:38, Larry: "2", only pair photos from the same category). Runs last, after duelalert.py.
usage: python3 firstpair.py in.html out.html
- Pairs were already dealt inside one category, but a returning player's Vote screen was drawn before that rule loaded: the first pair on every open was mixed (Family v Garden) and the vote was judged on another pair. The screen is now drawn again once the rule is in place, so what is shown is what is judged."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* firstpair */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
a = "if (p) return p; } catch (e) {} return _sp2.apply(this, arguments); }; }"
assert s.count(a) == 1
s = s.replace(a, a + "\n  /* firstpair */ setTimeout(() => { try { if (S && S.order && !judging && document.querySelector('#judge .tot-c')) renderJudge(); } catch (e) {} }, 0);")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('firstpair ok')
