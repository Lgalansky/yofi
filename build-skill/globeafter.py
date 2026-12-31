"""New players: the globe only after signing up (Dec 31, 18:22, Larry: "[For] new player the global transition should only happen after sign up"). Runs after gallerysee.py.
usage: python3 globeafter.py in.html out.html
- "Vote for free" on the start page opens voting straight away (globefirst.py played the globe there).
- Guests, and people who skip signing up, never get the globe on its own. Once they sign up it plays: after the Free Roll page that opens on registration, or after "1 day done!" if they added a photo.
- Signed-up players are unchanged: once a day, and on every login."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* globeafter */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("/* globefirst */ if (S.fvV || !(window.__jwIntro && window.__jwIntro(start))) start(); return; }", "/* globeafter */ start(); return; }")
R("if (S.user && (S.jw !== DK() || window.__jwNow) && !window.__qDemo) {", "if (S.user && !S.user.guest && (S.jw !== DK() || window.__jwNow) && !window.__qDemo) {")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('globeafter ok')
