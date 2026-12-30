"""My games icon on Vote is the DUEL icon (Dec 30, 10:37, "Use bottom one"). Runs last, after improvepop.py.
usage: python3 duelicon.py in.html out.html   (art: doublecoins-art/duel.webp, cut from his picture, badge corner redrawn)"""
import sys, os, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* duelicon */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'doublecoins-art', 'duel.webp')
a = 'w.onclick = () => window.__myGames(); sh.appendChild(w);'; assert s.count(a) == 1
i = s.index(a); k = s.rfind('src="', 0, i); e = s.index('"', k + 5); assert e < i and s[k + 5:k + 16] == 'data:image/', s[k:k + 30]
s = s[:k + 5] + 'data:image/webp;base64,' + base64.b64encode(open(D, 'rb').read()).decode() + s[e:]
s = s.replace(a, '/* duelicon */ ' + a)
open(sys.argv[2], 'w', encoding='utf8').write(s); print('duelicon ok')
