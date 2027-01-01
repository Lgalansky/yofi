# catpage (Jan 1 2027, 15:37): Best of Category page, built from Larry's picture: top bar and bottom tabs stay, one jackpot card with the
#  category's best photo, seven category pictures (cut from his picture, assets/cat), one question, one button.
#  Was: full-screen page with a "you VS the best" card and an "Other photos" list. Usage: python3 catpage.py in.html out.html (after soundkit.py)
import sys, base64, os
s = open(sys.argv[1], encoding='utf8').read(); here = os.path.dirname(os.path.abspath(__file__))
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
IM = ','.join(f"{k}:'data:image/webp;base64,{base64.b64encode(open(f'{here}/assets/cat/{k}.webp','rb').read()).decode()}'" for k in ('night','pets','food','travel','fitness','selfie','style'))
i = s.index("    const b = page('Best of Category', `<p class=\"jc-sub\">"); j = s.index("    if (keep) document.getElementById('sheet').scrollTop = old;", i)
s = s[:i] + r"""    /* catpage */ const CP = { """ + IM + r""" }, CUP = (window.__mrCup || '').replace(/mrT/g, 'mrT9'), nmc = BC.nm(sel.k), m = sel.me, mine = sel.mine, you = BC.rank(L).y;
    const q = sel.st === 3 ? `Can you beat the best in ${nmc}?` : sel.st === 2 ? `${esc(rvName(m.heldBy))} has your photo` : sel.st === 1 ? `Reach ${CFG.QUALIFY} to play in ${nmc}` : sel.hold ? `You’re the best in ${nmc}!` : `Can you beat the best in ${nmc}?`;
    const CAM = '<svg viewBox="0 0 32 28" aria-hidden="true"><path d="M5 6h5l2.500-4h7L22 6h5a3 3 0 0 1 3 3v14a3 3 0 0 1-3 3H5a3 3 0 0 1-3-3V9a3 3 0 0 1 3-3z" fill="none" stroke="currentColor" stroke-width="2.800" stroke-linejoin="round"/><circle cx="16" cy="15.500" r="5.200" fill="none" stroke="currentColor" stroke-width="2.800"/></svg>';
    const go = sel.st === 0 ? `<button class="cp-go g" data-jcgo="${sel.k}">${sel.hold ? 'Defend' : 'Challenge'} · $1</button>` : sel.st === 1 ? `<button class="cp-go y" data-jcimp="${m.id}">Improve to ${CFG.QUALIFY}</button>` : sel.st === 2 ? '<button class="cp-go" data-jcback>Get it back</button>' : `<button class="cp-go" data-jcadd="${sel.k}">${CAM}Add your photo</button>`;
    const row = mine.length ? `<div class="cp-me" role="group" aria-label="Your ${nmc} photos">${mine.slice(0, 4).map(p => `<button data-jcpick="${sel.k}|${p.id}" class="${p === m ? 'on' : ''}${p.heldBy ? ' held' : ''}" aria-label="${esc(alName(p))}, ${p.s.total}"><img src="${p.src}" alt=""><em>${p.s.total}</em></button>`).join('')}<button class="ad" data-jcadd="${sel.k}" aria-label="Add another photo">+</button></div>` : '';
    const b = page('Best of Category', `<div class="bcp${mine.length ? ' has' : ''}"><div class="cp-j"><i class="cp-t">⏱️ Pays at midnight</i><span class="cp-ph"><img src="${sel.hold ? m.src : sel.k === 'food' ? CP.food : sel.img}" alt=""><b>Best of ${nmc}</b>${CUP}</span><span class="cp-x"><b>One big jackpot</b><strong>$${Math.round(L.jp[sel.k]).toLocaleString()}</strong><small>${you ? BC.line(L).replace(' · ', '<br>') : 'The 10 players with the most stars share the prize.'}</small></span></div>
      <div class="cp-h"><h2>Pick a category</h2><button data-rules>How stars work</button></div><p class="gx-rt" hidden>Your photo goes up against the best one in the category, and voters pick the better one. Each entry is $1 and each win is 1 ⭐, in any category. At midnight the 10 players with the most stars share the jackpot: 1st takes 30%, and 2nd to 10th split the rest by stars.</p>
      <div class="cp-g" role="radiogroup" aria-label="Category">${BC.KS.map(k => `<button type="button" role="radio" aria-checked="${k === sel.k}" data-bc="${k}"><span><img src="${CP[k]}" alt=""></span><b>${BC.nm(k)}</b></button>`).join('')}</div>
      <div class="cp-f"><h3>${q}</h3>${row}${go}${sel.st === 3 ? '<p class="cp-c">Free to add. $1 to play.</p>' : ''}</div></div>`);
""" + s[j:]
# My games (the DUEL icon on Vote): one Best of Category card under the challenges, for the category where the player's own photo is strongest.
#  It replaces "No games waiting". Shown once the first city is done, like the other cash games.
R("""      + (L.length || W ? '' : `<div class="gx-empty"><b>No games waiting</b><small>Challenges and cash duels wait for you here.</small><button class="gx-nav" data-fr>Challenge a friend</button></div>`)""",
"""      + (MJ ? MJ.html : '') + (L.length || W ? '' : MJ ? '<button class="cpm-l" data-fr>👥 Challenge a friend</button>' : `<div class="gx-empty"><b>No games waiting</b><small>Challenges and cash duels wait for you here.</small><button class="gx-nav" data-fr>Challenge a friend</button></div>`)""")
R("    const b = page('My games', (L.length", "    const MJ = mjCard(), b = page('My games', (L.length")
R("    WAIT.bindW(b);\n", "    WAIT.bindW(b); if (MJ) MJ.bind(b);\n")
R("  window.__myGames = () => mySheet();", """  function mjCard() { let lv = 9; try { lv = window.__GM.state().open; } catch (e) {} if (lv < 1) return null; const L = lgS(), all = (S.photos || []).filter(p => p.s && !p.card && !p.heldBy);
    const C = BC.KS.map(k => ({ k, p: all.filter(p => p.cat === k).sort((a, b) => b.s.total - a.s.total)[0], hold: lgHold(k).h === 'you' && !!lgMine(k) })), ok = C.filter(x => x.p && !x.hold && x.p.s.total >= CFG.QUALIFY).sort((a, b) => b.p.s.total - a.p.s.total)[0], x = ok || C.find(x => x.k === 'pets' && !x.hold) || C.find(x => !x.hold) || C[0], n = BC.nm(x.k), you = BC.rank(L).y;
    const img = x.hold ? lgMine(x.k).src : lgPhoto(lgHold(x.k).h, x.k);
    return { html: `<div class="cpm" data-mjo><i class="cp-t">⏱️ Pays at midnight</i><div class="cpm-r"><span class="cp-ph"><img src="${img}" alt=""><b>Best of ${n}</b>${(window.__mrCup || '').replace(/mrT/g, 'mrT8')}</span><span class="cp-x"><b>One big jackpot</b><strong>$${Math.round(L.jp[x.k]).toLocaleString()}</strong><small>${you ? BC.line(L).replace(' · ', '<br>') : 'The 10 players with the most stars share the prize.'}</small></span></div>
      <h3>${ok ? `Can ${esc(alName(ok.p))} beat the best in ${n}?` : 'Can your photo beat the best?'}</h3>${ok ? '<button class="cp-go g" data-mjgo>Challenge · $1</button>' : '<button class="cp-go" data-mjp>Pick a category</button>'}</div>`,
      bind: b => { const open = () => { closeSheet(); setTimeout(() => window.__bestOf(x.k), 280); }, c = b.querySelector('[data-mjo]'), g = b.querySelector('[data-mjgo]'); if (c) c.onclick = open;
        if (g) g.onclick = e => { e.stopPropagation(); S.jpPick = S.jpPick || {}; S.jpPick[x.k] = ok.p.id; LG_FEE = 1; S.lgStake = 1; save(); goCash(); closeSheet(); setTimeout(() => { lgCat(x.k); window.__jpBack = 1; }, 260); }; } }; }
  window.__myGames = () => mySheet();""")
