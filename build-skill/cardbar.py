"""My Duel Cards shows only the cards you have won, and how close the next one is (Dec 28, 12:02, Larry: "The duel cards should only show cards you have earned. The fact that you can buy cards for coins is only shown on duel screens"). Runs last, after bestof.py.
usage: python3 cardbar.py in.html out.html
- No 250 coin buttons and no coin balance here. A card you hold none of is not shown. No cards at all: one line and "Keep voting".
- The purple potion panel from the accuracy pop sits under the cards.
- Buying stays on the duel screens, where a bought card is used straight away."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* cardbar */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
R("const api = window.__mt = { pot,", "const api = window.__mt = { pot, panel: () => pPanel(hist().reduce((a, b) => a + (b ? 1 : 0), 0)),")
R("open = (window.__mrOpen ? window.__mrOpen() : 0) >= 1, go = open, d = document.createElement('div'); d.id = 'wpn';", "/* cardbar */ open = (window.__mrOpen ? window.__mrOpen() : 0) >= 1, own = ['psn', 'rev'].filter(k => b[k] > 0), go = open && own.length > 0, d = document.createElement('div'); d.id = 'wpn';")
R("""<p>${t}</p><button type="button" class="bcb" data-buy1="${k}" aria-label="Buy ${D.NM[k]} for ${D.PRICE} coins">${D.CO()}${D.PRICE}</button></div>`;""", "<p>${t}</p></div>`;")
R("""<p class="mt bcy">You have ${D.CO()}<b>${Math.floor(S.gems || 0).toLocaleString('en-US')}</b></p><div class="mg">${c('psn', 'Rival loses 3 votes,<br>2 points or 2 turns.')}${c('rev', 'Send <b>Poison</b> back to your rival.')}</div>""",
  """${own.length ? `<div class="mg n${own.length}">${own.map(k => c(k, k === 'psn' ? 'Rival loses 3 votes,<br>2 points or 2 turns.' : 'Send <b>Poison</b> back to your rival.')).join('')}</div>` : '<p class="cb0">No cards yet. Vote well to win one.</p>'}<div class="wpt">${window.__mt.panel()}</div>""")
i = s.index("  d.querySelectorAll('[data-buy1]').forEach("); j = s.index("  const x = () => d.remove(); d.onclick = e => { if (e.target === d) x(); }; d.querySelector('.mx')", i)
s = s[:i] + s[j:]
P = 'html:is(#mtA1,#mtB1,#mtC1,#mtD1,#mtI1,#mtJ1,#mtM1,#mtO1,#mtQ1,#mtS1,html) body:is(#mtE1,#mtF1,#mtG1,#mtH1,#mtK1,#mtL1,#mtN1,#mtR1,#mtT1,body) #wpn '
css = '\n'.join(P + r for r in ['.mg.n1{display:flex!important;justify-content:center!important}', '.mg.n1 .mc{flex:0 0 58%!important}', '.mg{margin-top:20px!important}', '.cb0{margin:14px 0 18px;text-align:center;font:800 18px/1.3 "Nunito Sans",sans-serif;color:#0B1550}', '.wpt{margin:16px 0 0}',
  '.wpt .mk{display:flex;align-items:center;gap:12px;padding:9px 13px;border-radius:17px;background:#F3EAFF;box-shadow:inset 0 0 0 1.5px #B995EE;text-align:left}', '.wpt .mk img{flex:none;width:46px;height:61px;object-fit:contain;margin:0;border-radius:0;box-shadow:none}', '.wpt .mk span{flex:1;min-width:0;display:grid;gap:6px}',
  '.wpt .mk b{display:block;font:900 18px/1.1 "Nunito Sans",sans-serif;color:#0B1550}', '.wpt .mk small{display:block;font:700 14.5px/1.15 "Nunito Sans",sans-serif;color:#1B2A62;white-space:nowrap}', '.wpt .pb{display:block;height:13px;border-radius:9px;background:#DCCBF4;overflow:hidden;font-size:0}', '.wpt .pb u{display:block;height:13px;border-radius:9px;background:linear-gradient(#A56BEE,#7A3FD0);text-decoration:none}'])
i = s.rfind('</body>'); s = s[:i] + '<style>/* cardbar css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('cardbar ok')
