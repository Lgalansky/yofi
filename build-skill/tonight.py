# Skill preview (Dec 23, user approved the mock-ups): "Tonight" on Games, a schedule of three games every night, in the player's own time.
#  8 PM Daily Free Roll (free) · 9 PM Crowd Championship ($5) · 10 PM Streak Championship ($5). It replaces the big Free Roll card and the
#  Hourly Championships section. Every button opens that game's own page. Championships: buy your spot ahead, one run, results when it ends,
#  money back if you never got to play. A new day opens with a pop-up (after "While you were away"): the day's theme and tonight's games.
#  The Free Roll day now runs 8 PM to 8 PM local time (its category used to change at midnight UTC), with a result and coins for 4th to 20th.
#  A photo gets one go in each photo tournament (Free Roll, Photo Knockout, Showdown).
# Usage: python3 build-skill/tonight.py in.html out.html   (preview: after coinplayfix.py)
import sys, re
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* tonight */' in s: sys.exit('tonight already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
FRD = "window.__frD()"
ND = "new Date().toDateString()"

# ---------- the Free Roll day: 8 PM to 8 PM ----------
R("function payCash(amt, what, then) {", """window.__frD = t => new Date((t || Date.now()) + 4 * 36e5).toDateString(); /* tonight */
// one go per photo in each photo tournament; the same picture added again counts as the same photo
const tnKey = p => { const x = String(p.orig || p.src || ''); let h = 7; for (let i = 0; i < x.length; i += Math.max(1, Math.floor(x.length / 400))) h = (h * 31 + x.charCodeAt(i)) | 0; return x.length + '.' + h; };
const tnUsed = (g, p) => { const u = (S.tnUsed || {})[g]; return !!u && (u.includes(p.id) || u.includes(tnKey(p))); };
const tnUse = (g, id) => { const p = (S.photos || []).find(x => x.id === id); if (!p) return; const U = S.tnUsed = S.tnUsed || {}, u = U[g] = U[g] || []; [p.id, tnKey(p)].forEach(k => { if (!u.includes(k)) u.push(k); }); save(); };
const tnFresh = g => fighters().filter(p => !tnUsed(g, p));
window.__tnUse = tnUse; window.__tnUsed = tnUsed;
const tnNeedNew = g => { if (!fighters().length) { gsNeedPhoto(); return; } window.__tnNew(g); };
function payCash(amt, what, then) {""")
L = s.split('\n'); a = next(i for i, l in enumerate(L) if '/* frpage: the Daily Freeroll tournament page */' in l)
n = 0
for i, l in enumerate(L):
    if ND in l and (a - 75 < i < a + 60 or 'S.frEntry' in l or 'S.dt' in l) and 'wmTest' not in l:
        if len(l) > 20000 or i > a + 60 or i < a - 75:   # long shared lines: only the Free Roll parts
            l2 = re.sub(r"(S\.frEntry\.d === |S\.frEntry = \{ d: |const td = |const t = )new Date\(\)\.toDateString\(\)", lambda m: m[1] + FRD, l)
        else: l2 = l.replace(ND, FRD)
        n += l2 != l; L[i] = l2
s = '\n'.join(L); print('free roll day lines', n)
R("    const today = new Date().toDateString(); if (!S.dt", "    const today = window.__frD(); if (!S.dt")
R("CATS[Math.floor(Date.now() / 864e5) % CATS.length]", "CATS[Math.floor((Date.now() + 4 * 36e5 - new Date().getTimezoneOffset() * 6e4) / 864e5) % CATS.length]")
R("if (ms <= 0) return null; const h = Math.floor(ms / 36e5)", "if (ms <= 0) ms += 864e5; const h = Math.floor(ms / 36e5)")
R("${tl ? 'Winners at 8 PM' : 'Next one tomorrow at 8 PM'}", "Winners ${new Date().getHours() < 20 ? 'at' : 'tomorrow'} 8 PM")
R("const mine0", "const mine0", 0)
R("!p.heldBy && fit.includes(p.cat)).slice(0, 4);", "!p.heldBy && fit.includes(p.cat) && !tnUsed('fr', p)).slice(0, 4);")
R("window.__frCat = cat;", "window.__frCat = cat; window.__frUsedUp = () => (S.photos || []).some(p => p.src && !p.heldBy && (FRC[cat()] || []).includes(p.cat) && tnUsed('fr', p));")
R("id: on.dataset.frpick }; save();", "id: on.dataset.frpick }; tnUse('fr', on.dataset.frpick); save();")
R("id: P.id }; window.__frWant = 0;", "id: P.id }; tnUse('fr', P.id); window.__frWant = 0;")
R("id: p.id }; save(); setTimeout(() => { try { toast(`📸 ${alName(p)} is in today’s Free Roll`)", "id: p.id }; tnUse('fr', p.id); save(); setTimeout(() => { try { toast(`📸 ${alName(p)} is in the Free Roll`)")
R("`Got a ${sing || 'photo'} photo?`", "`Got a ${window.__frUsedUp && window.__frUsedUp() ? 'new ' : ''}${sing || 'photo'} photo?`")
R("<li><i>📷</i>Enter one ${sing || 'photo'} photo, free</li>", "<li><i>📷</i>Enter one ${sing || 'photo'} photo, free. Each photo gets one go</li>")

