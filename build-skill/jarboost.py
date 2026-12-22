# jarboost (Dec 22, user on a call, agreed: collecting a full Photo Bank jar turns on a voting boost; a new player's first
#  jar fills fast): every jar collect with coins in it starts 2x coins on the next 20 votes (the existing S.boostN boost,
#  shown as the "2x · N" chip on the coin balance, counting down one per vote) with a toast "2x coins on your next 20
#  votes". The jar fills in 20 minutes until the player's first collect, then in 3 hours as before (players who have
#  collected before also get one 20-minute jar). The Payday pop that opens on collect shows a gold
#  "⚡ 2x coins on your next 20 votes" pill under its subtitle; the toast only shows if no pop is open.
#  Also fixes the Payday ribbon reading "+0" (it now shows the amount collected).
import sys, re
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* jarboost */' in s: sys.exit('jarboost already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("const JAR_MS = JAR_HRS * 36e5, jarStart = () => S.jarFrom || (S.jarFrom = Date.now());",
  "const jarMs = () => ((S.jarCol || 0) < 1 ? 20 * 6e4 : JAR_HRS * 36e5) /* jarboost: first jar 20 min */, jarStart = () => S.jarFrom || (S.jarFrom = Date.now());")
n = len(re.findall(r'\bJAR_MS\b', s)); assert n == 5, n
s = re.sub(r'\bJAR_MS\b', 'jarMs()', s)
R("  const _jc = jarCollect; jarCollect = function () { S.jarFrom = Date.now(); S.jarF = 0; const r = _jc.apply(this, arguments); try { save(); } catch (e) {} return r; };",
  """  const _jc = jarCollect; jarCollect = function () { S.jarFrom = Date.now(); S.jarF = 0; const r = _jc.apply(this, arguments); try { save(); } catch (e) {} return r; };
  { const _jb = jarCollect; jarCollect = function () { /* jarboost: a collected jar starts 2x coins on the next 20 votes */ const had = (S.vgJar || 0) > 0; const r = _jb.apply(this, arguments);
    if (had) { S.jarCol = (S.jarCol || 0) + 1; S.boostN = (S.boostN > 0 ? S.boostN : 0) + 20; window.__jbJust = Date.now(); try { save(); } catch (e) {}
      setTimeout(() => { try { x2Paint(); const c = $('#x2Chip'); if (c) { c.classList.remove('bump'); void c.offsetWidth; c.classList.add('bump'); } if (!$('#coach').classList.contains('on')) toast('2× coins on your next 20 votes'); } catch (e) {} }, 2600); }
    return r; }; }""")
# the Payday pop that opens on collect says it too, under its subtitle
R("    <p class=\"jp-sub\">Earned by your photos in the last <b>${ago}</b></p>",
  "    <p class=\"jp-sub\">Earned by your photos in the last <b>${ago}</b></p>${Date.now() - (window.__jbJust || 0) < 6000 && S.boostN > 0 ? `<p class=\"jp-boost\">⚡ <b>2× coins</b> on your next ${S.boostN} votes</p>` : ''}")
# the Payday ribbon copies the title before the count-up runs, so it showed "+0": start the number at the total
R('<h2 id="jpT"><span>+<b id="jpN">0</b></span>', '<h2 id="jpT"><span>+<b id="jpN">${n}</b></span>')
R("  count($('#jpN'), n, 1100, .1, '');", "  count($('#jpN'), n, 1100, .1, '');\n  [60, 400, 1300].forEach(ms => setTimeout(() => { try { co.querySelectorAll('*').forEach(e => { if (!e.children.length && e.textContent.trim() === '+0' && !e.closest('[data-jc]')) e.textContent = '+' + n; }); } catch (e2) {} }, ms)); /* jarboost: ribbon copy */")
css = """<style>/* jarboost */
html body #coach .jpbox p.jp-boost.jp-boost{margin:8px auto 2px;padding:8px 14px;width:fit-content;border-radius:999px;background:linear-gradient(#FFE38A,#FFC93C 55%,#F2A818);color:#1A2A5A;font:800 15px/1.2 'Nunito Sans',sans-serif;box-shadow:inset 0 0 0 1.5px #E8A21A,0 4px 10px -4px rgba(160,100,0,.5)}
html body #coach .jpbox p.jp-boost b{font-weight:900}
</style>
"""
i = s.rindex('</body>'); s = s[:i] + css + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('jarboost ok')
