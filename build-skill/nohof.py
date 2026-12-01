# Skill preview: remove the Hall of Fame (user request: "remove wall of fame accessible via Yofi logo").
#  The Yofi logo in the top bar no longer opens it (the logo is just the logo now), and the "🏆 Hall of Fame" button
#  in the profile menu is gone too.
# Usage: python3 build-skill/nohof.py in.html out.html  (run after login.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("$('#shell .top .wm').style.cursor = 'pointer'; $('#shell .top .wm').onclick = () => { if (S.user) openGallery(); };", "")
R('<button class="btn quiet block" id="mG">🏆 Hall of Fame</button>', '')
s = s.replace("$('#mG').onclick", "($('#mG') || {}).onclick")
open(p, 'w').write(s); print('nohof ok')
