"""Come-back pop to the user's two pictures (Dec 25, 22:27: "Grab blocked!" with the guard dog and "James grabbed Milo!" with the raccoon). Runs last, after comeback.py.
usage: python3 comebackart.py in.html out.html
- Coins on one line, a big lilac panel for a grab and a sky-blue one for a blocked grab, bigger names and a bigger Collect button, as drawn. Raccoon, dog, paws, shield and coin are cut from the pictures (assets/away_*.webp); the player's own photo sits in the frame.
- Scene: the photo stands alone, the raccoon peeks over it twice, then pops up and grips it. Blocked: he peeks, the guard dog leaps up in his place and takes the photo.
- One button. The small links under it only stay on the plain coins pop."""
import sys, os, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* comebackart */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
AS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
B = lambda f: 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(AS, f + '.webp'), 'rb').read()).decode()
# art: the small reel raccoon goes, the new layers come in
i = s.index(", RAC = 'data:image/webp;base64,", s.index('/* comeback */')); j = s.index("', COIN = ", i) + 1
s = s[:i] + ", /* comebackart */ RB = '%s', RF = '%s', DB = '%s', DF = '%s'" % tuple(map(B, ('away_rac_body', 'away_rac_front', 'away_dog_body', 'away_dog_front'))) + s[j:]
R("""<b><span data-n>+${n}</span><br><small>coin${n === 1 ? '' : 's'}</small></b></div>""", """<b data-f="38"><span data-n>+${n}</span> coin${n === 1 ? '' : 's'}</b></div>""")
a = s.index("${sp ? `<div class=\"cbk-sp "); b = s.index("      <div class=\"cbk-rows\">", a)
s = s[:a] + """${sp ? `<div class="cbk-pan ${g ? 'g' : 'b'} ${n ? '' : 'solo'}" data-sp><div class="cbk-stg"><div class="cbk-all"><img class="cbk-bd rac" src="${RB}" alt="">${bk ? `<img class="cbk-bd dog" src="${DB}" alt="">` : ''}<span class="cbk-fr"><img src="${src}" alt=""></span><img class="cbk-ft" src="${g ? RF : DF}" alt=""></div></div><div class="cbk-say" data-say><b class="cbk-big" data-f="33">${esc(nm)}</b><small class="cbk-uh">Uh oh…</small></div></div>` : ''}
""" + s[b:]
R('<div class="cbk-rows">${rows.map', '<div class="cbk-rows n${rows.length}${sp ? \' sp\' : \'\'}">${rows.map')
R("vw = v => `${v} new vote${v === 1 ? '' : 's'}`", "vw = v => `${v} vote${v === 1 ? '' : 's'}`")
R("bk = !g && o.blk, n = o.n || 0, sp = g || bk, max = sp ? 2 : 3,", "bk = !g && o.blk, n = o.n || 0, sp = g || bk, max = g ? 2 : 3,")
# words, shrunk to fit their box
a = s.index("    const told = () => { const t = q('[data-sp]');"); b = s.index("    // fit: drop to a smaller size on short phones", a)
s = s[:a] + """    const told = () => { const t = q('[data-say]'); if (!t) return; t.classList.add('told');
      if (g) { t.innerHTML = `<b class="cbk-big" data-f="33">${esc(rvName(g.heldBy))}</b><b class="cbk-big">grabbed</b><b class="cbk-big pu${nm.length > 11 ? ' cbk-lg' : ''}" ${nm.length > 11 ? '' : 'data-f="33"'}>${esc(nm)}!</b><small>${nm.length < 9 ? `${esc(nm)} returns for free in` : 'Returns for free in'}</small><span class="cbk-pill"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.500" fill="none" stroke="#fff" stroke-width="2.600"/><path d="M12 6.500V12l3.800 2.200" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg><b class="cbk-cd">${left()}</b></span>`; const iv = setInterval(() => { const e = q('.cbk-cd'); if (!d.isConnected || !e) { clearInterval(iv); return; } e.textContent = left(); }, 1000); }
      else t.innerHTML = `<b class="cbk-big">Grab</b><b class="cbk-big" data-f="35">blocked!</b><small>Your guard dog kept <b class="cbk-bl">${esc(nm)}</b> safe from ${esc(rvName(bk.h))}.</small>`; fitT(); };
    fitT(); try { document.fonts.ready.then(() => { if (d.isConnected) fitT(); }); } catch (e) {}
""" + s[b:]
# one button on the picture versions
R("btn.onclick = () => close(() => { try { window.__bbBuy(g.id, free ? 0 : 1); } catch (e) {} }); link('I’ll wait for the free return'); }", "btn.onclick = () => close(() => { try { window.__bbBuy(g.id, free ? 0 : 1); } catch (e) {} }); link(''); btn.dataset.f = 28; fitT(); }")
R("link(g ? '' : o.link && o.link.t, o.link && o.link.fn); if (g) { lk.hidden = false; lk.classList.add('ghost'); lk.textContent = ' '; }", "link(sp ? '' : o.link && o.link.t, o.link && o.link.fn);")
R("    const after = () => { // the coins are in: what's next", """    const fitT = () => d.querySelectorAll('[data-f]').forEach(e => { let z = +e.dataset.f; e.style.fontSize = z + 'px'; while (z > 15 && e.scrollWidth > e.clientWidth + 1) e.style.fontSize = --z + 'px'; });
    const after = () => { // the coins are in: what's next""")
