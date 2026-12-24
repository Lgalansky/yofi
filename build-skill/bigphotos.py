"""Bigger voting photos, smaller reels (Dec 25, 09:07, user: "You reduced the size of the voting photos. I prefer them bigger and the reel smaller"). Runs last, after reeltest.py.
usage: python3 bigphotos.py in.html out.html
Reel tiles 77 > 50px (62 > 42 on short phones). The photos now take all the height between the title and the reels: always full width, up to 1.45x as tall as wide, and only scaled down if there is no room at 1.1x. The reels still grow for a moment on a special win."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* bigphotos' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
R("const top = j.getBoundingClientRect().top, h = j.offsetHeight, lim = tab.getBoundingClientRect().top - 12 - (document.getElementById('rl') ? document.getElementById('rl').offsetHeight : 0);",
  "const top = j.getBoundingClientRect().top, rl = document.getElementById('rl'), lim = tab.getBoundingClientRect().top - (rl ? rl.offsetHeight + 21 : 12); /* bigphotos */ const pb = j.querySelector('button.tot-c'); if (pb && pb.offsetWidth) { const w = pb.offsetWidth, v = Math.round(Math.max(w * 1.1, Math.min(w * 1.45, lim - top))) + 'px', sh = document.getElementById('shell'); if (sh.style.getPropertyValue('--vph') !== v) sh.style.setProperty('--vph', v); } const h = pb && pb.offsetHeight || j.offsetHeight;")
R("m = b - r.top - 9 - el.offsetHeight / 2;", "m = b - r.top - 8 - el.offsetHeight / 2;")
R("b.style.top = (el.offsetTop - (sp ? 30 : 22))", "b.style.top = (el.offsetTop - (sp ? 38 : 27))")
P = 'html:is(#bpA,#bpB,#bpC,#bpD,#bpE,#bpF,#bpG,html) body:is(#bpH,#bpI,#bpJ,#bpK,#bpL,#bpM,#bpN,body)'
C = """
@ #jcard button.tot-c{width:100%!important;aspect-ratio:auto!important;height:var(--vph,calc(50vw * 1.16))!important;max-height:none!important;min-height:0!important}
@ #jcard{margin-top:-12px!important}
@ #rl{padding:5px!important;gap:4px!important;border-radius:17px!important;transform-origin:50% 100%;transition:transform .2s cubic-bezier(.3,1.6,.5,1)}
@ #rl>i{width:56px!important;height:50px!important;border-radius:12px!important} @ #rl .rl-s>img.rc{height:50px!important}
@ #rl.big{transform:translateX(-50%) scale(1.15)}
@ #rl .go .rl-s{animation-name:bpSpin!important}
@media (max-height:780px){ @ #rl{padding:4px!important} @ #rl>i{width:50px!important;height:42px!important} @ #rl .rl-s>img.rc{height:42px!important} @ #rl .go .rl-s{animation-name:bpSpinS!important} }
@keyframes bpSpin{from{transform:translateY(-200px)}to{transform:translateY(0)}}
@keyframes bpSpinS{from{transform:translateY(-168px)}to{transform:translateY(0)}}
""".replace('@media', '%m').replace('@keyframes', '%k').replace('@ ', P + ' ').replace('%m', '@media').replace('%k', '@keyframes')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* bigphotos css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('bigphotos ok')
