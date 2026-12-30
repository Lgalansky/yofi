"""The new guard dog on every shield, and a clear price on Improve (Dec 30, 23:48, Larry, screenshot of a photo in My gallery: "Why does this need 50?", "The shield is not the updated and is too small"). Runs last, after globemoment.py.
usage: python3 dogbadge.py in.html out.html
- Every blue paw shield is now the guard dog shield (art/guard-badge.webp): "22 points to a shield", the Improve screen, the badge on protected photos, the Shields row, the tip and the blocked pop. Bigger too: 46px beside the words (was 24), badges on photos about a third of their width (were a fifth). The red "!" and the blue tick on the raccoon button stay: they are alerts, too small for a picture.
- My gallery: the grey "Need 50" is gone. The button is gold and says what it does and costs, "Improve 50" and a coin. With too few coins it opens the "50 coins to go!" pop, as everywhere else. The same in the Photo Bank and Guard, where it says "Improve"."""
import sys, base64, os
s = open(sys.argv[1], encoding='utf8').read()
if '/* dogbadge */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
D = base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art/guard-badge.webp'), 'rb').read()).decode()
R("const SH = k => `<svg viewBox=\"0 0 40 46\"", "/* dogbadge */ const SH = k => k !== 'd' ? `<svg viewBox=\"0 0 40 47\" aria-hidden=\"true\"><image href=\"${window.__dogB}\" width=\"40\" height=\"47\"/></svg>` : `<svg viewBox=\"0 0 40 46\"")
R("window.__shieldSvg = (n, k) => { const r = k === 'r';", f"window.__dogB = 'data:image/webp;base64,{D}'; window.__shieldSvg = (n, k) => {{ if (!k) return `<img class=\"sc-dog\" src=\"${{window.__dogB}}\" alt=\"\" style=\"width:${{Math.round(n * .85)}}px;height:${{n}}px\">`; const r = k === 'r';")
R("to a shield⁣${window.__shieldSvg(24)}</p>", "to a shield⁣${window.__shieldSvg(46)}</p>")
R("const sz = Math.max(18, Math.min(40, Math.round(w * .22)));", "const sz = Math.max(24, Math.min(62, Math.round(w * .32)));")
R("const run = () => { if (!S || !S.user || S.user.guest) return; const g = S.gems || 0;\n    document.querySelectorAll(SEL)", "const run = () => { if (1) return; const g = S.gems || 0;\n    document.querySelectorAll(SEL)")
a = s.index("'<svg viewBox=\"0 0 40 40\" aria-hidden=\"true\"><path d=\"M16 8q2 12 13 14-11 2-13 14Q14 24 3 22q11-2 13-14z\"/>", s.index('class="gx-i${held')); b = s.index("Improve'", a) + len("Improve'")
s = s[:a] + "(c => c > 0 && v < 99 ? `Improve <b class=\"gx-c\">${c.toLocaleString('en-US')}<i class=\"gm-coin\"></i></b>` : 'Improve')((() => { try { return fixCost(p) || 0; } catch (e) { return 0; } })())" + s[b:]
P = 'html:is(#dbA,#dbB,#dbC,#dbD,#dbE,#dbF,html) body:is(#dbG,#dbH,#dbI,#dbJ,#dbK,#dbL,body) '
css = P + '.sc-dog{display:inline-block!important;vertical-align:middle;object-fit:contain;margin:-8px 0 -8px 2px;border:0!important;border-radius:0!important;box-shadow:none!important;background:none!important;filter:drop-shadow(0 2px 4px rgba(20,33,61,.35))}' + P + '#studio .gc-l.sc-l{display:flex!important;align-items:center}' + P + '#studio .mw.gx.gx .gc-card .gx-i, ' + P + '#studio .mw.gx .gx-i{gap:7px!important;width:auto!important;padding-left:15px!important;padding-right:13px!important;font-size:17px!important;white-space:nowrap}' + P + '#studio .gx-i .gx-c{display:inline-flex;align-items:center;gap:3px;font:inherit}' + P + '#studio .gx-i .gx-c .gm-coin{width:19px!important;height:19px!important;flex:none;margin:0!important}' + P + '#studio .gc-p i{transition:width .6s}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* dogbadge css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('dogbadge ok')
