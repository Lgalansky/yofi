# Skill preview (Dec 24, user approved the mock-up): better reasons to collect the cards. A full album pays 500 coins (was 100), each finished row
#  of three pays 50, three spares swap for a pack, the last card is a gold card (about 1 pack in 6, always by the 6th pack without it), and a set
#  runs two weeks. Trading only comes up for the last ordinary card. All coins, no cash: packs are random.
# Usage: python3 build-skill/cardprizes.py in.html out.html   (preview: after startrow.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* cardprizes */' in s: sys.exit('cardprizes already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100]); s = s.replace(a, b)
R("PACK_V = 50, REWARD = 100;", "PACK_V = 50, REWARD = 500, ROW = 50, GOLD = 'sky', SWAP = 3; /* cardprizes */")
# two weeks
R("d.setDate(d.getDate() - ((d.getDay() + 6) % 7)); return d; };\n  const wk = () => monday().toDateString();", "d.setDate(d.getDate() - ((d.getDay() + 6) % 7)); const w = Math.round((d - new Date(2026, 11, 21)) / 6048e5); if (w % 2) d.setDate(d.getDate() - 7); return d; }; // a set runs two weeks, from a Monday\n  const wk = () => monday().toDateString(), lastDay = () => { const e = monday(); e.setDate(e.getDate() + 13); return e.toLocaleDateString('en-AU', { day: 'numeric', month: 'long' }); };")
R("end.setDate(end.getDate() + 7); const ms = end - Date.now()", "end.setDate(end.getDate() + 14); const ms = end - Date.now()")
R("when: 'Starts Monday', k: 'NEXT WEEK'", "when: 'Opens after this one', k: 'NEXT SET'"); R("when: 'In two weeks', k: 'IN TWO WEEKS'", "when: 'Coming later', k: 'COMING LATER'")
R("</span> Weekly set · ${left()}</p>", "</span> ${left()}</p>"); R("<h3>Weekly sets</h3><p class=\"al-t\">A new set opens every Monday. Collect all nine cards in a week for ${REWARD} coins.</p>", "<h3>Card sets</h3><p class=\"al-t\">A new set opens every two weeks. Each row of three pays ${ROW} coins, all nine pay ${REWARD}.</p>")
R("Your finished album moves to Past albums on Monday.", "Your next set opens when this one ends."); R("'<p class=\"al-done\">Album complete · new album on Monday</p>'", "`<p class=\"al-done\">Album complete · next set in ${left().replace(' left', '')}</p>`")
R("`Collect all 9 by Sunday for ${REWARD} coins`", "rowWon ? `Row complete! +${rowWon} coins` : `Collect all 9 by ${lastDay()} for ${REWARD} coins`")
# gold card, rows, trades
R("function offer() { const m = missing(), sp = spares();", "const spareN = () => Object.values(A().dup).reduce((a, n) => a + Math.max(0, n), 0);\n  // a finished row of three pays once\n  function rowPay() { const a = A(); a.rows = a.rows || {}; let n = 0; [0, 1, 2].forEach(r => { if (!a.rows[r] && IDS.slice(r * 3, r * 3 + 3).every(have)) { a.rows[r] = 1; n += ROW; } }); if (n) { S.gems = (S.gems || 0) + n; save(); } return n; }\n  const boom = n => { try { gemExplosion(n, { mid: 1 }); } catch (e) { try { paintGems(); } catch (e2) {} } };\n  function offer() { const m = missing().filter(id => id !== GOLD), sp = spares(); if (m.length !== 1) return null;")
a = s.index("    const first = m.length ? m[Math.floor(Math.random() * m.length)]"); b = s.index("    const res = got.map(id =>", a)
s = s[:a] + """    const any = L => L[Math.floor(Math.random() * L.length)], plain = IDS.filter(id => id !== GOLD), need = m.filter(id => id !== GOLD);
    const first = any(need.length ? need : plain); got.push(first);
    // the gold card: about 1 pack in 6, and always by the 6th pack without it
    const gold = m.includes(GOLD) && ((a.gp || 0) >= 5 || Math.random() < 1 / 6); a.gp = gold ? 0 : (a.gp || 0) + 1;
    got.push(gold ? GOLD : any(plain.filter(id => id !== first))); // never the same card twice in one pack
""" + s[b:]
R("tr = o && missing().length === 1;", "tr = !!o, rowWon = rowPay();")
R("lk.textContent = tr && !full ?", "if (rowWon && !full) boom(rowWon); lk.textContent = tr && !full ?")
R("got.length, o = offer(), done = !missing().length", "got.length, o = offer(), sp3 = spareN() >= SWAP, done = !missing().length")
R("if (!a.got.includes(o.get)) a.got.push(o.get); save(); close();", "if (!a.got.includes(o.get)) a.got.push(o.get); save(); const rw = rowPay(); close(); if (rw) setTimeout(() => boom(rw), 300);")
R("const card = (id, tag, cls = '') => `<span class=\"al-card ${cls}\">", "const card = (id, tag, cls = '') => `<span class=\"al-card ${cls}${id === GOLD ? ' gold' : ''}\">")
R("${NM[o.get]}, the last one you need`", "${NM[o.get]} and will trade`")
# album page
R("<div class=\"al-grid\">${IDS.map(id => have(id) ?", "<div class=\"al-grid rw\">${IDS.map((id, i) => (have(id) ?")
R(": `<span class=\"al-c\">${PAW}<b>${NM[id]}</b></span>`).join('')}</div></div>", ": `<span class=\"al-c${id === GOLD ? ' gold' : ''}\"${id === GOLD ? ' data-gold role=\"button\"' : ''}>${PAW}<b>${id === GOLD ? 'Gold card' : NM[id]}</b></span>`) + (i % 3 === 2 ? `<span class=\"al-rp ${IDS.slice(i - 2, i + 1).every(have) ? 'on' : ''}\"><i class=\"${IDS.slice(i - 2, i + 1).every(have) ? 'ok' : 'gm-coin'}\">${IDS.slice(i - 2, i + 1).every(have) ? '✓' : ''}</i><b>+${ROW}</b></span>` : '')).join('')}</div></div>")
R(": o ? `<button class=\"al-cta\" data-tr>", ": sp3 ? `<button class=\"al-cta\" data-sw>${PACK}<span><b>Swap ${SWAP} for a new pack</b><small>You have ${spareN()} spares</small></span></button>`\n        : o ? `<button class=\"al-cta\" data-tr>")
R("<small>2 cards · At least 1 new</small>", "<small>2 cards inside</small>")
R("window.__albBind = g => {", """window.__albBind = g => { const sw = g.querySelector('[data-sw]'); if (sw) sw.onclick = () => { if (spareN() < SWAP) return; const a = A(); for (let n = 0; n < SWAP; n++) { const k = Object.keys(a.dup).sort((x, y) => a.dup[y] - a.dup[x])[0]; a.dup[k]--; if (a.dup[k] <= 0) delete a.dup[k]; } save(); openPack(); };
    const gd = g.querySelector('[data-gold]'); if (gd) gd.onclick = () => toast('In about 1 pack in 6, always by your 6th');""")
