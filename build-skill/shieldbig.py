"""The shield is the big shape, the dog sits inside it (Dec 30, 23:52, Larry: "I need to see the shield bigger, at the moment the dog is bigger"). Runs last, after dogbadge.py.
usage: python3 shieldbig.py in.html out.html
- New drawing (art/guard-shield-make.py): a wide gold rim and clear blue field, the same dog at about 60 percent, all inside it. Swapped into the reels and the Guard tab (guard-reel), "Shield won!" (guard-shield), the Shield mission tile (shield-tile) and every badge (guard-badge).
- Bigger as well: 56px beside "22 points to a shield" (was 46), 70px on the Improve screen (was 54), 40 percent of a photo's width up to 76px as a badge."""
import sys, re, base64, os
s = open(sys.argv[1], encoding='utf8').read()
if '/* shieldbig */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
B = lambda f: base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art', f), 'rb').read()).decode()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
def X(pre, f, n=1):
    global s
    m = re.search(re.escape(pre) + r'([A-Za-z0-9+/=]+)', s); assert m, pre
    R(m.group(1), B(f), n)
X('"shield": "data:image/webp;base64,', 'guard-reel.webp', 2)
X("window.__dogB = 'data:image/webp;base64,", 'guard-badge.webp'); X('shb-b gdx"><img src="data:image/webp;base64,', 'guard-shield.webp'); X("const SHT = 'data:image/jpeg;base64,", 'shield-tile.jpg')
R("/* dogbadge */ const SH", "/* dogbadge */ /* shieldbig */ const SH")
R("to a shield⁣${window.__shieldSvg(46)}</p>", "to a shield⁣${window.__shieldSvg(56)}</p>"); R("${window.__shieldSvg(54)}", "${window.__shieldSvg(70)}")
R("const sz = Math.max(24, Math.min(62, Math.round(w * .32)));", "const sz = Math.max(28, Math.min(76, Math.round(w * .4)));")
P = 'html:is(#sbA,#sbB,#sbC,#sbD,#sbE,#sbF,#sbG,#sbH,#sbI,#sbJ,html) body:is(#sbK,#sbL,#sbM,#sbN,#sbO,#sbP,#sbQ,#sbR,#sbS,body) '
css = P + '#coach .shx-big.gdx{width:122px!important;height:148px!important;top:-34px!important;right:-40px!important}' + P + '#studio .gc-l.sc-l{margin-top:7px!important}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* shieldbig css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('shieldbig ok')
