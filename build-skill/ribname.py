# ribname (Dec 19): photo names inside ribbon titles vanished ("is Gold!" instead of "Milo is Gold!") because the
# name-colouring pass put an HTML <span> inside the ribbon's SVG text. It now skips SVG.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* ribname */' in s: sys.exit('ribname already applied')
A = "const SKIP = 'button,.btn,input,textarea,.pnm,"
assert s.count(A) == 1
s = s.replace(A, "const SKIP = 'svg,button,.btn,input,textarea,.pnm,", 1)
s = s.replace('</body>', '<style>/* ribname */</style>\n</body>', 1)
open(p, 'w', encoding='utf-8').write(s); print('ribname ok')
