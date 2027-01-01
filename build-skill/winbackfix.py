# winbackfix (Jan 1 2027, 18:29, Larry: "Test day 2. Win lake back CTA from pop and nothing loaded"). Runs after rivalpage.py.
#  - The globe's cream cover (#jwVeil, noglimpse.py) stayed over the win-back page for 4+ seconds. It now only ever covers the vote screen;
#    the globe still plays when the player goes back to voting.
#  - A quick tap on "Win Lake back" counts after 0.3 s (was 0.5 s). A photo that is already home says so and opens the gallery (was: nothing).
#  - The coin total is right on the page that opens (it kept the old number when the flying coins were cut short).
#  Usage: python3 winbackfix.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("      if (v) { if (vShown('#dp')) vD = 1;", "      if (v && !g && S.jw !== DK() && pn.dataset.at !== 'judge') { /* winbackfix */ veil(0); return; }\n      if (v) { if (vShown('#dp')) vD = 1;")
R("if (Date.now() - T0 > 500) go();", "if (Date.now() - T0 > 300) go();")
R("window.__bbBuy = (id, direct, ask) => { const p = (S.photos || []).find(x => x.id === id && x.heldBy); if (!p) return;", "window.__bbBuy = (id, direct, ask) => { [0, 400, 1500].forEach(t => setTimeout(() => { try { paintGems(); } catch (e) {} }, t)); const p = (S.photos || []).find(x => x.id === id && x.heldBy); if (!p) { const q = (S.photos || []).find(x => x.id === id); if (q) toast(`${alName(q)} is already home`); document.querySelector('#segStudio').click(); return; }")
# 23:50: the coin total also stayed old when the pop was closed with the X; now it catches up once no coins are flying
R("window.__bbBuy = (id, direct, ask) =>", "setInterval(() => { try { const e = document.getElementById('gemPill'); if (!e || !S || document.querySelector('.gemfx, #dp')) return; const n = +(e.textContent.match(/[\\d,]+/g) || ['']).pop().replace(/,/g, ''), w = Math.floor(S.gems || 0); if (n !== w && window.__gpL === n + '/' + w) paintGems(); window.__gpL = n + '/' + w; } catch (e) {} }, 900); window.__bbBuy = (id, direct, ask) =>")
# 18:51, Larry: with no other photo to play, the button says what comes next on a second line (the style of the "Continue" button)
R("btn.textContent = free ? `Win ${sn(nm) || 'it'} back` : 'Keep voting';", "btn.textContent = free ? `Win ${sn(nm) || 'it'} back` : 'Keep voting'; if (free && !(S.photos || []).some(p => p.s && !p.card && !p.heldBy)) { btn.classList.add('two'); btn.insertAdjacentHTML('beforeend', '<small>Add a photo first</small>'); }")
k = s.rindex('</body>'); s = s[:k] + '<style>html body #shell #dp#dp#dp .cbk-b.two{display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:2px;padding-top:7px!important;padding-bottom:3px!important;font-size:25px!important;line-height:1!important}html body #shell #dp#dp#dp .cbk-b.two::before{height:7px!important;opacity:.6}html body #shell #dp#dp#dp .cbk-b.two small{display:block;font:900 15px/1.1 "Nunito Sans",sans-serif!important;color:#fff;letter-spacing:0}</style>' + s[k:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('winbackfix ok')
