"""No arrow when you lose (Jan 1, 11:18, Larry: "Sophie keeps it the arrow is not relevant as we never took it"). Runs after grabback.py, last.
usage: python3 keepsit.py in.html out.html
- The losing card of wonback.py: the arrow is gone. As the card opens, "You" fades out and the rival, with the crown, moves to the middle under the photo. A draw keeps both faces, no arrow."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* keepsit */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R(".L .ar{top:434px;transform:scaleX(-1)}.L .ar path:first-of-type{fill:#9A3FE0;stroke:#5E149A}", "/* keepsit */.L .ar{display:none}.L:not(.D).open .p.me{opacity:0;transition:opacity .25s}.L:not(.D) .p.th{transition:left .5s .1s cubic-bezier(.3,1.2,.4,1)}.L:not(.D).open .p.th{left:128px}")
R("<div class=\"w${lose ? ' L' : ''}\"", "<div class=\"w${lose ? ' L' : ''}${o.draw ? ' D' : ''}\"")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('keepsit ok')