# the bottom tabs work while the page is open
R("  window.__bestOf = k => {", "  document.addEventListener('click', e => { if (e.target.closest && e.target.closest('nav.seg button') && document.querySelector('#sheet.on .bcp')) closeSheet(); }, true);\n  window.__bestOf = k => {")
css = """
html body:has(#sheet.on .bcp) .scrim{opacity:0!important;pointer-events:none!important}
html body #shell #sheet#sheet#sheet:has(.bcp){top:52px!important;bottom:82px!important;height:auto!important;max-height:none!important;border-radius:0!important;padding:0 14px!important;background:#FDF6EA!important;box-shadow:none!important}
@ .gx-pg:has(.bcp){padding:0!important;background:none!important}@ #sheetBody{background:none!important}
@ .gx-pg:has(.bcp) .gx-pt{display:flex!important;align-items:center;gap:11px;margin:14px 0 26px!important;padding:0!important;text-align:left}
@ .gx-pg:has(.bcp) .gx-pt h1{margin:0!important;font:900 29px/1.1 Fraunces,Georgia,serif!important;font-variation-settings:'opsz' 9!important;color:#0B1550!important;text-align:left!important;flex:1}
@ .gx-pg:has(.bcp) .gx-bk{position:static!important;flex:none;width:38px!important;height:38px!important;border-radius:50%!important;background:#FFFAF0!important;box-shadow:0 0 0 1px #DCD3C2,0 2px 4px rgba(20,30,70,.08)!important;font-size:0!important;display:grid!important;place-items:center}
@ .gx-pg:has(.bcp) .gx-bk::before{content:"";width:11px;height:11px;border:solid #0B1020;border-width:0 0 3.5px 3.5px;transform:translateX(2px) rotate(45deg)!important;border-radius:1px;margin:0!important;position:static!important;grid-area:1/1}@ .gx-pg:has(.bcp) .gx-bk{padding:0!important;line-height:0!important;align-content:center!important;color:transparent!important}
@ .bcp{text-align:center}
@ .cp-j{position:relative;display:flex;align-items:center;height:188px;border:3px solid #F4B942;border-radius:22px;background:radial-gradient(120% 120% at 60% 0,#2F6BD8,#1647A4 60%,#0C3384);box-shadow:0 6px 12px rgba(20,30,70,.2)}
@ .cp-t{position:absolute;left:16px;top:-15px;z-index:2;padding:6px 13px;border:2px solid #fff;border-radius:99px;background:#E5203A;color:#fff;font:900 15px/1.1 "Nunito Sans",sans-serif;box-shadow:0 2px 5px rgba(0,0,0,.2)}
@ .cp-ph{position:relative;flex:none;width:134px;margin:10px 0 0 13px;padding:6px 6px 0;border-radius:8px;background:#fff;transform:rotate(-4deg);box-shadow:0 5px 12px rgba(0,0,0,.3)}
@ .cp-ph img{display:block;width:100%;height:112px;object-fit:cover;border-radius:3px}
@ .cp-ph b{display:block;padding:6px 16px 9px 0;font:900 13px/1.1 Fraunces,Georgia,serif;font-variation-settings:'opsz' 9;color:#0B1550;white-space:nowrap}
@ .cp-ph svg{position:absolute;right:-25px;bottom:-9px;width:60px;height:60px;transform:rotate(7deg);filter:drop-shadow(0 3px 3px rgba(0,0,0,.35))}
@ .cp-x{flex:1;min-width:0;padding:4px 8px 0 22px;color:#fff}
@ .cp-x b{display:block;font:900 21.5px/1.1 Fraunces,Georgia,serif;font-variation-settings:'opsz' 9;white-space:nowrap}
@ .cp-x strong{display:block;margin:3px 0 7px;font:900 45px/1 Fraunces,Georgia,serif;font-variation-settings:'opsz' 9;color:#FFD34A;text-shadow:0 1px 0 #DB8E00,0 2px 0 #C77F00,0 3px 5px rgba(0,0,0,.35)}
@ .cp-x small{display:block;font:800 15.5px/1.28 "Nunito Sans",sans-serif;color:#fff;text-wrap:balance}
@ .cp-h{display:flex;align-items:baseline;justify-content:space-between;margin:20px 1px 13px}
@ .cp-h h2{margin:0!important;font:900 25px/1.1 Fraunces,Georgia,serif!important;font-variation-settings:'opsz' 9!important;color:#0B1550!important}
@ .cp-h button{padding:6px 0;border:0;background:none;color:#1F4690;font:800 15px/1.2 "Nunito Sans",sans-serif;text-decoration:underline;text-underline-offset:3px}
@ .bcp .gx-rt{margin:0 0 12px!important;padding:11px 13px;border-radius:14px;background:#fff;text-align:left;font:700 15px/1.35 "Nunito Sans",sans-serif;color:#0B1550}
@ .cp-g{display:flex;flex-wrap:wrap;justify-content:center;gap:12px 10px}
@ .cp-g button{width:calc((100% - 30px)/4);padding:0;border:0;background:none;color:#0B1550}
@ .cp-g span{position:relative;display:block;border-radius:15px;aspect-ratio:1;box-shadow:0 1px 3px rgba(20,30,70,.2)}
@ .cp-g img{display:block;width:100%;height:100%;object-fit:cover;border-radius:inherit}
@ .cp-g b{display:block;margin-top:6px;font:900 16px/1.15 "Nunito Sans",sans-serif;color:inherit}
@ .cp-g [aria-checked=true]{color:#1450D2}
@ .cp-g [aria-checked=true] span{box-shadow:0 0 0 2px #fff,0 0 0 5.5px #1450D2}
@ .cp-g [aria-checked=true] span::after{content:"";position:absolute;right:-9px;top:-10px;width:24px;height:24px;border:2.5px solid #fff;border-radius:50%;background:#1450D2 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6 12.5l4 4 8-9' fill='none' stroke='%23fff' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain}
@ .cp-f{position:sticky;bottom:0;z-index:3;margin:14px -14px 0;padding:8px 14px 20px;background:linear-gradient(rgba(253,246,234,0),#FDF6EA 12px)}
@ .cp-f h3{margin:0 0 12px!important;white-space:nowrap;font:900 22px/1.15 Fraunces,Georgia,serif!important;font-variation-settings:'opsz' 9!important;color:#0B1550!important}
@ .cp-go{display:flex;align-items:center;justify-content:center;gap:14px;width:100%;height:56px;border:0;border-radius:99px;background:linear-gradient(#3E8BFF,#1450E6 52%,#0A35C2);box-shadow:inset 0 2px 0 rgba(255,255,255,.4),inset 0 0 0 1.5px #0A2F9C,0 4px 0 #08267E;color:#fff;font:900 23px/1 Fraunces,Georgia,serif;font-variation-settings:'opsz' 9}
@ .cp-go svg{width:33px;height:29px}
@ .cp-go.g{background:linear-gradient(#46C47A,#23A257 52%,#15803F);box-shadow:inset 0 2px 0 rgba(255,255,255,.4),inset 0 0 0 1.5px #12703A,0 4px 0 #0C5A2C}
@ .cp-go.y{background:linear-gradient(#FFE57A,#FFCB24 55%,#FFB800);box-shadow:inset 0 2px 0 rgba(255,255,255,.6),inset 0 0 0 1.5px #E3A91E,0 4px 0 #C5860F;color:#0B1550}
@ .cp-go:active{transform:translateY(3px)}
@ .cp-me{display:flex;justify-content:center;gap:14px;margin:0 0 15px}
@ .cp-me button{position:relative;width:52px;height:52px;padding:0;border:0;border-radius:13px;background:#fff;box-shadow:0 1px 4px rgba(20,30,70,.3)}
@ .cp-me img{display:block;width:100%;height:100%;object-fit:cover;border-radius:13px}
@ .cp-me .on{box-shadow:0 0 0 2px #fff,0 0 0 4.5px #F4B942}
@ .cp-me .held img{filter:grayscale(1);opacity:.6}
@ .cp-me .smed.smed.smed{--mw:34px;right:-10px!important;bottom:-11px!important}
@ .cp-me .ad{background:#EAF1FF;box-shadow:inset 0 0 0 2px #1450D2;color:#1450D2;font:900 26px/1 "Nunito Sans",sans-serif}
@ .has .cp-g button{width:calc((100% - 66px)/4)}@ .has .cp-g{gap:9px 22px}@ .has .cp-j{height:174px}@ .has .cp-ph img{height:100px}@ .has .cp-h{margin:13px 1px 11px}@ .has .cp-f{margin-top:6px;padding-bottom:15px}
@ .cp-c{margin:13px 0 0!important;font:800 15px/1.2 "Nunito Sans",sans-serif!important;color:#0B1550!important}
@ .cpm{position:relative;margin:30px 0 16px;padding:12px 14px 20px;border:3px solid #F4B942;border-radius:22px;background:radial-gradient(120% 120% at 60% 0,#2F6BD8,#1647A4 60%,#0C3384);box-shadow:0 6px 12px rgba(20,30,70,.2);text-align:center}
@ .cpm-r{display:flex;align-items:center}@ .cpm .cp-ph{margin-left:0}
@ .cpm h3{margin:20px 0 13px!important;font:900 21px/1.2 Fraunces,Georgia,serif!important;font-variation-settings:'opsz' 9!important;color:#fff!important;text-wrap:balance}
@ .cpm h3 *{color:#FFD34A!important}@ .cpm .cp-ph{width:124px}@ .cpm .cp-ph img{height:100px}@ .cpm .cp-x{padding:10px 0 0 26px}@ .cpm .cp-x b{font-size:20px}@ .cpm .cp-x small{font-size:15px}
@ .cpm-l{display:block;margin:4px auto;padding:10px;border:0;background:none;color:#1F4690;font:900 17px/1.2 "Nunito Sans",sans-serif;text-decoration:underline;text-underline-offset:3px}
@media (max-width:380px){@ .cp-x b{font-size:19px}@ .cp-x{padding-right:4px}@ .cp-f h3{font-size:20px!important}@ .cp-ph{width:126px}}
@media (max-height:740px){@ .gx-pg:has(.bcp) .gx-pt{margin:8px 0 20px!important}@ .cp-j,@ .has .cp-j{height:134px}@ .cp-ph{width:96px;margin-left:16px}@ .cp-ph img,@ .has .cp-ph img{height:72px}@ .cp-ph b{font-size:10.5px;padding:5px 0 7px}@ .cp-ph svg{width:40px;height:40px;right:-30px}@ .cp-x strong{font-size:36px;margin:2px 0 4px}@ .cp-x small{font-size:14px;line-height:1.2}@ .cp-h,@ .has .cp-h{margin:10px 1px 9px}@ .cp-h h2{font-size:21px!important}@ .cp-g,@ .has .cp-g{gap:7px 10px}@ .cp-g button,@ .has .cp-g button{width:calc((100% - 30px)/4)}@ .cp-g span{aspect-ratio:1.55}@ .cp-g b{margin-top:4px;font-size:14px}@ .cp-f{margin-top:4px;padding:6px 14px 12px}@ .cp-f h3{margin-bottom:9px!important}@ .cp-me{margin-bottom:12px}@ .cp-me button{width:44px;height:44px}@ .cp-go{height:50px}}
@media (max-height:740px){@ .has .cp-f{position:static}}
""".replace('@ ', 'html body #shell #sheet#sheet#sheet#sheet ')
R("const PLAIN = '.gx-t>button>b,", "const PLAIN = '.cp-me em,.gx-t>button>b,")
k = s.rindex('</body>'); s = s[:k] + '<style>/* catpage css */' + css + '</style>' + s[k:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('catpage ok')
