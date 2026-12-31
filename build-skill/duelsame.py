"""All duels look the same (Dec 31, 16:06, Larry: "Check all duels are consistent if this is better"). Runs after duelpolish.py.
usage: python3 duelsame.py in.html out.html
- Challenge a Friend uses the same entry card as the other duels.
- Every title ribbon in the app is his ribbon, with the same sturdy lettering (through satin.py's one place).
- One VS badge everywhere: the round coral one. Three kinds before.
- Voting, points and result screens: photo cards stand clear of the edges, white name strip, same buttons as the entry card.
- Judge Duel's ten pairs: gold edge, "Win 200 coins" heading, no "· coins" in the title.
- Bug: the rival's name on a Poison or Reverse card broke off into a grey pill (a style from the Pairs list landed on it)."""
import sys, re
s = open(sys.argv[1], encoding='utf8').read()
if '/* duelsame */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# ---- his ribbon everywhere ----
i = s.index('ribbon: t => { const f = Math.min(134'); j = s.index('return `<img src="', i) + len('return `<img src="'); k = s.index('"', j); url = s[j:k]; assert url.startswith('data:image/webp')
s = s[:j] + '${D2.rb}' + s[k:]; R('ribbon: t => { const f = Math.min(134', "/* duelsame */ rb: '" + url + "', ribbon: t => { const f = Math.min(134")
R("src = () => (window.__LVA || {}).ribbon; let n = 0;", "src = () => (window.__D2 || {}).rb || (window.__LVA || {}).ribbon; let n = 0;")
R("Math.min(33.5, 20 * 232 / w)", "Math.min(v.closest('#gb') ? 32 : 40, 20 * 236 / w)")  # the voting screens keep a coin or $ badge beside the title
R("`M${W * .1645} 58.4Q${W / 2} 19.4 ${W * .8355} 58.4`", "`M${W * .1} 58.6Q${W / 2} 31 ${W * .9} 58.6`")
# ---- Challenge a Friend on the shared card ----
R("if (/^dxk-(pd|jd|pr)$/.test(o.cls || '')) return DX2(o);", "if (/^dxk-(pd|jd|pr|fr)$/.test(o.cls || '')) return DX2(o);")
R("const gems = o.toggle ? DXC() === 'gems' : false, K = o.cls.slice(4),", "const fr = o.cls === 'dxk-fr', gems = fr ? o.goCls === 'gold' : o.toggle ? DXC() === 'gems' : false, K = o.cls.slice(4), cat = fr ? ((o.right.match(/dx-chg cat\">([^<]*)</) || [])[1] || '').replace(/[^\\p{L} ]/gu, '').trim() : '',")
R("const pl = sc ? sc.textContent.trim()", "t.content.querySelectorAll('.ff-b').forEach(x => x.remove()); const pl = sc ? sc.textContent.trim()")
R("(/class=\"wq\"/.test(fr.innerHTML) ?", "(/class=\"(wq|ff-q)\"/.test(fr.innerHTML) ?")
R("pr: 'Match more pairs than your rival.' }[K];", "pr: 'Match more pairs than your rival.', fr: 'Voters pick. Your friend joins free.' }[K];")
R("cta = gems ? `Enter for ${o.coin.fee} coins`", "cta = fr ? `${D2.wa}Invite for ${gems ? o.sel + ' coins' : '$' + o.sel}` : gems ? `Enter for ${o.coin.fee} coins`")
R("L.who ? (L.ed ?", "fr ? `<button type=\"button\" data-dxme>Change photo</button>` : L.who ? (L.ed ?")
R("hid && !lk ? '<span class", "fr ? (cat && cat !== 'Any' ? `<span class=\"fnd\">Any ${cat.toLowerCase()} photo</span>` : '') : hid && !lk ? '<span class")
R("data-dxcur2=\"gems\">${D2.coin}Coins", "data-dxcur${fr ? '' : 2}=\"gems\">${D2.coin}Coins"); R("data-dxcur2=\"cash\">${D2.note}Cash", "data-dxcur${fr ? '' : 2}=\"cash\">${D2.note}Cash")
R("${gems ? '' : `<div class=\"du2-st\"", "${gems && !fr ? '' : `<div class=\"du2-st\""); R("data-dxs=\"${x.v}\"><b>${x.lab}</b><small>${String(x.sub).replace(/\\.00\\b/, '')}</small></button>`).join('')}</div>`}\n      ${!gems &&", "data-dxs=\"${x.v}\"><b>${fr && gems ? x.v + D2.coin : x.lab}</b><small>${String(x.sub).replace(/\\.00\\b/, '')}</small></button>`).join('')}</div>`}\n      ${!gems &&")
R("return D2.card(`k-${K}${gems ? ' co' : ' ca'}`", "return D2.card(`k-${K}${gems ? ' co' : ' ca'}${fr && gems ? ' ca' : ''}`")
R("/* duelsame */ rb: '", "/* duelsame */ wa: '<svg class=\"du2-wa\" viewBox=\"0 0 32 32\" aria-hidden=\"true\"><path d=\"M16 3.500A12.300 12.300 0 0 0 5.500 22.200L3.800 28.300l6.300-1.600A12.300 12.300 0 1 0 16 3.500z\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.800\" stroke-linejoin=\"round\"/><path d=\"M11.300 9.800c.5-.5 1.300-.4 1.600.2l1 2.100c.2.400.1.900-.2 1.200l-.8 1c.9 1.900 2.300 3.200 4.200 4l1-1c.3-.3.800-.4 1.200-.2l2.100 1c.600.300.700 1.100.2 1.600-1.300 1.500-3 1.700-5 .800-2.800-1.200-4.900-3.300-6-6-.8-1.900-.6-3.500.7-4.700z\" fill=\"currentColor\"/></svg>', rb: '")
# ---- Best of Category: the entry screen on the shared card ----
i = s.index('  openSheet(`<div class="pj">\n    <div class="pj-top"><span class="pj-t">${LG_IC[k]'); e = '<button class="link pj-how" id="pjHow">How it works</button></div>`);'; j = s.index(e, i) + len(e); assert j - i < 2500, j - i
s = s[:i] + r"""  const D = window.__D2, DCI = window.__DC, chg = (m, n) => `<span class="fnd">⭐ ${n} win${n === 1 ? '' : 's'}</span>`, th = '@' + esc(near.h);
  openSheet(D.card('k-jp ca', `Best of ${BC.nm(k)}`, `<h3 class="du2-w $">${D.st('l')}<span>Jackpot</span><b id="pjPot">$${Math.round(pot).toLocaleString()}</b>${D.note}${D.st('r')}</h3><p class="du2-l">The top 10 share it in ${dayLeft()}.</p>
    ${D.pair(me ? `<img src="${me.src}" alt=""><em class="du2-sc">${me.s.total}</em>` : '<span class="du2-pl">+</span>', `<img src="${theirs}" alt="">`, 'You', th.length > 9 ? `<small>${th}</small>` : th, chg(1, sr.y), chg(0, ts))}
    <div class="du2-sf jp"><b>⭐</b><p>${sr.on ? starLine : `Win ${sr.need}${sr.y ? ' more' : ''} to reach the top 10.<br>Each win is 1 star.`}</p></div>
    ${mine && cash && !S.minor && LG_STAKES.length > 1 ? `<div class="du2-st">${LG_STAKES.map(v => `<button type="button" class="${v === LG_FEE ? 'on' : ''}" data-sk="${v}"><b>$${v}</b><small>Win ${v} ⭐</small></button>`).join('')}</div>` : ''}
    ${mine && cash ? `<p class="du2-dc"><img src="${DCI.IM.psn}" alt="Poison"><img src="${DCI.IM.rev}" alt="Reverse"><span>You both get these cards</span></p>` : ''}
    <div class="du2-row"><span>${cash ? D.note : D.coin}Balance ${cash ? money(S.cash || 0) : (S.gems || 0).toLocaleString('en-US')}</span><button type="button" data-d2how>${D.q}How to play</button></div>
    ${S.minor ? '<p class="du2-l">Cash jackpots are 18+</p>' : `<button type="button" class="du2-go ${mine ? (cash ? 'green' : 'gold') : low ? 'gold' : 'blue'}" id="lgQuick">${mine ? (cash ? (free ? 'Enter free 🎟️' : 'Enter for $' + LG_FEE) : `Enter for ${LG_COIN} coins`) : low ? `Improve ${esc(alName(low))} to ${CFG.QUALIFY}` : `Add a ${esc(BC.nm(k).toLowerCase())} photo`}</button>`}
    <div class="dx-rvrow du2-ov" hidden></div><div class="du2-ov du2-how" hidden><h4>How to play</h4><ol><li>Your photo meets the best one in ${BC.nm(k)}.</li><li>Voters pick. Each win is 1 star.</li><li>At midnight the top 10 for stars share the jackpot.</li></ol><button type="button" class="du2-ok" data-d2how>Got it</button></div>`), { full: true, cover: true });
  document.querySelector('#sheetBody .du2-x').onclick = () => closeSheet();""" + s[j:]
