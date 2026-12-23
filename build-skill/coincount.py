# Skill preview (Dec 23, user: "Does the coin balance animate when climbing"): it did, but it climbed twice (up, back down, up again).
#  Now it climbs once, a little with each coin, with the pill pulsing, and never drops back while coins are landing.
# Usage: python3 build-skill/coincount.py in.html out.html   (preview: after coinscentre.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* coincount */' in s: sys.exit('coincount already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
R("  const target = S.gems, start = shownGems, t0 = performance.now(), dur = animate ? 700 : 0;",
  "  const target = S.gems, start = shownGems, t0 = performance.now(), dur = animate ? 700 : 0, fly = () => (window.__gemFly || 0) > Date.now() && S.gems > start; /* coincount */ if (fly()) return; if (animate && animate !== 2 && target > start && document.querySelector('#judge .tot-c.mine')) { clearTimeout(window.__gemWait); window.__gemWait = setTimeout(() => paintGems(2), 700); return; }")
R("  const step = now => {\n    const k = dur ? Math.min(1, (now - t0) / dur) : 1;\n    const v = Math.round(start + (target - start)", "  const step = now => { if (fly()) return;\n    const k = dur ? Math.min(1, (now - t0) / dur) : 1;\n    const v = Math.round(start + (target - start)")
R("let got = 0; /* cmburst2 */ /* cmburst3 */", "let got = 0; /* cmburst2 */ /* cmburst3 */ window.__gemFly = Date.now() + 2200 + N * 45;")
R("const land = () => { got++; const v = got >= N ? S.gems : base + Math.round(n * got / N); shownGems = v;", "const land = () => { got++; const v = got >= N ? S.gems : Math.min(S.gems, Math.max(shownGems, base + Math.round(n * got / N))); shownGems = v; if (got >= N) window.__gemFly = 0;")
k = s.rindex('</body>'); s = s[:k] + '<!-- coincount -->' + s[k:]
open(p, 'w', encoding='utf-8').write(s)
