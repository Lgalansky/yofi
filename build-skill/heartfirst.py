"""Heart first, prize at the end (Dec 30, 22:32, Larry: "If you need to vote to get grab, then don't have grab first image", "Have heart"). Runs last, after jarname.py.
usage: python3 heartfirst.py in.html out.html
- While votes are needed, the Vote bar leads with the heart (art/heart-tile.webp, the one from the slot) and the mission's icon sits at the end of the progress bar as the thing you are voting for. The same before every mission and before the card pack.
- Once the mission is open, its own icon leads, as before."""
import sys, base64, os
s = open(sys.argv[1], encoding='utf8').read()
if '/* heartfirst */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
H = base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art/heart-tile.webp'), 'rb').read()).decode()
R("    const DS = {\n", f"    /* heartfirst */ const HRT = 'data:image/webp;base64,{H}';\n    const DS = {{\n")
R("""h = `<span class="mr-tl c"><img src="${last && !d.sk.length ? (window.__MCX || {}).wrap : nxK().img()}" class="dy-q${last && !d.sk.length ? ' ct' : ''}" alt=""></span><div class="mr-tx"><h3>${l < 1""", """h = `<span class="mr-tl c hf"><img src="${HRT}" class="dy-q" alt=""></span><div class="mr-tx"><h3>${l < 1""")
R("""<p>${last && !d.sk.length ? `Then a card pack and ${FIN} coins` : `Next: ${nxK().st}`}</p></div>`; }""", """<p>${last && !d.sk.length ? 'Next: your card pack' : `Next: ${nxK().st}`}</p></div><span class="hf-g"><img src="${last && !d.sk.length ? (window.__MCX || {}).wrap : nxK().img()}" class="${last && !d.sk.length ? 'ct' : ''}" alt=""></span>`; }""")
P = 'html:is(#hfA,#hfB,#hfC,#hfD,#hfE,#hfF,#hfG,#hfH,#hfI,#hfJ,html) body:is(#hfK,#hfL,#hfM,#hfN,#hfO,#hfP,#hfQ,#hfR,#hfS,body) '
css = P + '#gmV .hf-g{flex:none;display:flex;width:54px;height:62px;align-items:center;justify-content:center;margin-left:2px}' + P + '#gmV .hf-g img{display:block;width:50px;height:58px;object-fit:cover;border-radius:11px;border:2.500px solid #F2BE42;box-shadow:0 3px 7px rgba(20,33,61,.28);box-sizing:border-box;margin:0}' + P + '#gmV .hf-g img.ct{object-fit:contain;border:0;box-shadow:none}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* heartfirst css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('heartfirst ok')
