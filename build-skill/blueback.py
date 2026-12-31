"""Gold buttons only in the Daily Quiz (Dec 31, 13:26, Larry: "Why did you change all these button to golden?"). Runs after tileplay.py.
usage: python3 blueback.py in.html out.html
- "Make all CTA golden" (12:43) was about the quiz; goldcta.py had turned every blue button in the app gold. It now works only inside the Daily Quiz. Everywhere else is as before: blue = free, gold = coins, green = cash.
- The journey's Continue is free, so it is blue too.
- Start page: the dog and cat no longer cover "New photo" and "$100"; "Top 10 photos share it" fits the Best of Category card."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* blueback */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const look = e => { if (e.matches(SKIP))", "/* blueback */ const look = e => { if (!e.closest('#d10') || e.matches(SKIP))")
R("background:linear-gradient(#FFE79A,#F8C93E 52%,#E5A21C);box-shadow:0 0 0 3px #fff,inset 0 2px 0 rgba(255,255,255,.75),inset 0 -5px 0 rgba(170,105,0,.4),0 10px 18px -4px rgba(10,25,80,.55);color:#2A1E00;", "background:linear-gradient(#5E97FF,#2A5FDC 55%,#1D49BE);box-shadow:0 0 0 3px #fff,inset 0 2px 0 rgba(255,255,255,.55),inset 0 -5px 0 #173C9E,0 10px 18px -4px rgba(10,25,80,.55);color:#fff;text-shadow:0 2px 0 rgba(8,30,110,.45);")
R("<small>The top 10 photos share the prize.</small>", "<small>Top 10 photos share it</small>")
i = s.rindex('</body>'); s = s[:i] + '<style>/* blueback */html body #landing#landing#landing img.hh-p.pets{transform:scale(.9);transform-origin:100% 100%}</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('blueback ok')
