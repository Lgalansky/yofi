"""Start page: themes are not tied to days (Dec 24, 19:35, user: "Start page we not locking days to theme"). Runs last, after freetop.py.
usage: python3 nodays.py in.html out.html
Only today's Free Roll has a set theme. The six tiles are inspiration, same words as the Add a photo page."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* nodays */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
R('<h2 class="hh-u">Coming up</h2>', '<h2 class="hh-u">Need inspiration?</h2>')
R('<img src="${window.__hhDay[T[q]]}" alt=""><u>${D[q]}</u><span>${T[q]}</span></button>`; }).join(\'\') + \'</div>\'; /* startrow */', '<img src="${window.__hhDay[T[q]]}" alt=""><span>${T[q]}</span></button>`; }).join(\'\') + \'</div>\'; /* startrow */ /* nodays */')
# clean pictures (the old ones had the day label cut out of the corner), same as on the Add a photo page
import os, re, json, base64
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'home-assets', 'add'); art = {f[:-5].capitalize(): 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(D, f), 'rb').read()).decode() for f in os.listdir(D)}
m = re.search(r'window\.__hhDay\s*=\s*(\{[^}]*\})', s); s = s[:m.start(1)] + json.dumps(art) + s[m.end(1):]
# the photo step no longer names a day for a theme
R("dayL = () => P.th && P.th !== window.__fwToday() ? `The $100 ${P.th} Free Roll is on ${window.__fwDay(P.th)}.` : '';", "dayL = () => '';")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nodays ok')
