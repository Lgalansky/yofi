"""Three fixes from Larry's phone (Dec 27, 00:50). Runs last, after bankpanel.py.
usage: python3 cardslink.py in.html out.html
- "Why is photo bank messages flashing": the line under the photos was rewritten after each vote and corrected up to 0.2 s later. It is now corrected before the screen draws.
- "We need some link to dual weapons as it does reveal on this collection pack": a Duel Cards tile beside the pack bar on the Cards page. After a pack with a Duel Card it glows and says New.
- His phone has 35px less room (home bar), so the pack bar and the Photo Bank panel ran under the menu. Sizes now follow the real menu position (--vh1)."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* cardslink */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# 1. no flash
R("setInterval(deco, 200);", """/* cardslink */ { let run = 0; const ob = new MutationObserver(() => { if (run) return; const el = document.getElementById('eaCard'); if (!el) return; const x = el.querySelector('.bjx'); if (x && x.dataset.ck && x.dataset.ck === x.dataset.k && (el.classList.contains('bj-on') || el.classList.contains('bj-won'))) return; run = 1; try { deco(); deco(); } catch (e) {} ob.takeRecords(); run = 0; }); const jd = document.getElementById('judge'); if (jd) ob.observe(jd, { childList: true, subtree: true }); } setInterval(deco, 200);""")
# 2. the tile
R("const more = 9 - n, cta = (at, h, sm, cls = '') => `<button class=\"al-cta mkb", "const more = 9 - n, dcN = (() => { const b = window.__DC.bag(); return (b.psn || 0) + (b.rev || 0); })(), dct = S.dcF ? `<button type=\"button\" class=\"dkt${window.__dkNew ? ' nw' : ''}\" data-dk aria-label=\"My Duel Cards, ${dcN}\"><span><img class=\"b\" src=\"${window.__DC.IM.rev}\" alt=\"\"><img class=\"a\" src=\"${window.__DC.IM.psn}\" alt=\"\"></span><b>Duel Cards</b>${window.__dkNew ? '<i class=\"n\">New</i>' : dcN ? `<i>${dcN}</i>` : ''}</button>` : '', cta = (at, h, sm, cls = '') => `<button class=\"al-cta mkb")
R("      ${done ? (a.claimed ? `<p class=\"mk-won\">", "      <div class=\"dkr${dct ? '' : ' one'}\">${done ? (a.claimed ? `<p class=\"mk-won\">")
R("`In your ${q.at} voting mission`); })()}`; };", "`In your ${q.at} voting mission`); })()}${dct}</div>`; };")
R("if (sw) sw.onclick = swapGo;", "if (sw) sw.onclick = swapGo; const dk = g.querySelector('[data-dk]'); if (dk) dk.onclick = () => { window.__dkNew = 0; dk.classList.remove('nw'); const t = dk.querySelector('i.n'); if (t) t.remove(); window.__wpn(); };")
R("see = () => { NW = res.filter(r => r[1] === 'New').map(r => r[0]);", "see = () => { if (dk) { window.__dkNew = 1; setTimeout(() => { if (window.__dkNew) { window.__dkNew = 0; document.querySelectorAll('.dkt.nw').forEach(t => { t.classList.remove('nw'); const i = t.querySelector('i.n'); if (i) i.remove(); }); } }, 12000); } NW = res.filter(r => r[1] === 'New').map(r => r[0]);")
# "Keep voting" on the Duel Cards pop goes to voting from any page
R("window.__toDuel('h2h'); } }; document.getElementById('shell').appendChild(d); };", "window.__toDuel('h2h'); } else if (document.getElementById('panes').dataset.at !== 'judge') go('judge'); }; if (l) l.onclick = () => { x(); if (document.getElementById('panes').dataset.at !== 'judge') go('judge'); }; document.getElementById('shell').appendChild(d); };")
# 3. real height
for a, b in (("calc((100vh - 500px)/3)", "calc((var(--vh1,100vh) - 500px)/3)"), ("calc(100vh - 470px)", "calc(var(--vh1,100vh) - 470px)"), ("calc((100vh - 460px)/4)", "calc((var(--vh1,100vh) - 460px)/4)"), ("calc(100vh - 152px)", "calc(var(--vh1,100vh) - 152px)")): R(a, b)
JS = r'''<script>/* cardslink height */(() => { let v = ''; const f = () => { const n = [...document.querySelectorAll('nav')].find(x => x.getClientRects().length); if (!n) return; const t = Math.round(n.getBoundingClientRect().top - document.getElementById('shell').getBoundingClientRect().top + 82) + 'px'; if (t !== v && parseInt(t) > 300) { v = t; document.documentElement.style.setProperty('--vh1', t); } }; f(); setInterval(f, 700); addEventListener('resize', () => setTimeout(f, 60)); })();</script>
'''
css = r'''
@ .mk .al-grid.bgc .al-c.mkc{position:relative!important} @ .mk .al-grid.bgc .al-c.mkc img{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;max-width:none!important;object-fit:contain!important}
@ .dkr{display:grid;grid-template-columns:minmax(0,1fr) 78px;gap:9px;align-items:stretch;margin:13px 0 4px} @ .dkr.one{grid-template-columns:1fr} @ .dkr>.al-cta.mkb,@ .dkr>.mk-won{margin:0!important}
@ .dkr:not(.one)>.al-cta.mkb{padding:0 26px 0 8px!important;gap:4px!important} @ .dkr:not(.one)>.al-cta.mkb .al-pk{width:52px!important;height:66px!important} @ .dkr:not(.one)>.al-cta.mkb b{font-size:17.5px!important;letter-spacing:-.02em} @ .dkr:not(.one)>.al-cta.mkb small{font-size:12.8px!important;letter-spacing:-.01em} @ .dkr:not(.one) .mk-ch{right:14px;width:10px;height:10px;border-width:4px 4px 0 0} @ .dkr:not(.one)>.mk-won{padding:0 11px 0 6px;gap:5px} @ .dkr:not(.one)>.mk-won img{width:62px} @ .dkr:not(.one)>.mk-won b{font-size:19px}
@ .dkt{position:relative;box-sizing:border-box;height:70px;padding:0;border:0;border-radius:22px;background:linear-gradient(#FFFBEF,#FBE9C2);box-shadow:inset 0 0 0 2.5px #E9AF2C,0 5px 0 #A9740F,0 10px 16px -6px rgba(30,0,80,.5);cursor:pointer} @ .dkt span{position:absolute;left:0;right:0;top:3px;height:46px} @ .dkt img{position:absolute;height:44px;width:auto;top:2px} @ .dkt .a{left:15px;transform:rotate(-7deg)} @ .dkt .b{left:31px;transform:rotate(10deg)} @ .dkt b{position:absolute;left:0;right:0;bottom:6px;text-align:center;font:900 12.5px/1 "Nunito Sans",sans-serif;letter-spacing:-.02em;color:#0B1A4B;white-space:nowrap}
@ .dkt>i{position:absolute;right:-5px;top:-9px;z-index:3;min-width:25px;height:25px;padding:0 6px;box-sizing:border-box;display:grid;place-items:center;border-radius:13px;background:linear-gradient(#FFE24A,#FFC41F);box-shadow:0 0 0 2px #fff,0 2px 4px rgba(40,0,80,.4);font:900 14px/1 "Nunito Sans",sans-serif;font-style:normal;color:#0B1A4B} @ .dkt>i.n{background:linear-gradient(#3C64E8,#1B3CB8);color:#fff} @ .dkt.nw{animation:dkG .7s ease-in-out infinite alternate} @ .dkt:active{transform:translateY(3px)}
%k dkG{from{box-shadow:inset 0 0 0 2.5px #E9AF2C,0 5px 0 #A9740F,0 0 0 0 #FFE27A}to{box-shadow:inset 0 0 0 2.5px #E9AF2C,0 5px 0 #A9740F,0 0 20px 8px #FFD23F}}
%m (max-width:400px){ @ .dkr{grid-template-columns:minmax(0,1fr) 72px;gap:8px} @ .dkr:not(.one)>.al-cta.mkb .al-pk{width:44px!important;height:57px!important} @ .dkr:not(.one)>.al-cta.mkb b{font-size:16px!important} @ .dkr:not(.one)>.al-cta.mkb small{font-size:11.8px!important} @ .dkr:not(.one)>.al-cta.mkb{padding-right:22px!important} @ .dkr:not(.one) .mk-ch{right:11px} @ .dkt .a{left:12px} @ .dkt .b{left:28px} @ .dkt b{font-size:12px} @ .dkr:not(.one)>.mk-won b{font-size:17px} @ .dkr:not(.one)>.mk-won img{width:52px} }
%m (prefers-reduced-motion:reduce){ @ .dkt.nw{animation:none} }
'''
P = 'html:is(#dkA,#dkB,#dkC,#dkD,#dkI,#dkJ,#dkM,html) body:is(#dkE,#dkF,#dkG,#dkH,#dkK,#dkL,#dkN,body) '
css = css.replace('%k', '@keyframes').replace('%m', '@media').replace('@ .', P + '.')
i = s.rfind('</body>'); s = s[:i] + '<style>/* cardslink css */' + css + '</style>\n' + JS + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('cardslink ok')