# ---------- Showdown and Photo Knockout: one go per photo ----------
R("openSdRoom(a.id); return; } const me = fighters()[0]; if (!me) { gsNeedPhoto(); return; }", "openSdRoom(a.id); return; } const me = tnFresh('sd').sort((a, b) => judgeRate(b) - judgeRate(a))[0]; if (!me) { tnNeedNew('sd'); return; }")
R("  const F = fighters(), mine = F.slice().sort((a, b) => judgeRate(b) - judgeRate(a))[0], cat = mine.cat || 'any', now = Date.now();", "  const F = tnFresh('sd'), mine = F.slice().sort((a, b) => judgeRate(b) - judgeRate(a))[0], cat = mine.cat || 'any', now = Date.now(); tnUse('sd', mine.id);")
R("  const F = fighters(); if (!F.length) { (toast(`Get a photo to ${CFG.QUALIFY}+ to play. Touch up one now!`), window.__needGo()); return; }", "  const F = tnFresh('sd'); if (!F.length) { tnNeedNew('sd'); return; }")
R("$('#sdAgain').onclick = () => { closeSheet(); openShowdown(); };", "$('#sdAgain').onclick = () => { closeSheet(); setTimeout(sdSheet, 260); };")
R("T.find(x => x.gtd < 100), me = fighters()[0]; if (!t) return; if (!me) { gsNeedPhoto(); return; }", "T.find(x => x.gtd < 100), me = tnFresh('ko')[0]; if (!t) return; if (!me) { tnNeedNew('ko'); return; }")
R("const fitsP = p => fitsTheme(p, th), n = tCount();", "const fitsP = p => fitsTheme(p, th) && !tnUsed('ko', p), n = tCount();")
R("(fitFor(th)[0] || S.photos.filter(fitsP)", "(fitFor(th).filter(fitsP)[0] || S.photos.filter(fitsP)")
R("  const T = { slot: window.__tSlot || null, fee: T_FEE,", "  tnUse('ko', mine.id);\n  const T = { slot: window.__tSlot || null, fee: T_FEE,")

s = s.replace("${tAmt(R0.amt)} + ${R0.gems} coins added", "${tAmt(R0.amt)}${R0.gems ? ` + ${R0.gems} coins` : ''} added")
# last night's jackpot recap: only for players who were in it, and never on top of another pop
R("if (!N || N.none || N.shown || !S.user || !S.tutDone) return;", "if (!N || N.none || N.shown || !(N.won || N.y) || !S.user || !S.tutDone || document.getElementById('dp')) return;")
# ---------- the championships: nightly at 9 and 10 ----------
i = s.index("// ---- hourly judge tournaments: Crowd Championship"); j = s.index("  window.__jc = { sheet: jcSheet", i); J = s[i:j]
def K(a, b, n=1):
    global J
    assert J.count(a) == n, (J.count(a), a[:110]); J = J.replace(a, b)
K("JC_FEE = 2", "JC_FEE = 5"); R("CH_ENTRY = 2, CH_N", "CH_ENTRY = 5, CH_N")
i = s.index("// ---- hourly judge tournaments: Crowd Championship"); j = s.index("  window.__jc = { sheet: jcSheet", i)
K("  const hid = () => chId(), frac = (id, t = Date.now()) => Math.max(0, Math.min(1, (t - id * CH_MS) / CH_MS)), leftMs = id => Math.max(0, (id + 1) * CH_MS - Date.now());",
  """  // a game's id is the hour it starts in; AT is its local start hour, REM covers places on a half-hour clock
  const AT = { crowd: 21, streak: 22 }, REM = () => { const d = new Date(); d.setHours(21, 0, 0, 0); return +d % CH_MS; };
  const jSt = id => id * CH_MS + REM(), jEnd = id => jSt(id) + CH_MS, dayId = (m, k = 0) => { const d = new Date(); d.setDate(d.getDate() + k); d.setHours(AT[m], 0, 0, 0); return Math.floor(+d / CH_MS); };
  const hid = m => Date.now() < jEnd(dayId(m)) ? dayId(m) : dayId(m, 1), leftMs = id => Math.max(0, jEnd(id) - Date.now());
  const frac = (id, t = Date.now()) => Math.max(0, Math.min(1, (t - (jSt(id) - 20 * 36e5)) / (21 * 36e5)));
  const playedN = (m, id, t = Date.now()) => t >= jEnd(id) ? finalN(m, id) : t < jSt(id) ? 0 : Math.floor(fieldN(m, id, t) * Math.min(1, (t - jSt(id)) / CH_MS * 1.1 + .1));
  const hr = t => new Date(t).toLocaleTimeString('en-US', { hour: 'numeric' }), isTmw = id => new Date(jSt(id)).toDateString() !== new Date().toDateString();""")
