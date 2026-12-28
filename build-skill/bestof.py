"""Jackpot Duels become "Best of Category" (Dec 28, 11:16-11:42, Larry: "Let's just call it best of category", "you choose your category", "Ok" to the pictures, a flat $1 and one star per win). Runs last, after potion.py.
usage: python3 bestof.py in.html out.html
- One jackpot for all seven categories. S.lg.jp keeps a value per category for old code, but they are one number (S.lg.one).
- The page has the pot, seven category tiles and the duel card of the picked category (window.__bcSel).
- Every entry is $1 and every win is 1 star, rematches too. 80c of each entry goes into the pot.
- At midnight the player with the most stars (all categories together) takes 30%; the other 70% is split by stars.
- The photo to beat scores at least 80 in every category, so a quiet category is not an easy one.
- Simulated: the pot, the other players and their stars."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* bestof */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:150]); s = s.replace(a, b)
# ---- one pot
R("jp: Object.fromEntries(CATS8.map(k => [k, Math.round(400 + dayF * (3000 + r2() * 3000))])),", "one: 1, jp: Object.fromEntries(CATS8.map(k => (r2(), [k, BC.pot(dayF)]))),")
R("function lgS() {\n  if (!S.lg", """/* bestof */ const BC = { NM: { night: 'Nature', pets: 'Pets', food: 'Kitchen', travel: 'Travel', fitness: 'Garden', selfie: 'Family', style: 'Home', any: 'Anything' }, KS: ['night', 'pets', 'food', 'travel', 'fitness', 'selfie', 'style'], pot: f => Math.round(120 + f * 900),
  nm: k => BC.NM[k] || 'Category', oth: jp => Math.max(5, Math.round(jp * .6)), top: L => Object.values(L.king || {}).reduce((a, b) => b.n > a.n ? b : a, { h: 'maya.snaps', n: 30 }), sum: L => Object.values(L.you || {}).reduce((a, b) => a + Math.max(0, b || 0), 0),
  share: (jp, y, kn) => y > 0 ? +(jp * ((1 - LG_KING) * y / (BC.oth(jp) + y) + (y > kn ? LG_KING : 0))).toFixed(2) : 0,
  wrap: L => { if (!L || !L.jp || L.jp.__one) return L; const ks = Object.keys(L.jp); let v = L.one ? +L.jp[ks[0]] || 0 : BC.pot((Date.now() - new Date().setHours(0, 0, 0, 0)) / 864e5); const o = {}; Object.defineProperty(o, '__one', { value: 1 }); ks.forEach(k => Object.defineProperty(o, k, { enumerable: true, get: () => v, set: x => { v = x; } })); L.jp = o; L.one = 1; return L; } };
