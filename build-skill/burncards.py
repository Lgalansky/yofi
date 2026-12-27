"""Duel Cards are bought with coins (Dec 27, 10:22-10:29, Larry: "the concept for the adding weapons was to burn coins", mock-ups approved "Great. Build it"). Runs last, after packopen.py.
usage: python3 burncards.py in.html out.html
- One fixed price for both cards: PRICE (250 coins), one number to change.
- Card packs hold only puppies. Every player gets one free Poison at their first coin duel.
- My Duel Cards: a gold price button under each card. Coin duels: buy Poison or Reverse in the moment. A Reverse is never bought for you: if you don't tap, the Poison lands.
- Cash duels: cards are added before you enter, at most one of each, and your match has the same ones (e.hand, set aside while you wait). None can be bought once the duel has started.
- Coins can't be bought anywhere: every old coin pack, offer and bonus with cash is removed."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* burncards */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
def cut(a, b, new):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100]); i = s.index(a); j = s.index(b, i); s = s[:i] + new + s[j:]
# ---------- the price, buying, and the burn ----------
R("const name = p => { try { return window.__dcNm(p); }", r"""/* burncards */ const PRICE = 250, CO = () => `<i class="bcco" style="background-image:url(${IM.co})"></i>`;
  const burn = el => { try { const r = el.getBoundingClientRect(); if (!r.width) return; const x = r.left + r.width / 2, y = r.top + r.height / 2, calm = matchMedia('(prefers-reduced-motion: reduce)').matches, add = (h, k, c, o) => { const e = document.createElement('span'); e.className = c; e.innerHTML = h; e.style.left = x + 'px'; e.style.top = y + 'px'; document.body.appendChild(e); e.animate(k, o).onfinish = () => e.remove(); };
      add('−' + PRICE, [{ transform: 'translate(-50%,-50%) scale(.6)', opacity: 0 }, { transform: 'translate(-50%,-150%) scale(1.15)', opacity: 1, offset: .25 }, { transform: 'translate(-50%,-190%) scale(1)', opacity: 1, offset: .7 }, { transform: 'translate(-50%,-250%) scale(1)', opacity: 0 }], 'bc-m', { duration: 1100, fill: 'forwards' });
      if (!calm) for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + (i - 4.5) * .28, l = 60 + (i % 3) * 26; add(CO(), [{ transform: 'translate(-50%,-50%) scale(1)', opacity: 1 }, { transform: `translate(calc(-50% + ${Math.cos(a) * l}px),calc(-50% + ${Math.sin(a) * l}px)) rotate(${i * 60}deg) scale(1.05)`, opacity: 1, offset: .5 }, { transform: `translate(calc(-50% + ${Math.cos(a) * l * 1.25}px),calc(-50% + ${Math.sin(a) * l + 70}px)) rotate(${i * 120}deg) scale(.4)`, opacity: 0 }], 'bc-c', { duration: 780 + i * 22, easing: 'cubic-bezier(.2,.7,.5,1)', fill: 'forwards' }); } } catch (e) {} };
  const can = (held = 0) => (S.gems || 0) - held >= PRICE, short = (held = 0) => `You need ${Math.ceil(PRICE - (S.gems || 0) + held)} more coins. Vote to earn them.`;
  const buy = (k, el) => { if (!can()) return false; S.gems -= PRICE; const b = bag(); b[k] = (b[k] || 0) + 1; save(); if (el) burn(el); try { paintGems(false); } catch (e) {} try { window.__wReel.land(k === 'psn' ? 0 : 1); } catch (e) {} return true; };
  const name = p => { try { return window.__dcNm(p); }""")
R("const cells = (nm, n = 3, w = 'vote') => { const b = bag(), c = (k, t) => `<button type=\"button\" class=\"pcl ${k}${b[k] ? '' : ' no'}\" data-dcu=\"${k}\">${big(k, 0)}<u>×${b[k] || 0}</u><span>${t}</span></button>`; return `<div class=\"pcs\"><h4><i></i>Your cards<i></i></h4>",
  "const cells = (nm, n = 3, w = 'vote', b = bag(), pr = '', hd = 'Your cards') => { const c = (k, t) => { const sell = !(b[k] > 0) && pr.includes(k); return `<button type=\"button\" class=\"pcl ${k}${b[k] || sell ? '' : ' no'}\" data-dcu=\"${k}\">${big(k, 0)}<u${sell ? ' class=\"pr\"' : ''}>${sell ? CO() + PRICE : '×' + (b[k] || 0)}</u><span>${t}</span></button>`; }; return `<div class=\"pcs\"><h4><i></i>${hd}<i></i></h4>")
i = s.index("window.__DC = (() => {"); j = s.index("NM, LG };", i); s = s[:j] + "NM, LG, PRICE, CO, burn, can, short, buy };" + s[j + len("NM, LG };"):]
R("tile, row, pull, NM,", "tile, row, NM,")
R("LG = { psn: 'Use it in any duel to take<br>", "LG = { psn: 'Use it in a duel to take<br>")
# ---------- My Duel Cards ----------
R("<div class=\"mc ${k}${b[k] ? '' : ' no'}\">", "<div class=\"mc ${k}\">")
R("""has = (b.psn || 0) + (b.rev || 0) > 0, go = open && has, d = document""", """go = open, d = document""")
R("""<u>×${b[k] || 0}</u></span><p>${t}</p></div>`;""", """<u>×${b[k] || 0}</u></span><p>${t}</p><button type="button" class="bcb" data-buy1="${k}" aria-label="Buy ${D.NM[k]} for ${D.PRICE} coins">${D.CO()}${D.PRICE}</button></div>`;""")
R("""<p class="mt"><img src="${D.IM.co}" alt="">${go ? 'Use them in Photo and Judge Duels.' : has ? 'Finish Paris to use these.' : 'Win more in card packs.'}</p>""", """<p class="mt bcy">You have ${D.CO()}<b>${Math.floor(S.gems || 0).toLocaleString('en-US')}</b></p>""")
R("""<button type="button" class="mb"><span>${go ? 'Play Photo Duel' : 'Keep voting'}</span>""", """<button type="button" class="mb"><span>${go ? 'Play a duel' : 'Keep voting'}</span>""")
R("""${go ? '<button type="button" class="ml">Keep voting</button>' : ''}</div>`;""", """</div>`;
  d.querySelectorAll('[data-buy1]').forEach(e => e.onclick = () => { const k = e.dataset.buy1; if (!D.can()) { const n = Math.ceil(D.PRICE - (S.gems || 0)); x(); runOut('gems', `You need ${n} more coins`, null, n); return; }
    D.buy(k, e); const m = e.closest('.mc'), n = m.querySelector('u'); m.classList.remove('no'); n.textContent = '×' + D.bag()[k]; d.querySelector('.bcy b').textContent = Math.floor(S.gems || 0).toLocaleString('en-US'); const c = m.querySelector('.dcc'); if (c.animate) { c.animate([{ scale: '1' }, { scale: '1.12' }, { scale: '1' }], 420); n.animate([{ scale: '1' }, { scale: '1.5' }, { scale: '1' }], 420); } });""")
# ---------- the duel ----------
R("ON = !opt.revenge && !free && stake > 0, B = DC.bag(), rn =", """ON = !opt.revenge && !free && stake > 0, BG = DC.bag(), FREE = ON && !CASH && !S.dcF && (S.dcF = 1, BG.psn = (BG.psn || 0) + 1), HD = CASH ? (window.__dcHand || { psn: Math.min(1, BG.psn || 0), rev: Math.min(1, BG.rev || 0) }) : null, B = CASH ? { psn: HD.psn, rev: HD.rev } : BG, SELL = ON && !CASH, HP = () => won && !CASH ? prize : 0, use1 = k => { B[k]--; if (CASH) BG[k] = Math.max(0, (BG[k] || 0) - 1); save(); }, rn =""")
R("let pm = 0, pr = 0, used = 0, hold = 0, note = ''; const nth = S.dcN || 0;", "window.__dcHand = null; let pm = 0, pr = 0, used = 0, hold = 0, note = ''; const nth = S.dcN || 0;")
R("window.__dcRv : nth > 0 && Math.random() < .35)", "window.__dcRv : CASH ? HD.psn > 0 && Math.random() < .5 : nth > 0 && Math.random() < .35)")
R("const useRev = () => { B.rev--;", "const useRev = () => { use1('rev');")
R("clearTimeout(back); b.innerHTML = ON && (B.psn || 0) + (B.rev || 0) > 0 ? DC.cells(X, T3, W) :", "clearTimeout(back); b.innerHTML = ON && (SELL || HD.psn + HD.rev > 0) ? DC.cells(X, T3, W, B, SELL ? (used ? 'rev' : 'psn rev') : '', FREE && !used ? 'A free Poison for you!' : 'Your cards') :")
cut("if (!(B[k] > 0)) { toast(`No ${DC.NM[k]} cards.", "if (used) { toast('One Poison per duel'); return; }", """if (k === 'psn' && used) { toast('One Poison per duel'); return; } if (!(B[k] > 0)) { if (!SELL) { toast('Cards are added before a cash duel starts'); return; } if (!DC.can(HP())) { toast(DC.short(HP())); return; }
        if (k === 'rev') { const q = show('ask', DC.pan('rev', 'pur', 'Get a Reverse?', `If ${X} sends Poison, send it back.`, `Buy · ${DC.CO()}${DC.PRICE}`, 0)); if (q) { later(5000); q.onclick = () => { if (hold) return; if (!DC.can(HP()) || !DC.buy('rev', q)) { toast(DC.short(HP())); return; } tray(); }; } return; } }
        if (k === 'rev') { toast('Reverse plays when a rival sends Poison'); return; } """)
R("DC.pan('psn', 'gold', h, p, 'Use Poison', B.psn)); if (!b) return; later(6500); b.onclick = () => { if (used || hold) return; used = 1; hold = 1; clearTimeout(back); B.psn--; const rvd = window.__dcRr != null ? window.__dcRr : Math.random() < .2;",
  "DC.pan('psn', 'gold', h, p, B.psn > 0 ? 'Use Poison' : `Poison · ${DC.CO()}${DC.PRICE}`, B.psn > 0 ? B.psn : 0)); if (!b) return; later(6500); b.onclick = () => { if (used || hold) return; if (!(B.psn > 0) && !(SELL && DC.can(HP()) && DC.buy('psn', b))) { toast(DC.short(HP())); return; } used = 1; hold = 1; clearTimeout(back); use1('psn'); const rvd = window.__dcRr != null ? window.__dcRr : CASH ? HD.rev > 0 && Math.random() < .5 : Math.random() < .2;")
R("mode !== 'tray' || !(B.psn > 0) || v < 3", "mode !== 'tray' || !(B.psn > 0 || SELL && DC.can(HP())) || v < 3")
R("others0 = others(); const has = B.rev > 0;\n      if (!has) {", "others0 = others(); const own = B.rev > 0, has = own || SELL && DC.can(HP());\n      if (!has) {")
R("'Send it back', B.rev)); let done = 0; const go = () => { if (done) return; done = 1; clearTimeout(tm); useRev();", "own ? 'Send it back' : `Send it back · ${DC.CO()}${DC.PRICE}`, own ? B.rev : 0)); let done = 0; if (b && !own) b.classList.add('buy');\n      const miss = () => { if (done) return; done = 1; hitMe(); show('hit', DC.pan('psn', 'grn', 'Poison hit you!', `You lose ${T3} ${W}s.${lockT()}`, '', 0)); fly('mid', 'me', () => { smash('me'); later(2300); }); };\n      const go = () => { if (done) return; if (!own && !(DC.can(HP()) && DC.buy('rev', b))) { miss(); return; } done = 1; clearTimeout(tm); useRev();")
R("later(1700); }); }); }, tm = setTimeout(go, 5600);", "later(1700); }); }); }, tm = setTimeout(own ? go : miss, 5600);")
R("<p><b>Reverse</b> sends Poison back. If you don’t tap in time, it plays by itself.</p></div><p>Win both in card packs.</p>`", "<p><b>Reverse</b> sends Poison back. If you have one and don’t tap in time, it plays by itself.</p></div><p>${CASH ? 'In cash duels you and your match have the same cards.' : `Each card costs ${DC.PRICE} coins.`}</p>`")
# ---------- cash: the hand is set aside while you wait, and comes back at the reveal ----------
R("function add(e, ev) { const now = Date.now();", "function add(e, ev) { const now = Date.now(); if ((e.kind === 'photo' || e.kind === 'judge') && S.dcF) { const b = window.__DC.bag(); e.hand = { psn: Math.min(1, b.psn || 0), rev: Math.min(1, b.rev || 0) }; b.psn = (b.psn || 0) - e.hand.psn; b.rev = (b.rev || 0) - e.hand.rev; }")
R("S.gw = Q().filter(x => x !== e); save(); if (window.__mrPlayed)", "S.gw = Q().filter(x => x !== e); window.__dcHand = null; if (e.kind === 'photo' || e.kind === 'judge') { const h = e.hand || { psn: 0, rev: 0 }, b = window.__DC.bag(); b.psn = (b.psn || 0) + h.psn; b.rev = (b.rev || 0) + h.rev; window.__dcHand = h; } save(); if (window.__mrPlayed)")
R("WN = '<p class=\"wn\">We’ll match you with another player</p>', known", """WN = '<p class="wn">We’ll match you with another player</p>', dhIn = () => { const D = window.__DC, b = D.bag(), c = (k, me) => b[k] > 0 ? `<span class="dhc"><img src="${D.IM[k]}" alt="${D.NM[k]}"><em class="k">✓</em></span>` : me ? `<button type="button" class="dhc o" data-dhb="${k}" aria-label="Add ${D.NM[k]} for ${D.PRICE} coins"><img src="${D.IM[k]}" alt=""><em>+${D.CO()}${D.PRICE}</em></button>` : `<span class="dhc o"><img src="${D.IM[k]}" alt="No ${D.NM[k]}"></span>`; return `<div class="dhr"><div>${c('psn', 1)}${c('rev', 1)}</div><div>${c('psn')}${c('rev')}</div></div><p class="wn">Your match has the same cards as you</p>`; }, WNH = () => S.dcF ? `<div class="dh">${dhIn()}</div>` : WN, known""")
R("center: DXC() !== 'gems' && !known(h) ? WN : '',", "center: DXC() !== 'gems' && !known(h) ? WNH() : '',")
i = s.index("center: DXC() !== 'gems' ? WN : `<button"); s = s[:i] + s[i:].replace("center: DXC() !== 'gems' ? WN :", "center: DXC() !== 'gems' ? WNH() :", 1)  # Judge Duel; Pairs keeps the plain line
R("  window.__toDuel = k => { window.__wKnown = '';", """  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-dhb]'); if (!b) return; e.preventDefault(); e.stopPropagation(); const D = window.__DC, k = b.dataset.dhb, box = b.closest('.dh'); if (!D.can()) { toast(D.short()); return; } if (!D.buy(k, b)) return; box.innerHTML = dhIn(); if (box.animate) box.querySelectorAll(`img[alt="${D.NM[k]}"]`).forEach(m => m.parentElement.animate([{ scale: '.7' }, { scale: '1.18', offset: .6 }, { scale: '1' }], 420)); }, true);
  window.__toDuel = k => { window.__wKnown = '';""")
# ---------- packs: puppies only ----------
cut("    if (got[1] !== GOLD || !S.dcF) { const k = window.__DC.pull(", "    const res = got.map(id =>", "")
cut("    // the very first pack always carries the first Duel Card", "let h, sm = may, bt, go2;", "    const may = 'This card could be inside!'; ")
cut("  // a pack's second card can be a duel card", "  /* burncards */", "")
# ---------- coins can't be bought ----------
cut("const GEM_PACKS = [", "const CASH_EN", "")
cut("    : T === 'gems'\n    ? GEM_PACKS.map(", "    : (OFFER ?", "")
R("tile('💵', '$' + OFFER.cash, 'Cash', 'cs') + tile(GEM, OFFER.gems.toLocaleString(), 'Free coins', 'gm')", "tile('💵', '$' + OFFER.cash, 'Cash', 'cs')")
R("['gems', GEM, 'Coins'], ['cash', '💵', 'Cash']]", "['cash', '💵', 'Cash']]")
cut("  document.querySelectorAll('#sheetBody [data-gbuy]')", "  document.querySelectorAll('#sheetBody [data-buy]')", "")
R("checkout(`$${o.cash} cash + ${o.gems.toLocaleString()} coins`, o.cash, () => { OFFER = null; applyOffer(o.cash, o.gems, o.label, o.after); });", "checkout(`$${o.cash} cash`, o.cash, () => { OFFER = null; applyOffer(o.cash, 0, o.label, o.after); });")
R("setTimeout(() => { addGems(coins, label); if ($('#panes').dataset.at === 'studio'", "setTimeout(() => { if ($('#panes').dataset.at === 'studio'")
cut("<i>+</i><div><b>${gemIcon('')}1,000</b>", "</div>\n    <button class=\"bt-cta\" id=\"crGo\">Get it for $5", "")
R(", usd: GEM_PACKS[0].usd,", ", usd: 0,")
cut("  if (false) {\n    const k = GEM_PACKS[0];", "  SHOPTAB = 'cash';", "")
R("function showNeedGems(cost, what, back, after, retry) {", "function showNeedGems(cost, what, back, after, retry) { { const n = Math.max(0, Math.ceil(cost - (S.gems || 0))); runOut('gems', `You need ${n} more coins`, null, n); return; }")
cut("    <button class=\"ngx2 buy\" id=\"ngBuy\">", "    <button class=\"ceg-later\" id=\"ngBack\">", "</div>")
cut("  $('#ngBuy').onclick = ", "}\nfunction needFixGems", "")
cut("  return `<button class=\"ngx2 buy wide\" data-get=\"store\">", "\n}\nfunction capOffer", "  return '';")
R("Want coins now? The <b>${PACKS[0].t} pack</b> has ${PACKS[0].gems} coins and $${PACKS[0].cash} cash.`, cta: 'See coin packs', onCta: () => openStore('Your daily judging bonus is used up.'), later: 'Keep judging' }", "`, cta: 'Keep judging' }")
cut("const topUpHTML = () =>", "let SHOPTAB", "")
import re
i = s.index("const PACKS = ["); j = s.index("];", i); s = s[:i] + re.sub(r" gems: \d+,", "", s[i:j]) + s[j:]
# the cash duel page ends above the bottom edge
R("if(r.height)b=Math.max(b,r.bottom);});var sc=", "if(r.height)b=Math.max(b,r.bottom+(c.querySelector&&c.querySelector('.dh')&&x.classList.contains('dx-go')?17:0));});var sc=")
css = r'''
@ .bcco{display:inline-block;width:1.12em;height:1.12em;vertical-align:-.2em;background:center/contain no-repeat;margin:0 .14em 0 .06em;flex:none}
@ .bc-c,@ .bc-m{position:fixed;z-index:99999;pointer-events:none} @ .bc-c{font-size:21px;line-height:0} @ .bc-m{font:900 27px/1 Fraunces,Georgia,serif;font-variation-settings:'opsz' 9;color:#FFE04A;text-shadow:2px 0 #6B3A00,-2px 0 #6B3A00,0 2px #6B3A00,0 -2px #6B3A00,2px 2px #6B3A00,-2px 2px #6B3A00,2px -2px #6B3A00,-2px -2px #6B3A00,0 4px 6px rgba(0,0,0,.4);white-space:nowrap}
@ #wpn .bcb{appearance:none;display:flex!important;align-items:center;justify-content:center;width:92%;height:52px;margin:10px auto 2px!important;padding:0;border:0!important;border-radius:26px;background:linear-gradient(#FFE57A,#FFCB24 55%,#FFB800)!important;box-shadow:inset 0 0 0 1.5px #E3A91E,inset 0 3px 0 rgba(255,255,255,.55),0 4px 0 #C5860F!important;color:#14213D!important;font:900 24px/1 Fraunces,Georgia,serif!important;font-variation-settings:'opsz' 9;cursor:pointer} @ #wpn .bcb:active{transform:translateY(3px)}
@ #wpn .mc.no,@ #wpn .mc.no *{opacity:1!important;filter:none!important} @ #wpn .bcy{display:flex!important;align-items:center;justify-content:center;gap:4px} @ #wpn .bcy .bcco{font-size:20px} @ #wpn .bcy b{font-weight:900}
@ #gb .pcl u.pr{display:inline-flex;align-items:center;white-space:nowrap;padding:0 9px 0 6px!important;width:auto!important;min-width:0!important}
@ #gb .pgo{white-space:nowrap} @ #gb .pgo.buy{font-size:calc(var(--u)*46)!important}
@ #gb .psc strong{padding:.3em .05em .2em;margin:-.3em -.05em -.2em}
@ #sheet .dh{margin:7px 0 0} @ #sheet .dxk-pd .dh{margin:-13px 0 0} @ #sheet .dhr{display:flex;justify-content:center;gap:8px} @ #sheet .dhr>div{flex:0 0 46%;display:flex;justify-content:center;gap:9px} @ #sheet .dhc{appearance:none;position:relative;display:block;width:50px;padding:0;margin:0;border:0;background:none;cursor:default} @ #sheet button.dhc{cursor:pointer} @ #sheet button.dhc::after{content:"";position:absolute;inset:-6px -4px -14px} @ #sheet .dhc img{display:block;width:100%;height:auto;border-radius:6px;box-shadow:0 2px 5px rgba(0,0,40,.28)} @ #sheet .dhc.o img{opacity:.42}
@ #sheet .dhc em{position:absolute;left:50%;bottom:-10px;transform:translateX(-50%);display:inline-flex;align-items:center;height:21px;padding:0 7px;border-radius:11px;font:900 13px/1 "Nunito Sans",sans-serif;font-style:normal;white-space:nowrap;background:linear-gradient(#FFE57A,#FFC21C);box-shadow:inset 0 0 0 1px #E3A91E,0 2px 3px rgba(80,40,0,.3);color:#14213D} @ #sheet .dhc em.k{background:#1C9A55;box-shadow:0 0 0 2px #fff;color:#fff;padding:0 6px;height:18px;bottom:-7px} @ #sheet .dx .dh .wn{margin:15px 0 8px!important}
'''
P = 'html:is(#bcA1,#bcB1,#bcC1,#bcD1,#bcI1,#bcJ1,#bcM1,#bcO1,html) body:is(#bcE1,#bcF1,#bcG1,#bcH1,#bcK1,#bcL1,#bcN1,#bcQ1,body) '
css = css.replace('@ .', P + '.').replace('@ #', P + '#')
i = s.rfind('</body>'); s = s[:i] + '<style>/* burncards css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('burncards ok')