K("    return m === 'crowd' ? Math.floor(30 + f * (170 + r() * 250)) : Math.floor(6 + f * (30 + r() * 50)); }", "    return m === 'crowd' ? Math.floor(8 + f * (50 + r() * 60)) : Math.floor(6 + f * (40 + r() * 50)); }")
K("const n = t >= (id + 1) * CH_MS ? finalN(m, id) : Math.max(1, fieldN(m, id, t)), F = field(m, id).slice(0, Math.max(0, n - 1));", "const n = t >= jEnd(id) ? finalN(m, id) : Math.max(1, fieldN(m, id, t)), F = field(m, id).slice(0, Math.max(0, playedN(m, id, t) - 1));")
J = J.replace("(id + 1) * CH_MS", "jEnd(id)").replace("new Date(id * CH_MS)", "new Date(jSt(id))")
J = J.replace("hid(), n = ", "hid(m), n = ").replace("const id = hid(m), n = fieldN(m, id), e = E(m)[id], st = e && e.best ? standing(m, id, e.best) : null, W = paidN(m, n);\n    const F = field(m, id).slice(0, Math.max(0, n - 1))",
  "const id = hid(m), n = fieldN(m, id), e = E(m)[id], st = e && e.best ? standing(m, id, e.best) : null, W = paidN(m, n);\n    const lv = Date.now() >= jSt(id), seat = !!(e && e.seat), done = !!(e && e.best), F = field(m, id).slice(0, Math.max(0, playedN(m, id) - 1))")
assert 'lv = Date.now() >= jSt(id)' in J and 'hid()' in J
K("⏱ Ends in ${hm(leftMs(id))} · ${n} entered</div>", "⏱ ${lv ? `Ends in ${hm(leftMs(id))}` : `Starts ${isTmw(id) ? 'tomorrow ' : ''}${hr(jSt(id))}`} · ${n} entered</div>")
K("""<h2 class="jcs-h">${lead ?""", """<h2 class="jcs-h">${done && !lead ? `You’re ${ORD(st.rank)} of ${n}` : seat && !lv ? 'You’re in!' : !lv ? (m === 'crowd' ? 'Pick what the crowd picks' : 'Longest streak wins') : lead ?""")
K("${lead ? 'Play again to stretch your lead.' : `Pick the crowd favourite in ${JC_N} photo pairs.`}", "Pick the crowd favourite in ${JC_N} photo pairs. One run each.")
K("""      <div class="jcs-lb"><div class="jcs-lh">""", """      ${lv ? `<div class="jcs-lb"><div class="jcs-lh">""")
K("Be the first to play this hour</p>'}</div>", "Be the first to play tonight</p>'}</div>` : ''}")
K("""<div class="jcs-pay">${m === 'crowd'""", """<div class="jcs-pay">${done ? `Results at ${hr(jEnd(id))}` : seat && !lv ? `Play any time from ${hr(jSt(id)).replace(/ [AP]M/, '')} to ${hr(jEnd(id))}` : m === 'crowd'""")
K("""<button class="btn block pj-go" id="jcsGo">${e && e.best ? 'Play again' : 'Play'} · $${JC_FEE}</button></div>`);
    $('#jcsGo').onclick = () => { closeSheet(); jcPay(m); }; };""", """<button class="btn block pj-go ${seat || done ? 'tn-blue' : ''}" id="jcsGo">${done || (seat && !lv) ? 'Keep voting' : seat ? 'Play now' : `${lv ? 'Play' : 'Enter'} · $${JC_FEE}`}</button></div>`);
    $('#jcsGo').onclick = () => { closeSheet(); if (done || (seat && !lv)) { go('judge'); return; } if (seat) { setTimeout(() => jcRun(m, id), 260); return; } jcPay(m); }; };""")
k0 = J.index("  function jcPay(m) {"); k1 = J.index("\n", k0)
J = J[:k0] + """  function jcPay(m) { if (S.geoBlock) { toast('Cash contests aren’t available in your state'); return; }
    payCash(JC_FEE, 'The ' + M[m].nm, () => { const id = hid(m), L = E(m), e = L[id] = L[id] || { runs: 0 }; e.seat = 1; save(); if (window.__gxMount) window.__gxMount(); setTimeout(() => { if (Date.now() >= jSt(id)) jcRun(m, id); else jcSheet(m); }, 320); }); }""" + J[k1:]
K("`You’re ${ORD(st.rank)} of ${st.n} so far`", "`${ORD(st.rank)} of ${st.n} so far`")
K("`In the money · about ${prTxt(pz)} if it holds`", "`About ${prTxt(pz)} if it holds`")
K("Close votes score 2 · your best run this hour counts", "Close votes score 2 · make it count")
J = J.replace("jcDone(m, id, { sc", "window.__jcRunning = 0, jcDone(m, id, { sc").replace("function jcRun(m, id) { const P", "function jcRun(m, id) { window.__jcRunning = 1; const P")
K("me.k = fieldN(m, id);", "me.k = playedN(m, id);")
K("sub: `Ends in ${hm(leftMs(id))} · your best ${m === 'crowd' ? 'score' : 'locked run'} counts`", "sub: `Results at ${hr(jEnd(id))}`")
K("go: { t: `Play again · $${JC_FEE}`, fn: () => { closeSheet(); jcPay(m); } }, link: grBack() });\n    try {", "go: { t: 'Keep voting', fn: () => { closeSheet(); go('judge'); } }, link: { t: 'See tonight’s games', fn: () => { closeSheet(); go('gallery'); } } });\n    try { document.querySelectorAll('#sheetBody .gr button').forEach(b => { if (b.textContent.trim() === 'Keep voting') b.classList.add('tn-blue'); });")
K("go: { t: `Play this hour · $${JC_FEE}`,", "go: { t: `Tomorrow · $${JC_FEE}`,")
K("{ const id = +k; if (!e.best) continue;", """{ const id = +k;
      if (e.seat && !e.best && !e.paid && !window.__jcRunning) {
        if (now >= jEnd(id)) { e.paid = e.shown = 1; S.cash = +((S.cash || 0) + JC_FEE).toFixed(2); save(); try { paintWallet(); } catch (x) {} toast(`You missed the ${M[m].nm}. Your $${JC_FEE} is back.`); }
        else if (now >= jSt(id) && !e.live && !busy && !(window.__mrBusy && window.__mrBusy())) { e.live = 1; save(); jcSheet(m); return; } }
      if (!e.best) continue;""")