# the scene
a = s.index("    if (t) { const T = n ? 1150 : 600;"); b = s.index("    return true; };", a)
s = s[:a] + """    if (t) { const T = n ? 1000 : 500, c = t.classList; at(T, () => { c.add('hat'); snd('stop', 0); }); at(T + 520, () => c.remove('hat')); at(T + 860, () => { c.add('peek'); snd('stop', 1); }); at(T + 1420, () => c.remove('peek'));
      if (g) at(T + 1650, () => { c.add('up'); snd('spin'); }); else at(T + 1560, () => { c.add('up'); snd('spin'); });
      at(T + 1860, () => { c.add(g ? 'took' : 'saved'); told(); snd('stop', 2); }); if (!g) at(T + 2050, () => snd('win', 4)); }
""" + s[b:]
R("if (sp) { q('[data-sp]').classList.add(g ? 'took' : 'saved'); told(); } return true; }", "if (sp) { q('[data-sp]').classList.add('up', g ? 'took' : 'saved'); told(); } return true; }")
P = 'html:is(#ckA,#ckB,#ckC,#ckD,#ckE,#ckF,#ckG,html) body:is(#ckH,#ckI,#ckJ,#ckK,#ckL,#ckM,#ckN,body)'
C = """
@ #dp.cbk .dp-in{background:linear-gradient(#FFFAF0,#FEF1DD)!important;padding-bottom:14px!important;height:auto!important;max-height:none!important;overflow:visible!important}
@ .cbk-burst{position:absolute;inset:0;z-index:99999;pointer-events:none;overflow:hidden}
@ #dp.cbk .cbk-top{display:flex;align-items:center;justify-content:center;gap:12px;padding-top:68px}
@ #dp.cbk .cbk-top img{width:104px;flex:none;display:block;filter:drop-shadow(0 4px 4px rgba(120,80,0,.22));animation:cbStk .55s .1s cubic-bezier(.3,1.7,.5,1) backwards}
@ #dp.cbk .cbk-top b{min-width:0;max-width:240px;font:900 38px/1.1 Fraunces,serif;font-variation-settings:'opsz' 9;color:#0B1238;white-space:nowrap}
@ #dp.cbk .cbk-top.got img{animation:cbGot .5s ease-out}
@ #dp.cbk .cbk-line{margin:3px 0 9px;text-align:center;font:800 19px/1.25 "Nunito Sans",sans-serif;color:#0B1238}
@ #dp.cbk .cbk-ok{color:#16803C}
@ #dp.cbk .cbk-gap{height:104px}
@ #dp.cbk .cbk-pan{position:relative;height:192px;margin:0 -4px 10px;border-radius:20px;animation:cbRow .42s .24s cubic-bezier(.3,1.5,.5,1) backwards}
@ #dp.cbk .cbk-pan.b{height:174px}
@ #dp.cbk .cbk-pan::before{content:"";position:absolute;inset:0;border-radius:20px;border:2px solid #fff;box-sizing:border-box;box-shadow:0 1px 5px rgba(80,60,140,.18);background:repeating-conic-gradient(from 4deg at 48% 62%,rgba(255,255,255,.26) 0 7deg,transparent 7deg 19deg),linear-gradient(100deg,#C5B3F7,#DCD0FE)}
@ #dp.cbk .cbk-pan.b::before{background:repeating-conic-gradient(from 4deg at 40% 60%,rgba(255,255,255,.28) 0 7deg,transparent 7deg 19deg),linear-gradient(100deg,#84C2FA,#CFE8FF)}
@ #dp.cbk .cbk-stg{position:absolute;inset:0;clip-path:inset(-60px 0 2px 2px round 0 0 18px 18px)}
@ #dp.cbk .cbk-all{position:absolute;inset:0;transform-origin:110px 100%}
@ #dp.cbk .cbk-bd,@ #dp.cbk .cbk-ft{position:absolute;left:0;top:-16px;width:196px;height:210px;display:block;max-width:none}
@ #dp.cbk .cbk-bd.dog,@ #dp.cbk .b .cbk-ft{top:-24px;width:191px;height:201px}
@ #dp.cbk .cbk-bd{transform:translateY(118%);transition:transform .24s cubic-bezier(.4,0,.5,1)}
@ #dp.cbk .hat .rac{transform:translateY(66px)}
@ #dp.cbk .peek .rac{transform:translateY(31px)}
@ #dp.cbk .hat .rac,@ #dp.cbk .peek .rac{transition:transform .26s cubic-bezier(.3,1.5,.5,1)}
@ #dp.cbk .g.up .rac,@ #dp.cbk .b.up .dog{transform:none;transition:transform .26s cubic-bezier(.3,1.5,.5,1)}
@ #dp.cbk .cbk-ft{opacity:0}
@ #dp.cbk .took .cbk-ft,@ #dp.cbk .saved .cbk-ft{opacity:1}
@ #dp.cbk .cbk-fr{position:absolute;left:46px;top:83px;width:137px;height:108px;box-sizing:border-box;padding:6px;background:#fff;border-radius:3px;transform:rotate(-9.300deg);box-shadow:0 3px 8px rgba(40,30,80,.28)}
@ #dp.cbk .b .cbk-fr{left:62px;top:80px;width:119px;height:92px;padding:5px;transform:rotate(-8.700deg)}
@ #dp.cbk .cbk-fr img{width:100%;height:100%;object-fit:cover;object-position:50% 32%;display:block}
@ #dp.cbk .took .cbk-fr,@ #dp.cbk .saved .cbk-fr{box-shadow:none;background:#F4F1EE}
@ #dp.cbk .took .cbk-all{animation:cbNab .5s ease-out,cbHeh 2.8s .9s ease-in-out infinite}
@ #dp.cbk .saved .cbk-all{animation:cbNab .5s ease-out,cbWag 2.8s .9s ease-in-out infinite}
@ #dp.cbk .hey.took .cbk-all{animation:cbHey .7s ease-out,cbHeh 2.8s .9s ease-in-out infinite}
@ #dp.cbk .cbk-say{position:absolute;left:197px;right:8px;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
@ #dp.cbk .cbk-say.told{animation:cbSlm .36s cubic-bezier(.3,1.5,.5,1)}
@ #dp.cbk .cbk-big{display:block;max-width:100%;font:900 33px/.93 Fraunces,serif;font-variation-settings:'opsz' 9;color:#0B1238;white-space:nowrap}
@ #dp.cbk .b .cbk-big{font-size:35px}
@ #dp.cbk .cbk-big.pu{color:#5E149A;padding-bottom:3px}
@ #dp.cbk .cbk-big.cbk-lg{margin-top:5px;font-size:20px;line-height:1.02;white-space:normal;overflow-wrap:anywhere;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
@ #dp.cbk .cbk-say small{display:block;margin-top:5px;font:800 15px/1.32 "Nunito Sans",sans-serif;color:#0B1238}
@ #dp.cbk .cbk-say small.cbk-uh{font-size:18px}
@ #dp.cbk .cbk-bl{font:900 17px/1 Fraunces,serif;font-variation-settings:'opsz' 9;color:#0A2BD6}
@ #dp.cbk .cbk-pill{display:flex;align-items:center;justify-content:center;gap:8px;width:158px;height:36px;margin-top:6px;border-radius:99px;background:linear-gradient(#54188C,#3C0F6B)}
@ #dp.cbk .cbk-pill svg{width:23px;height:23px;flex:none}
@ #dp.cbk .cbk-cd{font:900 22px/1 "Nunito Sans",sans-serif;font-variant-numeric:tabular-nums;color:#fff}
@ #dp.cbk .cbk-row{display:flex;align-items:center;gap:11px;margin:0 0 6px;padding:2px 12px 2px 4px;border-radius:17px;background:#FFFAF0;border:1.500px solid #EBC667;box-sizing:border-box;animation:cbRow .42s calc(.36s + var(--i) * .13s) cubic-bezier(.3,1.5,.5,1) backwards}
@ #dp.cbk .cbk-row>img{width:96px;height:64px;flex:none;border-radius:13px;object-fit:cover;object-position:50% 35%;display:block}
@ #dp.cbk .sp.n3 .cbk-row>img{height:52px}
@ #dp.cbk .cbk-row span{flex:1;min-width:0;text-align:left}
@ #dp.cbk .cbk-row span b{display:block;font:900 21px/1.05 Fraunces,serif;font-variation-settings:'opsz' 9;color:#0B1238;overflow-wrap:anywhere}
@ #dp.cbk .cbk-row small{display:block;margin-top:2px;font:800 16px/1.15 "Nunito Sans",sans-serif;color:#0B1238}
@ #dp.cbk .cbk-row em{display:flex;align-items:center;gap:6px;min-width:88px;padding-left:12px;border-left:1.500px solid #EBC667;font:900 24px/1.5 "Nunito Sans",sans-serif;font-style:normal;color:#0B1238;white-space:nowrap}
@ #dp.cbk .cbk-row em .gm-coin,@ #dp.cbk .cbk-more .gm-coin{width:27px;height:27px;flex:none;border:0;border-radius:0;box-shadow:none;background:url(%COIN%) center/contain no-repeat}
@ #dp.cbk .cbk-row em .gm-coin::before,@ #dp.cbk .cbk-row em .gm-coin::after,@ #dp.cbk .cbk-more .gm-coin::before,@ #dp.cbk .cbk-more .gm-coin::after{display:none}
@ #dp.cbk .cbk-more{display:flex;align-items:center;justify-content:center;gap:5px;margin:0 0 6px;font:800 16px/1.2 "Nunito Sans",sans-serif;color:#0B1238}
@ #dp.cbk .cbk-more .gm-coin{width:19px;height:19px}
@ #dp.cbk .cbk-b{position:relative;display:block;width:100%;height:60px;margin:10px 0 8px;padding:0 14px 3px;border:0;border-radius:99px;background:linear-gradient(#FFE38A,#FFC93C 55%,#F2A818);box-shadow:inset 0 0 0 2px #E8A21A,0 6px 0 #C47E0C,0 12px 18px -8px rgba(160,100,0,.55);font:900 28px/1 Fraunces,serif;font-variation-settings:'opsz' 9;color:#0B1238;white-space:nowrap;cursor:pointer}
@ #dp.cbk .cbk-b::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.5);pointer-events:none}
@ #dp.cbk .cbk-b.blue{background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5);box-shadow:inset 0 0 0 2px #1C45B5,0 6px 0 #123289,0 12px 18px -8px rgba(15,40,120,.5);color:#fff;text-shadow:0 2px 0 rgba(10,30,90,.35)}
@ #dp.cbk .cbk-b:active{transform:translateY(3px)}
@ #dp.cbk .cbk-b.flip{animation:cbFlip .26s ease-in forwards}
@ #dp.cbk .cbk-b.flop{animation:cbFlop .5s cubic-bezier(.3,1.6,.5,1)}
@ #dp.cbk .cbk-l{display:block;margin:0 auto;padding:10px 14px;min-height:44px;border:0;background:none;font:800 17px/1.2 "Nunito Sans",sans-serif;color:#2455C4;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
@ #dp.cbk .cbk-l[hidden]{display:none}
@ #dp.cbk .cbk-l.ghost{visibility:hidden}
%m (max-width:405px){ @ #dp.cbk .cbk-pan{zoom:.9} @ #dp.cbk .cbk-row{gap:9px;padding-right:9px} @ #dp.cbk .cbk-row>img{width:82px} @ #dp.cbk .cbk-row span b{font-size:19px} @ #dp.cbk .cbk-row small{font-size:15px} @ #dp.cbk .cbk-row em{min-width:80px;padding-left:9px;font-size:22px} }
@ #dp.cbk.calm *{animation:none!important;transition:none!important}
%k cbStk{from{transform:scale(.3) rotate(-14deg);opacity:0}}
%k cbGot{40%{transform:scale(1.16) rotate(4deg)}}
%k cbRow{from{transform:translateX(60px);opacity:0}}
%k cbNab{25%{transform:translateY(-9px) rotate(-3deg)}55%{transform:translateY(2px) rotate(2deg)}80%{transform:rotate(-1deg)}}
%k cbHeh{0%,60%,100%{transform:none}68%{transform:translateY(-3px) rotate(-1.500deg)}76%{transform:rotate(1.200deg)}84%{transform:translateY(-3px) rotate(-1.500deg)}92%{transform:rotate(.8deg)}}
%k cbWag{0%,60%,100%{transform:none}70%{transform:rotate(1.600deg)}80%{transform:rotate(-1.600deg)}90%{transform:rotate(1.200deg)}}
%k cbHey{30%{transform:translateY(-12px) rotate(-4deg)}60%{transform:translateY(2px) rotate(3deg)}}
%k cbSlm{from{transform:scale(1.25);opacity:0}}
%k cbFlip{to{transform:rotateX(88deg)}}
%k cbFlop{from{transform:rotateX(-88deg) scale(.96)}to{transform:none}}
""".replace('@ ', P + ' ').replace('%k', '@keyframes').replace('%m', '@media').replace('%COIN%', B('away_coin'))
a = s.index('<style>/* comeback css */'); b = s.index('</style>', a)
s = s[:a] + '<style>/* comeback css */' + C + s[b:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('comebackart ok')
