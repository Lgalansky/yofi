"""The duel icon on Vote opens My games (Dec 29, 12:34 "Maybe that icon should be my games ??", 12:39 "Yes" to the picture). Runs last, after widephoto.py.
usage: python3 mygames.py in.html out.html
- Icon: the Photo Duel picture. A red number = things that need the player: challenges waiting + results ready. It shows once duels are open, or there is a card, a challenge or a game on.
- My games (same page from Vote and from Games): Challenges waiting, Playing now, My Duel Cards. Tapping a card opens the Duel Cards pop (dial, what each does, Play a duel).
- The number on the Games page button counts the same things (it also counted games still being voted on).
- Challenges are now loaded even if Games hasn't been opened yet."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* mygames */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# the icon
R("window.__spPay = (kind, n) => {", "window.__chlImg = CHL_IMG; window.__spPay = (kind, n) => {")
R("const on = ok && S.user && S.dcF; if (!on) { if (w)", "/* mygames */ const wq = window.__wait, nd = ((S.pp || {}).inbox || []).length + (wq ? wq.Q().filter(e => wq.state(e) === 'ready').length : 0), on = ok && S.user && (S.dcF || nd || (wq && wq.Q().length) || (window.__mrOpen && window.__mrOpen() >= 1)); if (!on) { if (w)")
R("""w.innerHTML = `<img class="b" src="${window.__DC.IM.rev}" alt=""><img class="a" src="${window.__DC.IM.psn}" alt=""><i></i>`; w.onclick = () => window.__wpn(); sh.appendChild(w); } const b = window.__DC.bag(), n = String((b.psn || 0) + (b.rev || 0));""",
  """w.innerHTML = `<img class="d" src="${window.__chlImg || window.__DC.IM.psn}" alt=""><i></i>`; w.onclick = () => window.__myGames(); sh.appendChild(w); } const n = String(nd);""")
R("w.setAttribute('aria-label', `My Duel Cards, ${n}`);", "w.setAttribute('aria-label', nd ? `My games, ${n} waiting` : 'My games');")
# challenges without opening Games first
R("  function mount() { const g = document.getElementById('gallery'); if (!g || !S.user) return; let sec = document.getElementById('ppSec');", "  window.__ppMount = () => { try { mount(); } catch (e) {} };\n  function mount() { const g = document.getElementById('gallery'); if (!g || !S.user) return; let sec = document.getElementById('ppSec');")
# the page
i = s.index("  function mySheet() { const D = read(), L = D.inv, W = WAIT.Q().length;"); j = s.index("    WAIT.bindW(b);\n    b.querySelectorAll('[data-acc]')", i)
s = s[:i] + r"""  window.__myGames = () => mySheet();
  function mySheet() { if (window.__ppMount) window.__ppMount(); const D = read(), L = D.inv, W = WAIT.Q().length, dc = window.__DC, bag = dc ? dc.bag() : {}, own = ['psn', 'rev'].filter(k => bag[k] > 0);
    const b = page('My games', (L.length ? sec(`Challenges waiting <em>${L.length}</em>`) + L.map(x => `<div class="gx-ch">${x.img ? `<img src="${x.img}" alt="">` : '<span class="gx-av">?</span>'}<span class="gx-ct"><b><span class="gx-pl">${esc(x.who)}</span> challenged you</b><small>${x.game}${x.left ? ' · ' + esc(x.left) : ''}</small><button class="gx-play" data-acc="${x.id}">${esc(x.price)}</button></span><button class="gx-x" data-dec="${x.dec}" aria-label="Decline">✕</button></div>`).join('') : '')
      + (W ? sec(`Playing now <em>${W}</em>`) : '') + `<div id="wgs">${WAIT.rows()}</div>`
      + (L.length || W ? '' : `<div class="gx-empty"><b>No games waiting</b><small>Challenges and cash duels wait for you here.</small><button class="gx-nav" data-fr>Challenge a friend</button></div>`)
      + (S.dcF ? sec('My Duel Cards') + (own.length ? `<div class="mgc n${own.length}">${own.map(k => `<button type="button" data-mgc><span><img src="${dc.IM[k]}" alt="${dc.NM[k]}"><u>×${bag[k]}</u></span><b>${k === 'psn' ? 'Rival loses 3 votes' : 'Send Poison back'}</b></button>`).join('')}</div>` : '<button type="button" class="mgc0" data-mgc>No cards yet. See how to win one ›</button>') : ''));
    b.querySelectorAll('[data-mgc]').forEach(x => x.onclick = () => { window.__wpn(); const g = document.querySelector('#wpn .mb'); if (g) g.addEventListener('click', () => closeSheet(), true); }); /* its button leaves this page */
""" + s[j:]
R("const t = n + (LAST.inv || []).length, i = b.querySelector('i');", "const t = Q().filter(e => state(e) === 'ready').length + ((S.pp || {}).inbox || []).length, i = b.querySelector('i');")
R("function html() { const D = read(), jp = D.jp, n = D.inv.length;", "function html() { const D = read(), jp = D.jp, n = D.inv.length + WAIT.Q().filter(e => WAIT.state(e) === 'ready').length;")
css = r"""
@ #vWpn .d{left:0!important;right:auto!important;top:0!important;width:100%!important;height:100%!important;max-width:none!important;object-fit:cover!important;border-radius:12px!important;transform:none!important;filter:none!important}
@ #vWpn>i:not([hidden]){background:#E5383B!important;color:#fff!important}
@ .mgc{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:16px 0 0} @ .mgc.n1{grid-template-columns:1fr} @ .mgc button{display:flex;align-items:center;gap:12px;padding:10px 12px;border:2px solid #EBC764;border-radius:20px;background:#FFFDF6;text-align:left;cursor:pointer;color:#14213D;font:900 16px/1.2 "Nunito Sans",sans-serif} @ .mgc span{position:relative;flex:none} @ .mgc img{display:block;width:62px;height:auto} @ .mgc u{position:absolute;right:-9px;top:-9px;min-width:26px;height:26px;box-sizing:border-box;padding:0 4px;border-radius:13px;background:#FFC928;box-shadow:0 0 0 2px #fff;font:900 14px/26px "Nunito Sans",sans-serif;text-align:center;text-decoration:none;color:#0B1550}
@ .mgc0{display:block;width:100%;min-height:48px;margin:6px 0 0;padding:10px;border:2px dashed #EBC764;border-radius:18px;background:none;font:800 16px/1.25 "Nunito Sans",sans-serif;color:#2D4E86;cursor:pointer}
"""
P = 'html:is(#mgA,#mgB,#mgC,#mgD,#mgE,#mgF,html) body:is(#mgG,#mgH,#mgI,#mgJ,#mgK,#mgL,body) '
i = s.rfind('</body>'); s = s[:i] + '<style>/* mygames css */' + css.replace('@ ', P) + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('mygames ok')