K("<small>Every hour</small>", "<small>Every night</small>")
J = J.replace("// ---- hourly judge tournaments:", "// ---- nightly judge tournaments:")
J += "  window.__jcT = { hid, dayId, jSt, jEnd, E, M, fieldN, pot, hr, FEE: JC_FEE, standing, ORD, sheet: m => jcSheet(m), final: (m, id) => jcFinal(m, id) };\n"
s = s[:i] + J + s[j:]
R("'🕑 ' + x.replace(/^Ends in\\s+/i, '') + ' left'", "'🕑 ' + (/^Ends in/i.test(x) ? x.replace(/^Ends in\\s+/i, '') + ' left' : x)")
R("o.lb.insertAdjacentHTML('beforeend', '<div class=\"jcs-r stt-me\">", "if (!o.lb.querySelector('.jcs-r.me')) o.lb.insertAdjacentHTML('beforeend', '<div class=\"jcs-r stt-me\">")
R("'Every hour · top of the schedule'", "'Every night at 9 PM'")
s = s.replace("Unlocks Hourly Championships", "Unlocks tournaments").replace("Hourly Championships and the Finals", "Tournaments and the Finals")

# ---------- Games: the Tonight card ----------
R(": CP + DTC + (window.__wmCard", ": CP + window.__tnCard() + (window.__wmCard")
R("const ORDER = [1, 0, 2, 3];", "const ORDER = [1, 0, 2];")
R("  window.__gxMy = mySheet; window.__gxJps = jpSheet;", "  window.__gxMy = mySheet; window.__gxJps = jpSheet; window.__gxMount = () => { try { mount(); } catch (e) {} };")
R("  const DB_LAST = S.lastSeen || 0,", "  window.__dbLast = S.lastSeen || 0; const DB_LAST = S.lastSeen || 0,")