R("  $('#pjHow').onclick = lgRulesSheet;\n  const q = $('#lgQuick'); if (q) q.onclick", "  if ($('#pjHow')) $('#pjHow').onclick = lgRulesSheet;\n  const q = $('#lgQuick'); if (q) q.onclick")
R("f ? 'Your rival' : nmT(e), can2", "f ? 'Your rival' : (n => n.length > 9 ? `<small>${n}</small>` : n)(nmT(e)), can2")
# ---- cash wins: his notes ----
i = s.index("  const cash = '<svg class=\"w3-ic\""); j = s.index("</svg>';", i) + len("</svg>';"); s = s[:i] + "  const cash = `<img class=\"w3-ic\" src=\"${window.__D2.note.match(/src=\"([^\"]+)/)[1]}\" alt=\"\">`;" + s[j:]
# ---- Judge Duel's ten pairs ----
R("""<h2 class="qs2-t">🎯 Judge Duel${pr ? ' <small>· coins</small>' : ''}</h2>
    <div class="qs2-prize"><small>🏆 Winner gets</small><b>${prize}</b></div>""", """<h2 class="qs2-t">🎯 Judge Duel</h2>
    <div class="qs2-prize"><small>Win</small><b>${pr ? QS_COIN_PAY[0] : String(prize).replace(/\\.00$/, '')}</b>${pr ? '<small>coins</small>' : ''}${pr ? window.__D2.coin : window.__D2.note}</div>""")
