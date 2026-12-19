# tilehide (Dec 19, user: "Pairs tile came up but disappeared"): a closed duel sheet keeps its .dx content in #sheet,
# which hid every special tile after any duel had been opened. Only an open sheet hides the tile now.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* tilehide */' in s: sys.exit('tilehide already applied')
A = "'#pp, .rv-fun, .dx, .pp-game,"
assert s.count(A) == 1
s = s.replace(A, "'#pp, .rv-fun, #sheet.on .dx, .pp-game,")
k = s.rfind('</body>'); s = s[:k] + '<style>/* tilehide */</style>\n' + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('tilehide ok')