JS = r"""
/* tonight */
(() => {
  const T = () => window.__jcT, FN = () => (window.__frN ? window.__frN() : 50), at8 = () => { const d = new Date(); d.setHours(20, 0, 0, 0); return +d; };
  const left = ms => { const m = Math.max(1, Math.ceil(ms / 6e4)), h = Math.floor(m / 60); return h ? `${h}h ${m % 60}m` : `${m}m`; };
  const phase = () => { const h = new Date().getHours(); return h < 20 ? 'before' : h < 21 ? 'eight' : h < 23 ? 'live' : 'over'; };
  const dayVotes = () => { const d = window.__frD(); if (!S.dt || S.dt.d !== d) { S.dt = { d, b: S.votes || 0 }; save(); } return Math.max(0, (S.votes || 0) - S.dt.b); };
  const frIn = () => !!(S.frEntry && S.frEntry.d === window.__frD());
  const NOW = () => new Date().toDateString();
  const btn = (k, t, c) => `<button class="tn-b ${c}" data-tn="${k}">${t}</button>`, inn = (k, t) => `<button class="tn-in" data-tn="${k}">${t}</button>`;
  const row = (h, nm, sub, b, c) => `<div class="tn-r ${c || ''}"><div class="tn-t"><b>${h}</b><small>PM</small></div><div class="tn-m"><b>${nm}</b><span>${sub}</span></div>${b}</div>`;
  function frRow() { const ph = phase();
    if (ph === 'eight' || ph === 'live') return row(8, 'Daily Free Roll', 'Winners are in', btn('win', 'See', 'b'), 'tn-dn');
    const c = window.__frCat ? window.__frCat() : 'Pets', dv = dayVotes(), N = FN();
    if (!frIn()) return row(8, 'Daily Free Roll', `<u>$100</u> · ${c}`, btn('fr', 'Free entry', 'b s'), ph === 'before' ? 'tn-nx' : '');
    return row(8, 'Daily Free Roll', dv >= N ? `<u>$100</u> · ${c}` : `${N - dv} more vote${N - dv === 1 ? '' : 's'} to qualify`, dv >= N ? inn('fr', 'You’re in ✓') : btn('fr', 'View', 'b'), ph === 'before' ? 'tn-nx' : ''); }
  function chRow(m, h) { const J = T(), over = phase() === 'over', id = J.dayId(m, over ? 1 : 0), e = J.E(m)[id], now = Date.now(), st = J.jSt(id), en = J.jEnd(id), n = J.fieldN(m, id), nm = m === 'crowd' ? 'Crowd<br>Championship' : 'Streak<br>Championship', pot = `<u>$${J.pot(n).toLocaleString()}</u> prize`;
    const live = now >= st && now < en, next = !over && (live || (h === 9 && phase() === 'eight'));
    if (now >= en) return row(h, nm, e && e.best ? 'Winners are in' : 'Finished', e && e.best ? btn('fin:' + m, 'See', 'b') : '', 'tn-dn');
    if (live) return row(h, nm, `${pot} · ends ${J.hr(en).replace(' PM', '')}`, e && e.best ? inn(m, `You’re ${J.ORD(J.standing(m, id, e.best).rank)}`) : btn(m, e && e.seat ? 'Play' : '$' + J.FEE, e && e.seat ? 'b' : 'g'), 'tn-nx');
    return row(h, nm, `${pot}, growing`, e && e.seat ? inn(m, 'You’re in ✓') : btn(m, '$' + J.FEE, 'g'), next ? 'tn-nx' : ''); }
  function head() { const ph = phase(), J = T(), now = Date.now();
    if (ph === 'before') return `Starts in <i>${left(at8() - now)}</i>`; if (ph === 'eight') return `Next in <i>${left(J.jSt(J.dayId('crowd')) - now)}</i>`; if (ph === 'live') return '<i class="tn-dot">●</i> Live now';
    return `Starts in <i>${left(at8() + 864e5 - now)}</i>`; }
  window.__tnCard = () => `<div class="gx-tn"><div class="tn-h"><b>${phase() === 'over' ? 'Tomorrow' : 'Tonight'}</b><em>${head()}</em></div>${frRow()}${chRow('crowd', 9)}${chRow('streak', 10)}</div>`;
  setInterval(() => { try { const c = document.querySelector('#gallery .gx-tn'); if (!c) return; const h = window.__tnCard(); if (c._h !== h) { const t = document.createElement('div'); t.innerHTML = h; const n = t.firstChild; n._h = h; c.replaceWith(n); } } catch (e) {} }, 1000);
  const act = k => { if (k === 'fr') window.__frPage(); else if (k === 'win') winners(); else if (k.startsWith('fin:')) { const m = k.slice(4); T().final(m, T().dayId(m)); } else T().sheet(k); };
  document.addEventListener('click', e => { const r = e.target.closest && e.target.closest('.gx-tn .tn-r, #dp .tp-r'); if (!r) return; const b = r.matches('.tp-r') ? r : r.querySelector('[data-tn]'); if (!b) return; e.preventDefault(); e.stopPropagation();
    const k = b.dataset.tn; if (r.matches('.tp-r')) { shut(); setTimeout(() => act(k), 280); } else act(k); }, true);

  // ---- one pop in the "While you were away" frame
  const shut = () => { const d = document.getElementById('dp'); if (d) { d.classList.add('out'); setTimeout(() => d.remove(), 240); } };
  const star = '<svg class="stg-bu" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 0 12.4 7.6 20 10 12.4 12.4 10 20 7.6 12.4 0 10 7.6 7.6Z" fill="#FFD24A"/></svg>';
  function pop(o) { const old = document.getElementById('dp'); if (old) old.remove();
    const d = document.createElement('div'); d.id = 'dp'; d.className = 'dpc tnp' + (o.fan && o.fan.length ? '' : ' nofan'); d.dataset.dpc = 1; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true');
    const rib = window.__dstRib(o.title).replace(/id="(\w+)"/g, 'id="$1Tn"').replace(/#(\w+)\)/g, '#$1Tn)').replace(/href="#(\w+)"/g, 'href="#$1Tn"');
    d.innerHTML = `<div class="dp-in"><div class="dpc-rib">${rib}<button class="dpc-x" type="button" aria-label="Close">✕</button></div><div class="dpc-band"><small>${o.small}</small><b>${star}<span>${o.big}</span>${star}</b><em>${o.line}</em></div>
      <div class="tp">${o.fan && o.fan.length ? `<div class="tp-f n${o.fan.length}">${o.fan.map((x, i) => `<img class="${o.fan.length === 3 ? ['a', 'm', 'c'][i] : o.fan.length === 2 ? ['a2', 'c2'][i] : 'm'}" src="${x}" alt="">`).join('')}</div>` : ''}${o.body || ''}<button class="tp-b" type="button">${o.cta}</button>${o.link ? `<button class="tp-l" type="button">${o.link}</button>` : ''}</div></div>`;
    d.querySelectorAll('textPath').forEach(x => { x.textContent = o.title; });
    document.getElementById('shell').appendChild(d);
    d.querySelector('.dpc-x').onclick = shut; d.querySelector('.tp-b').onclick = () => { shut(); setTimeout(o.go, 280); }; const l = d.querySelector('.tp-l'); if (l) l.onclick = () => { shut(); if (o.onLink) setTimeout(o.onLink, 280); };
    return true; }
  const goVote = () => { try { go('judge'); } catch (e) {} }, goGames = () => { try { document.querySelector('#segGallery').click(); } catch (e) {} };
  const ONE = { Pets: 'pet', Travel: 'travel', Nature: 'nature', Family: 'family', Garden: 'garden', Kitchen: 'kitchen', Home: 'home' };

  // ---- the daily pop: today's theme and tonight's games
  function dayPop() { const J = T(), ph = phase(), h = new Date().getHours(); if (h >= 23) return false;
    const c = window.__frCat(), one = ONE[c] || 'photo', fit = window.__frFit(), mine = (S.photos || []).filter(p => p.src && p.s && !p.heldBy && fit.includes(p.cat) && !tnUsed('fr', p)).sort((a, b) => b.s.total - a.s.total)[0];
    let ex = SEED.filter(x => x.cat === c && x.src).map(x => x.src).filter(x => !mine || x !== mine.src).slice(0, mine ? 2 : 3); if (mine) ex = ex.length === 2 ? [ex[0], mine.src, ex[1]] : [mine.src]; else if (ex.length === 2) ex = ex.slice(0, 2);
    const r = (k, t, nm, sub, x, on) => `<div class="tp-r ${on ? 'on' : ''}" data-tn="${k}" role="button"><div class="t">${t}<small>PM</small></div><div><b>${nm}</b><span>${sub}</span></div>${x}</div>`;
    const seat = m => { const e = J.E(m)[J.dayId(m)]; return e && e.seat ? '<em>✓</em>' : `<em>$${J.FEE}</em>`; }, late = ph !== 'before';
    const body = `<div class="tp-rs">${late ? r('win', 8, 'Daily Free Roll', 'Winners are in', '<em class="f">See</em>') : r('fr', 8, 'Daily Free Roll', `${one[0].toUpperCase() + one.slice(1)} photos`, '<em class="f">Free</em>', 1)}${r('crowd', 9, 'Crowd Championship', 'Pick what the crowd picks', seat('crowd'), ph === 'eight')}${r('streak', 10, 'Streak Championship', 'How long can you go?', seat('streak'), h === 22)}</div>`;
    if (late) return pop({ title: 'Tonight', small: ph === 'eight' ? 'Next game at 9 PM' : 'Live now', big: '$' + J.pot(J.fieldN(h === 22 ? 'streak' : 'crowd', J.dayId(h === 22 ? 'streak' : 'crowd'))).toLocaleString(), line: 'Prize pool', body, cta: 'See the games', go: goGames, link: 'Start voting', onLink: goVote });
    return pop({ title: `${one[0].toUpperCase() + one.slice(1)} Day`, small: `${new Date().toLocaleDateString('en-US', { weekday: 'long' })}’s free prize`, big: '$100', line: `Top 3 ${one} photos share it`, fan: ex, body, cta: 'Enter free', go: () => window.__frPage(), link: 'Start voting', onLink: goVote }); }
  window.__tnDay = dayPop;
  let calm = 0;
  setInterval(() => { try { if (!S || !S.user || S.user.guest || !T()) return; const d = NOW();
    if (S.tnPop === undefined) { S.tnPop = window.__dbLast && new Date(window.__dbLast).toDateString() !== d ? '' : d; save(); }
    if (S.tnPop === d) return;
    const pn = document.getElementById('panes'); if (!pn || pn.dataset.at !== 'judge' || (S.fvStage && S.fvStage !== 'done') || document.getElementById('dp') || document.querySelector('.gemfx, #coach.on, #sheet.on, #flow.on') || (window.__mrBusy && window.__mrBusy())) { calm = 0; return; }
    if (S.dayPop !== d || ++calm < 2) return; calm = 0; S.tnPop = d; save(); dayPop(); } catch (e) {} }, 700);

  // ---- 8 PM: the Free Roll result (simulated places; coins for 4th to 20th)
  setInterval(() => { try { const e = S && S.frEntry; if (!e) return; const same = S.dt && S.dt.d === e.d;
    if (e.d === window.__frD()) { const v = same ? Math.max(0, (S.votes || 0) - S.dt.b) : 0; if (e.v !== v) { e.v = v; e.n = FN(); save(); } return; }
    if (e.done) return; e.done = 1; const p = (S.photos || []).find(x => x.id === e.id), ok = (e.v || 0) >= (e.n || 50), rk = p ? 4 + ((e.id || '').length * 7 + (p.s ? p.s.total : 60)) % 37 : 0;
    S.frRes = { d: e.d, id: e.id, rk: ok ? rk : 0, c: ok && rk && rk <= 20 ? 50 : 0 }; if (S.frRes.c) { S.gems = (S.gems || 0) + S.frRes.c; try { paintGems(true); } catch (x) {} } save();
    if (p && ok) toast(`${alName(p)} came ${T().ORD(rk)} in the Free Roll${S.frRes.c ? ` · +${S.frRes.c} coins` : ''}`); } catch (x) {} }, 1000);
  function winners() { const r = S.frRes && S.frRes.d === new Date().toDateString() ? S.frRes : null, p = r && (S.photos || []).find(x => x.id === r.id), av = h => { try { return window.__rvAv ? window.__rvAv(h, 1) : ''; } catch (e) { return ''; } };
    const list = [['maya', 91, 50], ['james', 88, 30], ['sophie', 86, 20]].map(([h, v, z], i) => `<div class="tp-w"><i class="m${i + 1}">${i + 1}</i>${av(h)}<div><b>${esc(rvName(h))}</b><span>${v} votes</span></div><em>$${z}</em></div>`).join('');
    const me = p ? `<div class="tp-w me"><i>${r.rk || '–'}</i><img src="${p.src}" alt=""><div><b class="tpn">${esc(alName(p))}</b><span>${r.rk ? 'Your photo' : 'Not enough votes to qualify'}</span></div>${r.c ? `<em class="c">+${r.c}<i class="gm-coin"></i></em>` : ''}</div>` : '';
    pop({ title: 'Free Roll winners', small: 'Tonight’s prize', big: '$100', line: p && r.rk ? `You came ${T().ORD(r.rk)} of 230` : 'Shared by the top 3', body: `<div class="tp-rs w">${list}${me}</div>`, cta: 'Enter tomorrow free', go: () => window.__frPage(), link: 'Keep voting', onLink: goVote }); }
  window.__tnWin = winners;

  // ---- every photo that could play has had its go
  window.__tnNew = g => pop({ title: g === 'sd' ? 'Showdown' : 'Photo Knockout', small: 'Winner gets', big: g === 'sd' ? money(sdPrize()) : '$25', line: 'Each photo gets one go', fan: [fighters()[0].src], body: `<h3 class="tp-h"><i class="dp-pn">${esc(alName(fighters()[0]))}</i> has played</h3><p class="tp-p">Add a new photo to play again.</p>`, cta: 'Add a photo', go: () => { try { pickPhoto(false); } catch (e) { go('studio'); } }, link: 'Not now' });
})();
"""
k = s.index("  // demo link: open straight into the pop (window.__DAY_DEMO"); k = s.index("\n})();", k) + len("\n})();")
s = s[:k] + JS + s[k:]
H = 'html:is(#tnA,#tnB,html) body:is(#tnC,#tnD,body)'
CSS = f'''<style>/* tonight css */
{H} .gx-tn{{position:relative;margin:14px 0 0;border-radius:20px;border:2.5px solid #F0B93A;background:radial-gradient(120% 90% at 80% 0,#7A3FC4,#4B1F8F 60%,#3A1675);padding:15px 11px 12px;color:#fff;box-shadow:0 8px 18px rgba(50,20,100,.28)}}
{H} .tn-h{{display:flex;align-items:center;justify-content:space-between;margin:0 4px 11px}}{H} .tn-h>b{{font:900 27px/1 Fraunces,Georgia,serif;color:#fff}}{H} .tn-h em{{font:800 14px/1 'Nunito Sans',sans-serif;font-style:normal;color:#fff;background:rgba(20,5,60,.55);border-radius:99px;padding:8px 12px}}{H} .tn-h em i{{font-style:normal;color:#FFD75A}}
{H} .tn-dot{{animation:tnDot 1.2s ease-in-out infinite}}@keyframes tnDot{{50%{{opacity:.25}}}}
{H} .tn-r{{display:grid;grid-template-columns:50px minmax(0,1fr) auto;align-items:center;gap:10px;background:#FFFBF0;border-radius:15px;padding:10px 11px 10px 9px;margin-top:8px;color:#14213D;min-height:68px;box-sizing:border-box;cursor:pointer}}
{H} .tn-r.tn-nx{{box-shadow:0 0 0 3px #FFC72E}}{H} .tn-r.tn-dn{{background:#E6DCF5}}
{H} .tn-t{{text-align:center;border-right:2px solid #EADFC6;padding-right:8px}}{H} .tn-dn .tn-t{{border-color:#CFC0E8}}{H} .tn-t b{{display:block;font:900 27px/1 Fraunces,Georgia,serif;color:#4B1F8F}}{H} .tn-t small{{font:900 12px/1.2 'Nunito Sans',sans-serif;color:#4B1F8F}}
{H} .tn-m>b{{display:block;font:900 16.5px/19px Fraunces,Georgia,serif;color:#14213D;white-space:nowrap}}{H} .tn-m>span{{display:block;font:800 13.5px/17px 'Nunito Sans',sans-serif;color:#3C4A68;margin-top:3px;white-space:nowrap}}{H} .tn-m u{{text-decoration:none;color:#A86A00;font-weight:900}}
{H} .tn-b{{font:900 16px/1 Fraunces,Georgia,serif;color:#fff;border:0;border-radius:99px;padding:11px 13px;min-width:62px;min-height:40px;box-sizing:border-box;text-align:center;white-space:nowrap}}{H} .tn-b.s{{font-size:14.5px;padding:11px 9px}}
{H} .tn-b.g{{background:linear-gradient(#3DBB6C,#1E8A49);box-shadow:0 3px 0 #14673A}}{H} .tn-b.b{{background:linear-gradient(#4C86EE,#2458C8);box-shadow:0 3px 0 #1A3F94}}
{H} .tn-in{{font:900 14px/1.15 'Nunito Sans',sans-serif;color:#1E8A49;background:none;border:0;padding:8px 2px;white-space:nowrap}}
{H} .stt-go button.tn-blue,{H} #sheetBody .gr button.tn-blue{{background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;text-shadow:0 2px 0 rgba(10,30,90,.4)!important;box-shadow:inset 0 0 0 2px #163A99,0 6px 0 #123080,0 12px 18px -8px rgba(15,40,120,.55)!important}}
@media(max-height:800px){{{H} .stt-wrap:has(.stt-lbh>*) .stt-ph{{display:none!important}}{H} .stt-wrap:has(.stt-lbh>*) .stt-pz{{padding-bottom:14px!important}}}}
@media(max-height:800px){{{H} .sf .frp-th button,{H} .sf .frp-th button img{{height:78px!important}}{H} .sf .frp-th button{{width:80px!important}}{H} .sf .frp-th button img{{width:100%!important;object-fit:cover}}{H} .sf .sf-pz{{padding-bottom:6px!important}}{H} .sf .sf-h{{margin-top:8px!important;margin-bottom:8px!important}}{H} .sf .sf-cat{{margin-bottom:6px!important}}{H} .sf .sf-panel{{padding-top:9px!important;padding-bottom:9px!important}}}}
{H} .stt-lbh .jcs-r.me{{margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important;box-shadow:none!important;border-color:transparent!important;background:#DDE8FF!important}}
{H} #dp.tnp{{transition:opacity .24s}}{H} #dp.tnp.out{{opacity:0}}{H} #dp.tnp .dp-in{{min-height:0!important}}
{H} #dp.tnp .dpc-band{{padding-bottom:62px}}{H} #dp.tnp.nofan .dpc-band{{padding-bottom:0}}
{H} .tp{{position:relative;text-align:center}}{H} .tp *{{box-sizing:border-box}}
{H} .tp-f{{height:112px;position:relative;margin-top:-64px}}{H} .tp-f img{{position:absolute;width:104px;height:104px;object-fit:cover;border:5px solid #fff;border-radius:10px;box-shadow:0 5px 12px rgba(20,30,70,.3);top:4px;left:50%;margin-left:-52px}}
{H} .tp-f img.a{{transform:translateX(-82px) rotate(-8deg) scale(.86)}}{H} .tp-f img.c{{transform:translateX(82px) rotate(8deg) scale(.86)}}{H} .tp-f img.m{{z-index:2;border-color:#FFD24A}}{H} .tp-f img.a2{{transform:translateX(-50px) rotate(-6deg)}}{H} .tp-f img.c2{{transform:translateX(50px) rotate(6deg)}}
{H} .tp-rs{{margin:10px 0 13px;border-radius:16px;background:#fff;border:2px solid #EEDDB4;overflow:hidden}}
{H} .tp-r{{display:grid;grid-template-columns:62px 1fr auto;gap:10px;align-items:center;padding:9px 12px 9px 6px;text-align:left;cursor:pointer}}{H} .tp-r+.tp-r,{H} .tp-w+.tp-w{{border-top:2px solid #F3E7C8}}{H} .tp-r.on{{background:#FFF3CC}}
{H} .tp-r .t{{font:900 21px/1 Fraunces,Georgia,serif;color:#1C45B5;text-align:center;white-space:nowrap}}{H} .tp-r .t small{{font:900 11px/1 'Nunito Sans',sans-serif;margin-left:2px}}
{H} .tp-r b,{H} .tp-w b{{display:block;font:900 16px/19px Fraunces,Georgia,serif;color:#14213D}}{H} .tp-r span,{H} .tp-w span{{display:block;font:800 13px/16px 'Nunito Sans',sans-serif;color:#3C4A68}}
{H} .tp-r em,{H} .tp-w em{{font:900 17px/1 Fraunces,Georgia,serif;font-style:normal;color:#1E8A49}}{H} .tp-r em.f{{color:#2458C8}}
{H} .tp-w{{display:grid;grid-template-columns:28px 40px 1fr auto;gap:10px;align-items:center;padding:9px 13px 9px 11px;text-align:left}}{H} .tp-w>i{{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font:900 14px/1 'Nunito Sans',sans-serif;font-style:normal;background:#E4E9F3;color:#14213D}}{H} .tp-w>i.m1{{background:#FFD24A}}{H} .tp-w>i.m2{{background:#CFD6E2}}{H} .tp-w>i.m3{{background:#E5A678}}
{H} .tp-w>:nth-child(2){{width:40px!important;height:40px!important;border-radius:50%;object-fit:cover;position:static!important;margin:0!important}}{H} .tp-w.me{{background:#EEF4FF}}{H} .tp-w b.tpn{{color:#8E2530;font-style:italic}}{H} .tp-w em.c{{color:#A86A00;display:flex;align-items:center;gap:4px}}
{H} .tp-b{{position:relative;overflow:hidden;display:block;width:100%;min-height:60px;border:0;border-radius:99px;font:900 23px/1 Fraunces,Georgia,serif;color:#fff;background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5);text-shadow:0 2px 0 rgba(10,30,90,.4);box-shadow:inset 0 0 0 2px #163A99,0 6px 0 #123080}}
{H} .tp-b::before{{content:"";position:absolute;left:18px;right:18px;top:5px;height:11px;border-radius:99px;background:rgba(255,255,255,.4);pointer-events:none}}
{H} .tp-l{{margin-top:12px;border:0;background:none;padding:6px 14px;font:900 16px/1 'Nunito Sans',sans-serif;color:#2458C8;text-decoration:underline;text-underline-offset:4px}}
{H} h3.tp-h{{margin:10px 0 4px!important;font:900 26px/1.15 Fraunces,Georgia,serif!important;color:#14213D!important;text-transform:none!important;letter-spacing:0!important;text-align:center!important}}{H} .tp-h i{{font-family:inherit!important;text-transform:none!important}}{H} .tp-h i{{color:#8E2530!important;font-style:italic}}{H} .tp-p{{text-align:center!important;margin:0 auto 16px!important;max-width:none!important;font:800 17px/1.35 'Nunito Sans',sans-serif;color:#3C4A68}}
</style>'''
k = s.rindex('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s)
