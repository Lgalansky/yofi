# Skill preview (Dec 24, user: "Coins need to fly a little higher but not over balance"): vote coins pop up first, then fall sideways and down.
#  Every step of the path is held below the balance by the coin's own radius, so it never touches it and is never cut by an edge.
# Usage: python3 build-skill/coinhigher.py in.html out.html   (preview: after signuphead.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* coinhigher */' in s: sys.exit('coinhigher already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
R("window.__coinOut = (layer, ox, oy, N, W, H, land) => {", "window.__coinOut = (layer, ox, oy, N, W, H, land, top) => { /* coinhigher */ top = (top || 0) + 6;")
R("    g.animate([\n      { transform: 'translate(0,0) scale(.3) rotate(0deg)', opacity: 0, filter: 'blur(0px)' },\n      { transform: `translate(${fx * .12}px,${fy * .12 - 14}px) scale(1.25)",
  "    const up = rnd(95, 165), at = (y, z) => Math.max(y, top + sz * z / 2 - oy); // never above the balance\n    g.animate([\n      { transform: 'translate(0,0) scale(.3) rotate(0deg)', opacity: 0, filter: 'blur(0px)' },\n      { transform: `translate(${fx * .14}px,${at(-up, 1.25)}px) scale(1.25)")
R("opacity: 1, filter: 'blur(0px)', offset: .2 },\n      { transform: `translate(${fx * .35}px,${fy * .35}px)", "opacity: 1, filter: 'blur(0px)', offset: .3 },\n      { transform: `translate(${fx * .35}px,${at(fy * .35 - up * .55, zoom * .45)}px)")
R("opacity: 1, filter: 'blur(.5px)', offset: .55 },\n      { transform: `translate(${fx}px,${fy}px) scale(${zoom})", "opacity: 1, filter: 'blur(.5px)', offset: .62 },\n      { transform: `translate(${fx}px,${at(fy, zoom)}px) scale(${zoom})")
R("window.__coinOut(layer, ox, oy, N, sr.width, sr.height, land);", "window.__coinOut(layer, ox, oy, N, sr.width, sr.height, land, parseFloat(layer.style.clipPath.slice(6)) || 0);")
R("N || 8, rr.width, rr.height);", "N || 8, rr.width, rr.height, null, top + 20);")
open(p, 'w', encoding='utf-8').write(s); print('coinhigher ok')