R("ribbon(coin ? 'Judge Duel · coins' : 'Judge Duel')", "ribbon('Judge Duel')")
A = 'html:is(#dzA,#dzB,#dzC,#dzD,#dzE,#dzF,html) body:is(#dzG,#dzH,#dzI,#dzJ,#dzK,#dzL,body) '
F = 'font-family:Fraunces,Georgia,serif!important;font-variation-settings:"opsz" 20!important;font-weight:900!important;'
VSB = 'content:"VS";display:grid;place-items:center;box-sizing:border-box;width:59px;height:59px;border-radius:50%;border:3.500px solid #fff;background:radial-gradient(circle at 50% 32%,#FF6A55,#FB4E3C);box-shadow:0 3px 8px rgba(120,30,10,.35);color:#fff;padding:0 2px 2px 0;font-style:italic;font-size:28px;line-height:1;letter-spacing:-.5px;' + F
GOLD = 'color:#061750!important;text-shadow:none!important;background:linear-gradient(#FFF0A6 0,#FFDF5C 10%,#FFD02E 34%,#FFBC0E 68%,#FBAA02)!important;box-shadow:inset 0 0 0 1.800px #D98A08,inset 0 3px 1px rgba(255,255,255,.55),inset 0 -4.500px 0 #C67503,0 5px 8px -2px rgba(110,65,0,.42)!important;'
GREEN = 'color:#fff!important;text-shadow:none!important;background:linear-gradient(#8FE3AE 0,#52C980 10%,#33B269 40%,#1E9350)!important;box-shadow:inset 0 0 0 1.800px #177240,inset 0 3px 1px rgba(255,255,255,.4),inset 0 -4.500px 0 #125B31,0 5px 8px -2px rgba(10,70,35,.45)!important;'
BLUE = 'color:#fff!important;text-shadow:none!important;background:linear-gradient(#7FB0FF 0,#3F7EFF 10%,#1657F0 45%,#0A3FCC)!important;box-shadow:inset 0 0 0 1.800px #0A35AE,inset 0 3px 1px rgba(255,255,255,.4),inset 0 -4.500px 0 #082B92,0 5px 8px -2px rgba(10,40,130,.45)!important;'
BT = F + 'border:0!important;border-radius:33px!important;letter-spacing:-.5px!important;'
r = [('svg.satin>text', 'font-variation-settings:"opsz" 20;stroke:#fff;stroke-width:.4px'),
 ('#sheet #gb .pvs', 'visibility:hidden!important'), ('#sheet #gb .pph::after', VSB + 'position:absolute;z-index:3;left:50%;top:49%;transform:translate(-50%,-50%)'), ('#sheet #gb .pph.fly::after', 'opacity:0'),
 ('#coach .qs2-vs svg', 'display:none!important'), ('#coach .qs2-vs', 'width:59px!important;height:59px!important;border:0!important;background:none!important;box-shadow:none!important'), ('#coach .qs2-vs::after', VSB),
 ('#sheet .pds-vs svg', 'display:none!important'), ('#sheet .pds-vs', 'width:59px!important;height:59px!important;margin-left:-29.500px!important;top:62px!important'), ('#sheet .pds-vs::after', VSB),
 ('#sheet #gb .pph figure', 'width:46%;padding:calc(var(--u)*19) calc(var(--u)*19) 0;background:#fff;border-radius:calc(var(--u)*32);box-shadow:0 1px 2px rgba(70,45,5,.18),0 9px 15px -4px rgba(70,45,5,.36)'), ('#sheet #gb .pph .me', 'left:2.600%;transform:rotate(-4deg)'), ('#sheet #gb .pph .th', 'right:2.600%;transform:rotate(4deg)'), ('#sheet #gb .pph figure>img', 'border-radius:calc(var(--u)*18)'), ('#sheet #gb .pph .win', 'box-shadow:0 0 0 calc(var(--u)*10) #FFC928,0 6px 18px rgba(120,70,0,.45)'),
 ('#sheet #gb .pph figcaption,X', ''), ('#sheet #gb .pcl span b', 'position:static!important;display:inline!important;min-width:0!important;padding:0!important;border-radius:0!important;background:none!important;box-shadow:none!important;color:#061750!important;font:inherit!important'),
 ('#sheet #gb .pdu .pgo', GOLD), ('#sheet #gb .pdu #gbCash', BT + GREEN),
 ('#sheet .pds .pds-b', BT + BLUE), ('#sheet .pds .pds-b.cash', GREEN), ('#sheet .pds .pds-b.coin', GOLD), ('#sheet .pds .pds-b::before', 'display:none!important'),
 ('#sheet .pds', 'border:4px solid #F8B51B!important;background:radial-gradient(120% 70% at 50% 45%,#FFF9EB,#FDF1DB)!important;box-shadow:0 0 0 1px rgba(190,120,0,.35),0 12px 26px rgba(5,20,90,.35)!important'), ('#sheet .pds .pds-f', 'border-radius:12px!important;padding:7px 7px 8px!important;transform:rotate(-4deg)!important'), ('#sheet .pds .pds-s.pdr .pds-f', 'transform:rotate(4deg)!important'), ('#sheet .pds .pds-f img,X', ''), ('#sheet .pds .pds-s.pdr strong', 'color:#7A2BE0!important'),
 ('#sheetBody .jc .jc-b', BT + 'font-size:24px!important;min-height:60px!important;'), ('#sheetBody .jc .jc-b.jcc', GREEN), ('#sheetBody .jc .jc-b.jcg', GOLD), ('#sheetBody .jc .jc-b.jcf', BLUE), ('#sheetBody .jc .jc-cr', 'top:-16px!important;bottom:auto!important;left:-14px!important;right:auto!important'),
 ('#coach #wpGo', BT + BLUE), ('#coach #wpGo::before', 'display:none!important'), ('#coach #wpGo::after', 'display:none!important'),
 ('#coach .cpr.qs2.dst', 'border:4px solid #F8B51B!important;background:radial-gradient(120% 70% at 50% 45%,#FFF9EB,#FDF1DB)!important;box-shadow:0 0 0 1px rgba(190,120,0,.35),0 12px 26px rgba(5,20,90,.35)!important'),
 ('#coach .qs2-prize', 'display:flex!important;align-items:center!important;justify-content:center!important;gap:5px!important'), ('#coach .qs2-prize small', F + 'font-size:29px!important;line-height:1!important;color:#061750!important;letter-spacing:-.6px!important;text-transform:none!important'), ('#coach .qs2-prize b', F + 'font-size:41px!important;line-height:1!important;color:#0F3FE0!important;text-shadow:0 1px 0 #0A30BC,0 2px 0 #0829A2,0 3px 4px rgba(10,40,150,.28)!important;-webkit-text-stroke:.6px #0F3FE0'), ('#coach .qs2-prize img', 'width:auto!important;height:32px!important;margin:0 0 0 2px!important;border-radius:0!important'),
 ('#coach .cpr.qs2.dst .qs2-p button', 'border-radius:12px!important;padding:7px!important'), ('#coach .cpr.qs2.dst .qs2-p button>img', 'border-radius:7px!important')]
css = ''.join(A + x + '{' + y + '}' for x, y in r if y and ',X' not in x)
P = 'html:is(#d2A,#d2B,#d2C,html) body:is(#d2D,#d2E,#d2F,body) #sheet#sheet .du2.du2 '
css += P + '.du2-pl{font:900 74px/1 "Nunito Sans",sans-serif!important;color:#1E5CF0!important}' + P + '.du2-ph>b small{font-size:17px;line-height:26px;letter-spacing:-.3px}' + P + '.du2-sf.jp{margin-top:12px;padding:9px 12px;gap:13px}' + P + '.du2-sf.jp b{font-size:30px;line-height:1}' + P + '.du2-sf.jp p{font-size:16.500px}' + P + '.du2-go.blue{' + BLUE + '}'
css += P + '.du2-wa{width:29px;height:29px;margin:0 9px -4px 0}' + P + '.du2-st b .du2-ci{position:static;display:inline-block;width:23px;height:23px;margin:0 0 -3px 5px;vertical-align:baseline}'
i = s.rindex('</body>'); s = s[:i] + '<style>/* duelsame */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('duelsame ok')