R("a.dup = n >= 8 ? { biscuit: 1 } : {}; a.claimed = 0;", "a.dup = n >= 8 ? { biscuit: 1 } : {}; a.claimed = 0; a.rows = {}; a.gp = 0; [0, 1, 2].forEach(r => { if (n >= r * 3 + 3) a.rows[r] = 1; });")
Z = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) '
i = s.index('</head>')
s = s[:i] + '<style>/* cardprizes css */\n' + Z + '.al-grid.rw{grid-template-columns:1fr 1fr 1fr 52px!important;gap:8px!important;align-items:center}' + Z + ".al-rp{display:flex;flex-direction:column;align-items:center;gap:3px;color:#fff;font:900 16px/1.1 'Nunito Sans',sans-serif}" + Z + '.al-rp i.gm-coin{width:36px;height:36px;font-size:19px}' + Z + '.al-rp i.ok{display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:linear-gradient(#5BD08A,#1E8A4E);box-shadow:0 0 0 3px #fff;font:900 21px/1 "Nunito Sans",sans-serif;font-style:normal;color:#fff}' + Z + '.al-rp b{font-weight:900}' + \
 Z + '.al-c.gold{background:linear-gradient(160deg,#FFE9A0,#E9A81C)!important;border:2px solid #FFF3C4!important;color:#8A5A00!important;cursor:pointer}' + Z + '.al-c.gold b{color:#5A3A00!important;font-size:13px!important;white-space:nowrap}' + Z + '#alp .al-card.gold:not(.dn){background:linear-gradient(#FFF6C9,#FFC928 55%,#E59A0A)!important;box-shadow:0 0 0 3px #fff,0 0 26px 6px rgba(255,205,60,.85)!important}\n</style>\n' + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('cardprizes ok')
