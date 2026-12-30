"""The reason to improve, at every level (Dec 30, 18:48, Larry, on the Improve screen: "Why am I improving"). Runs last, after grabcoins.py.
usage: python3 whyimprove.py in.html out.html
- shieldcoin.py only showed the shield panel from level 2. Now it always shows under 80. Before rivals can grab (level 1) it says what the shield does; from level 2 it adds what a grab can take now.
- The Gallery card says "N points to a shield" at every level too.
- A photo with no name of its own reads "your photo", not "My photo". A score of 70 or more gets the gold medal on the left. One space in "Hold to compare"."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* whyimprove */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert '/* grabcoins */' in s
Z = '\u2063'
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("if (!c || !window.__grabOn()) return; const p = window.__scP();", "if (!c) return; /* whyimprove */ const p = window.__scP();")
R("${v < 80 && window.__grabOn() ? `<p class=\"gc-l sc-l\">", "${v < 80 ? `<p class=\"gc-l sc-l\">")
R("t: window.__hitTxt(),", "on: window.__grabOn(), t: window.__hitTxt(),")
R("[c.dataset.imk, p.t, p.sh]", "[c.dataset.imk, p.t, p.sh, p.on]")
R("const nm = p.nm, E =", "const nm = /^my photo$/i.test(p.nm) ? 'your photo' : p.nm, E =")
R(": `Right now a grab can take<br><em>${p.t}</em>`", ": p.on ? `Right now a grab can take<br><em>${p.t}</em>` : 'Then no rival can grab it<br>or take your coins.'")
R("${MED('s', cur.textContent)}", "${MED(+cur.textContent >= 70 ? 'g' : 's', cur.textContent)}")
R('<span class="pf-l">Hold to </span>', '<span class="pf-l">Hold to</span>', s.count('<span class="pf-l">Hold to </span>'))
R("const t = 'Improve ' + nm, rib =", "const t = 'Improve ' + (/^my photo$/i.test(nm) ? 'your photo' : nm), rib =")
R("if (!p || p.v >= 80) return;", "if (!p || p.v >= 80 || +(c.querySelector('.im3-goal .im3-md b') || {}).textContent !== p.v) return;")
R(": `Protect ${N} at 80`}</b>", ": /^your photo$/.test(nm) ? 'Protect it at 80' : `Protect ${N} at 80`}</b>")
i = s.rfind('</body>'); s = s[:i] + '<style>/* whyimprove css */html:is(#scA,#scB,#scC,#scD,#scE,#scF,#scG,#scH,#scI,html) body:is(#scJ,#scK,#scL,#scM,#scN,#scO,#scP,#scQ,#scR,body) .im3.sti .imk-row .imk-m.g:first-child{transform:scale(.86)}</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('whyimprove ok')