function lgS() {
  if (!S.lg""")
R("    if (window.__jp0 && window.__jp0.d === S.lg.d) S.lg.jp = window.__jp0.jp;\n    save();\n  }\n  return S.lg;", "    if (window.__jp0 && window.__jp0.d === S.lg.d) S.lg.jp = window.__jp0.jp;\n    save();\n  }\n  return BC.wrap(S.lg);")
i = s.index("const lgShare = k =>"); j = s.index("\n", i)
s = s[:i] + "const lgShare = k => { const L = lgS(), y = Math.max(0, L.you[k] || 0), T = BC.sum(L); return T ? +(BC.share(L.jp[k], T, BC.top(L).n) * y / T).toFixed(2) : 0; };" + s[j:]
# ---- $1 in, one star a win, a top photo of 80 or more
R("const LG_STAKES = [1, 2, 5];", "const LG_STAKES = [1];")
R("LG_FEE = LG_STAKES.includes(S.lgStake) ? S.lgStake : 2;", "LG_FEE = 1; S.lgStake = 1;")
R("let LG_FEE = 2,", "let LG_FEE = 1,")
R("st = LG_STAKES.includes(LG_FEE) ? LG_FEE : 2,", "st = 1,")
R("g = won ? (cur === 'cash' ? Math.max(1, Math.round(LG_FEE)) : 1) * (rematch ? 2 : 1) : 0;", "g = won ? 1 : 0;")
R("win: `${(cur === 'cash' ? Math.max(1, Math.round(LG_FEE)) : 1) * (rematch ? 2 : 1)} star${(cur === 'cash' ? LG_FEE : 1) * (rematch ? 2 : 1) > 1 ? 's' : ''}`", "cat: `Best of ${BC.nm(k)}`, win: '1 star'")
R("opt.jp.nm || 'Jackpot Duel'", "opt.jp.nm || opt.jp.cat || 'Best of Category'")
R("const their = P.sc[k], pWin = Math.max(.2, Math.min(.8, .5 + (me.s.total - their) / 30)), won0 = window.__lgWin", "const their = Math.max(80, P.sc[k]), pWin = Math.max(.2, Math.min(.8, .5 + (me.s.total - their) / 30)), won0 = window.__lgWin")
R("cta: 'Rematch · $2', onCta: () => lgPay(() => lgFight(k, P.h, false, true))", "cta: 'Rematch · $1', onCta: () => lgPay(() => lgFight(k, P.h, false, true))")
R("beat you in a Jackpot Duel`", "beat you in Best of ${BC.nm(k)}`")
# ---- the duel's own sheet
R("${LG_IC[k] || '⭐'} ${esc(cn.split(' ')[0])} Jackpot Duel</span>", "${LG_IC[k] || '⭐'} Best of ${BC.nm(k)}</span>")
R("if (!/Jackpot Duel/.test(sh.innerText)) return;", "if (!/Best of/.test(sh.innerText)) return;")
R("const jack = /jackpot/i.test(T(w.querySelector('.pj-t')));", "const jack = /jackpot|best of/i.test(T(w.querySelector('.pj-t')));")
R("[/Jackpot Duel/, ['Your photo vs the trophy holder’s', 'Voters pick the better one', 'Win 1 ⭐ per $1 · stars split the jackpot']]", "[/Best of/, ['Your photo vs the best one in the category', 'Voters pick the better one', 'Every win is 1 ⭐. Most stars takes 30%, stars share the rest']]")
R("|| '<p class=\"stj-ln\">More stars mean a bigger jackpot share.</p>'}`;", "|| '<p class=\"stj-ln\">More stars mean a bigger jackpot share.</p>'}`; sk.classList.toggle('one', sk.children.length === 1);")
# ---- names in lists and results
R("nm: `${T(jp.querySelector('.pr3-k')).split(' ')[0]} Jackpot Duel`", "nm: 'Best of Category'")
R("Jackpot Duel · the ${esc(crownName(k).split(' ')[0])} ribbon", "Best of Category · the ${esc(crownName(k).split(' ')[0])} ribbon")
R("`${n} Jackpot Duel star${n === 1 ? '' : 's'} today`", "`${n} Best of Category star${n === 1 ? '' : 's'} today`")
R("jp: 'Jackpot Duel' }, $m =", "jp: 'Best of Category' }, $m =")
R("jp: 'Jackpot' }[e.kind]} Duel`", "jp: 'Best of Category' }[e.kind]} Duel`")
R("<p>Pick <b>$1, $2 or $5</b> per challenge. <b>80%</b> goes into that category’s daily cash pot.</p>", "<p>Each entry is <b>$1</b>, in any category. <b>80%</b> goes into the one jackpot.</p>")
R("<p>Win <b>1 ⭐ per $1</b> you put in (a $5 win = 5 ⭐). Lose and you keep your stars.</p>", "<p>Every win is <b>1 ⭐</b>. Lose and you keep your stars.</p>")
R("<p>At midnight the 🏆 <b>highest stars</b> in each category wins <b>30%</b> of the pot.</p>", "<p>At midnight the player with the <b>most stars</b> wins <b>30%</b> of the jackpot.</p>")
R("<h2>Jackpot Duels</h2><p>${n ?", "<h2>Best of Category</h2><p>${n ?")
R("<p>Enter your photo · from $1</p>", "<p>Pick a category and enter your photo · $1</p>")
R("<p>Win and get <b>1 ⭐ per $1</b> you entered</p>", "<p>Every win is <b>1 ⭐</b></p>")
R('<div class="js-lb">Today’s jackpots</div>', '<div class="js-lb">Pick a category</div>')
# ---- Games page
R("nm: 'Jackpot Duels', sub: 'A jackpot in every category'", "nm: 'Best of Category', sub: 'One jackpot, seven categories'")
R('<div class="gx-sec"><h2>Jackpot Duels</h2>', '<div class="gx-sec"><h2>Best of Category</h2>')
R("b: HL ? 'You’re in the lead' : `Beat this ${HW[hero.k] || 'photo'}`,", "b: HL ? 'You’re in the lead' : 'One big jackpot',")
R("hero.on ? `Take the lead with ${HN}, then hold it.` : HM ? `Get ${HN} to ${CFG.QUALIFY}, then take the lead.` : 'Add a photo to take it on.', e: 'Pick a duel ›'", "'Pick a category and beat its best photo.', e: 'Pick a category ›'")
# ---- the page
R("function jpSheet(keep) {", "window.__bestOf = k => { window.__bcSel = k || ''; jpSheet(); };\n  function jpSheet(keep) {")
R("<b>${x.hold ? 'You’re in front' : TOPW[x.k]}</b><strong>$${Math.round(x.pot).toLocaleString()}</strong></div>", "<b>${x.hold ? `You lead ${BC.nm(x.k)}` : `Best of ${BC.nm(x.k)}`}</b></div>")
R("const b = page('Jackpot Duels', `<p class=\"jc-sub\">Your best photo against today’s best.</p><p class=\"jc-t\"><span>⏱ Pays at midnight</span></p>${R.map(card).join('')}",
  "if (!R.some(x => x.k === window.__bcSel)) window.__bcSel = R[0].k; const sel = R.find(x => x.k === window.__bcSel), T = BC.sum(L);\n    const b = page('Best of Category', `<p class=\"jc-sub\">Pick your category. Beat its best photo.</p><p class=\"jc-t\"><span>⏱ Pays at midnight</span></p><div class=\"bc-pot\"><b>$${Math.round(L.jp[sel.k]).toLocaleString()}</b><span>${T ? `You have ${T} ⭐ · about ${money(BC.share(L.jp[sel.k], T, BC.top(L).n))} so far` : 'One jackpot for all 7 categories'}</span></div><div class=\"bc-g\" role=\"radiogroup\" aria-label=\"Category\">${BC.KS.map(k => { const x = R.find(r => r.k === k); return `<button type=\"button\" role=\"radio\" aria-checked=\"${k === sel.k}\" data-bc=\"${k}\"><img src=\"${x.img}\" alt=\"\"><b>${BC.nm(k)}</b></button>`; }).join('')}</div>${card(sel)}")
R("Each Jackpot Duel is your photo against the trophy holder’s, and voters pick the better one. Every $1 you win earns 1 ⭐. At midnight each category’s jackpot is split between the stars won that day.", "Your photo goes up against the best one in the category, and voters pick the better one. Each entry is $1 and each win is 1 ⭐, in any category. At midnight the player with the most stars takes 30% of the jackpot. The other 70% is split by stars.")
R("    on('[data-rules]', () => { const t = b.querySelector('.gx-rt');", "    on('[data-bc]', e => { window.__bcSel = e.dataset.bc; jpSheet(1); });\n    on('[data-rules]', () => { const t = b.querySelector('.gx-rt');")
# ---- the morning after
a = s.index("  function settle(O) { S.jpNews = { d: O.d, none: 1 };"); b = s.index("  function show() { const N = S.jpNews;", a)
s = s[:a] + """  function settle(O) { S.jpNews = { d: O.d, none: 1 }; /* first, or painting the wallet pays again */ const y = BC.sum(O), jp = Math.max(BC.pot(1), Math.round(+Object.values(O.jp || {})[0] || 0) * (O.one ? 1 : 0)), K = BC.top(O), me = y > K.n, won = BC.share(jp, y, K.n);
    if (!y) { save(); return; }
    S.cash = +((S.cash || 0) + won).toFixed(2); try { paintWallet(); } catch (e) {}
    const k = Object.keys(O.you).sort((a, b) => O.you[b] - O.you[a])[0], pool = SEED.filter(x => x.src && x.cat === BATTLE_POOL[k]);
    S.jpNews = { d: O.d, k, jp, y, me: me ? 1 : 0, kingH: K.h, kingN: K.n, kingTook: Math.round(jp * LG_KING), won, src: (pool[hsh(K.h) % Math.max(1, pool.length)] || {}).src, shown: 0 }; save(); }
""" + s[b:]
R("king = `<h3 class=\"tp-h\"><span class=\"rf-n\">@${esc(N.kingH)}</span> took ${mo(N.kingTook)}</h3><p class=\"tp-p\">Most stars last night: ${N.kingN} ⭐</p>`;", "king = N.me ? `<h3 class=\"tp-h\">You won the most stars!</h3><p class=\"tp-p\">That’s ${mo(N.kingTook)} of it: 30% of the jackpot.</p>` : `<h3 class=\"tp-h\"><span class=\"rf-n\">@${esc(N.kingH)}</span> took ${mo(N.kingTook)}</h3><p class=\"tp-p\">Most stars last night: ${N.kingN} ⭐</p>`;")
R("title: `${nm[0].toUpperCase() + nm.slice(1).toLowerCase()} Jackpot`,", "title: 'Best of Category',")
R("cta: 'Play today’s · from $1', go: () => { try { goCash(); } catch (e) {} try { lgCat(k); } catch (e) {} }", "cta: 'Play today’s · $1', go: () => { try { goCash(); } catch (e) {} try { window.__bestOf(k); } catch (e) {} }")
# ---- start page
R("C8.forEach(k => { jp[k] = Math.round(400 + f * (3000 + r() * 3000)); });", "C8.forEach(k => { r(); jp[k] = Math.round(120 + f * 900); });")
R("  const hold = k => (L.hold && L.hold[k] && L.hold[k].h) || LN[", "  const pot = Math.round(L.one || window.__jp0 ? L.jp[C8[0]] : 120 + (Date.now() - new Date().setHours(0, 0, 0, 0)) / 864e5 * 900);\n  const hold = k => (L.hold && L.hold[k] && L.hold[k].h) || LN[")
R("</g></svg>Today’s jackpots</h2><p>Real players · Winners paid at midnight</p>", "</g></svg>Best of Category</h2><p>Pick your category · <b class=\"bc-lp\">$' + pot.toLocaleString() + '</b> jackpot at midnight</p>")
R("Object.keys(TH).sort((a, b) => L.jp[b] - L.jp[a]).map(", "['night', 'pets', 'food', 'travel', 'fitness', 'selfie', 'style'].filter(k => TH[k]).map(")
R("aria-label=\"${NM[k][1]} Jackpot Duel, $${Math.round(L.jp[k]).toLocaleString()}. Add your ${NM[k][1]} photo\"", "aria-label=\"Best of ${NM[k][1]}. Add your ${NM[k][1]} photo\"")
R("<small>💰 Jackpot Duel</small><span class=\"ljp-big\"><b>$${Math.round(L.jp[k]).toLocaleString()}</b><i class=\"ljp-st\">🏆 <u>★</u> ${lead}</i></span><em class=\"ljp-sub\">Pays at midnight</em><span class=\"ljp-go\">Add your ${NM[k][1]} photo</span></span></button>`; }).join('') + '</div>';", "<small>💰 Best of ${NM[k][1]}</small><span class=\"ljp-big\"><i class=\"ljp-st\">🏆 <u>★</u> ${lead}</i></span><em class=\"ljp-sub\">to beat today</em><span class=\"ljp-go\">Add your ${NM[k][1]} photo</span></span></button>`; }).join('') + '</div>';")
# ---- look
P = 'html:is(#phA,#phB,#phC,#phD,#phI,html) body:is(#phE,#phF,#phG,#phH,#phJ,body) '
css = '\n'.join(P + r for r in ['.gx-pg .bc-pot{text-align:center;margin:8px 0 12px}', ".gx-pg .bc-pot b{display:block;font:900 58px/1 Fraunces,Georgia,serif;font-variation-settings:'opsz' 9;color:#FFC928;text-shadow:0 1px 0 #DB8E00,0 2px 0 #D08000,0 3px 0 #B06800,0 5px 7px rgba(90,50,0,.35)}",
  '.gx-pg .bc-pot span{display:block;margin-top:6px;font:900 16px/1.2 "Nunito Sans",sans-serif;color:#0B1550}', '.gx-pg .bc-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px 9px;margin:0 0 15px}',
  '.gx-pg .bc-g button{position:relative;display:block;min-width:0;margin:0;padding:0;border:0;border-radius:15px;background:#fff;box-shadow:0 0 0 1.5px #EBD9B4,0 2px 5px rgba(20,30,70,.14);cursor:pointer}', '.gx-pg .bc-g button[aria-checked="true"]{box-shadow:0 0 0 3.5px #2457E6,0 4px 9px rgba(20,40,110,.3)}',
  '.gx-pg .bc-g button[aria-checked="true"]::after{content:"✓";position:absolute;right:-6px;top:-7px;display:grid;place-items:center;width:22px;height:22px;border:2.5px solid #fff;border-radius:50%;background:#2457E6;color:#fff;font:900 13px/1 "Nunito Sans",sans-serif}',
  '.gx-pg .bc-g img{display:block;width:100%;height:58px;object-fit:cover;border-radius:15px 15px 0 0}', ".gx-pg .bc-g b{display:block;padding:6px 2px 8px;text-align:center;font:900 15px/1 Fraunces,Georgia,serif;font-variation-settings:'opsz' 9;color:#0B1550}",
  '#sheet .stj-panel .sk-row.one{display:flex!important;justify-content:center!important}', '#sheet .stj-panel .sk-row.one>button{flex:0 0 46%!important}', '#landing .bc-lp{font-weight:900;color:#1E8A4E}'])
i = s.rfind('</body>'); s = s[:i] + '<style>/* bestof css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('bestof ok')
