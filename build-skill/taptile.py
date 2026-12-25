"""The glowing tile is the whole pop (Dec 26, 00:24, user: "it just appeared like a glowing tile I clicked it and the game started. These other have more info so that could potentially look like weird pops"; 00:28 "Yes good"). Runs last, after milopay.py.
usage: python3 taptile.py in.html out.html
- What lands on the reels grows, glows and waits: one line ("Tap to play"), +coins for the photo missions, "Keep voting". Tapping goes straight there: the game, the phone's photos, Improve, the Free Roll page, the opened pack. No info pop after it.
- A card pack has no "Keep voting": it is a gift, one tap opens it.
- Finished places ("Paris done!") keep the ribbon, star and trophy, and open by themselves as before.
- The info pops stay in the code for reduced motion, and for a reload while the tile is waiting."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* taptile */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
# what each tile says
R("window.__mrDlv = () => {", "/* taptile */ const tapL = n => !n || !n.pop ? {} : n.ph ? { act: 'Tap to add a photo', pay: n.rw } : n.pop.ttl ? { act: 'Tap to ' + n.pop.nm.replace(/<[^>]+>/g, '').replace(/^Get (.*) to (\\d+)$/, 'get <i class=\"mr-nm\">$1</i> to $2').replace(/^L/, 'l'), pay: n.rw, pho: 1 } : { act: n.fr ? 'Tap to enter free' : 'Tap to play' }; window.__mrDlv = () => {")
R("html: window.__albPk, nm: 'Card pack', full: 1 }; }", "html: window.__albPk, nm: 'Card pack', full: 1, act: 'Tap to open', gift: 1 }; }")
R("P = { img: k.nx.ic(), nm: k.nx.st, full: 1 };", "P = { img: k.nx.ic(), nm: k.nx.st, full: 1, ...tapL(k.nx) };")
R("P = nk && nk.pop && !(nk.fr && frIn()) ? { img: (nk.pop.img || nk.ic)(), nm: nk.pop.nm, full: 1 }", "P = nk && nk.pop && !(nk.fr && frIn()) ? { img: (nk.pop.img || nk.ic)(), nm: nk.pop.nm, full: 1, ...tapL(nk) }")
# after the tap: straight there
R("function gamePop(k) { const P = k.pop; /* newphoto */ if (k.ph && window.__addPop) { const d = window.__addPop({ mis: k.rw, coin: COIN, keep: vote }); if (d) return; }",
  "function gamePop(k) { const P = k.pop, tg = window.__tapGo; window.__tapGo = 0; if (tg === 'skip') { vote(); return; } if (tg === 'go' && !k.ph) { setTimeout(k.tap, 120); return; } /* newphoto */ if (k.ph && window.__addPop) { const d = window.__addPop({ mis: k.rw, coin: COIN, keep: vote }); if (d) { if (tg === 'go') d.querySelector('.tp-b').click(); return; } }")
R("setInterval(() => { try { tick(); } catch (e) {} }, 350);\n    // ---- games that aren't open yet", "setInterval(() => { try { tick(); } catch (e) {} }, 350); window.__mrTick = () => { try { tick(); } catch (e) {} };\n    // ---- games that aren't open yet")
R("window.__mrBusy = busy;", "window.__mrBusy = () => !!document.querySelector('.dlv-o.tt-w') || busy();")
R("window.__popWait = kind => {", "window.__popWait = kind => { if (document.querySelector('.dlv-o.tt-w')) return true;")
R("a.opened = 0; a.ready = 1; openPack(); };\n  function trade", "a.opened = 0; a.ready = 1; openPack(); const tg = window.__tapGo; window.__tapGo = 0; if (tg) setTimeout(() => { const b = document.querySelector('#alp [data-fl]'); if (b) b.click(); }, 60); };\n  function trade")
# the tile waits
R("setTimeout(() => { el.classList.remove('ls-emp'); fin(); const t0 = Date.now(),", """if (D.act) { setTimeout(() => { window.__dlvHold = Date.now() + 864e5; const fr = o.querySelector('.ls-one'), h = Math.min(200, s.width * .47); o.classList.add('tt-w'); if (D.pho) o.classList.add('tt-m'); if (D.pay && !D.pho) o.classList.add('tt-p'); o.setAttribute('role', 'dialog');
            const w = document.createElement('button'); w.type = 'button'; w.className = 'dlv-tap'; w.style.top = `${s.height * .4 + h / 2 + 26}px`; w.innerHTML = `<b>${D.act}</b>${D.pay ? `<small><i>★</i>+${D.pay} coins</small>` : ''}`; o.appendChild(w); let z = 32; while (z > 20 && w.querySelector('b').scrollWidth > s.width - 40) w.style.fontSize = --z + 'px';
            let kv = null; if (!D.gift) { kv = document.createElement('button'); kv.type = 'button'; kv.className = 'dlv-kv'; kv.textContent = 'Keep voting'; kv.style.top = `${s.height * .4 + h / 2 + (D.pay ? 142 : 104)}px`; o.appendChild(kv); }
            let went = 0; const go = c => { if (went) return; went = 1; try { c === 'go' ? sStop(2) : 0; } catch (e) {} window.__tapGo = c; setTimeout(() => { if (window.__tapGo === c) window.__tapGo = 0; }, 8000); el.classList.remove('ls-emp'); o.classList.remove('tt-w'); o.classList.add(c === 'go' ? 'tt-go' : 'ls-bye'); setTimeout(() => o.remove(), c === 'go' ? 420 : 260); last = ['c', 'h', 'coins']; if (!busy) show(); done(); window.__dlvGo = 1; window.__dlvHold = 0; window.__mrTick(); };
            w.focus({ preventScroll: true }); o.addEventListener('click', e => { e.stopPropagation(); go(kv && e.target === kv ? 'skip' : 'go'); }); }, 560); return; }
        setTimeout(() => { el.classList.remove('ls-emp'); fin(); const t0 = Date.now(),""")
css = r'''
@ #shell .dlv-o.tt-w,@ #shell .dlv-o.tt-go{pointer-events:auto;cursor:pointer}
@ #shell .dlv-o.tt-w u,@ #shell .dlv-o.tt-go u{background:radial-gradient(circle at 50% 40%,rgba(255,226,122,.9) 0,rgba(120,104,70,.6) 20%,rgba(8,16,48,.93) 46%)!important}
@ #shell .dlv-o.tt-go{opacity:0;transition:opacity .3s .12s}
@ #shell .dlv-o.tt-go .dlv-tap,@ #shell .dlv-o.tt-go .dlv-kv{display:none}
@ #shell .dlv-o.tt-m .ls-one .rc{object-fit:cover!important}
@ #shell .dlv-o.tt-p .ls-one,@ #shell .dlv-o.tt-p .ls-one .rc{background:#8FC6FF!important}
@ #shell .dlv-o.tt-w .ls-one{animation:ttG 1.1s ease-in-out infinite alternate}
@ #shell:has(.tt-w) .vpc,@ #shell:has(.tt-w) #rl{visibility:hidden!important}
@ #shell .dlv-tap{position:absolute;left:0;right:0;width:100%;border:0;outline:0;background:none;padding:8px 14px;color:#fff;font:900 32px/1.1 Fraunces,Georgia,serif;text-align:center;white-space:nowrap;text-shadow:0 3px 0 rgba(5,12,45,.7),0 0 14px rgba(5,12,45,.8);animation:ttT .8s ease-in-out infinite alternate}
@ #shell .dlv-tap b{font:inherit;display:inline-block}
@ #shell .dlv-tap *{-webkit-text-fill-color:currentColor}
@ #shell .dlv-tap .mr-nm{color:#FFD84A;font-style:italic}
@ #shell .dlv-tap small{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:12px;font:900 27px/1 Fraunces,Georgia,serif;color:#FFD84A}
@ #shell .dlv-tap small i{width:32px;height:32px;border-radius:50%;background:linear-gradient(#FFE27A,#F5A81C);box-shadow:inset 0 0 0 2.5px #E08E0B;color:#C96A06;font:400 19px/32px sans-serif;text-align:center;text-shadow:none}
@ #shell .dlv-kv{position:absolute;left:50%;transform:translateX(-50%);border:0;background:none;padding:12px 20px;color:#fff;-webkit-text-fill-color:#fff;font:900 17px/1.2 Nunito Sans,sans-serif;text-decoration:underline;text-underline-offset:3px;white-space:nowrap}
%k ttT{to{transform:scale(1.05)}}
%k ttG{to{box-shadow:0 0 0 2px #fff,0 0 17px 8px #FFE27A}}
'''
P = 'html:is(#ttA,#ttB,#ttC,#ttD,#ttI,#ttJ,html) body:is(#ttE,#ttF,#ttG,#ttH,#ttK,#ttL,body) '
css = css.replace('%k', '@keyframes').replace('@ #', P + '#')
i = s.rfind('</body>'); s = s[:i] + '<style>/* taptile css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('taptile ok')
