# Skill preview (Dec 23, user's own design for the daily pop-up): seven new daily themes (Mon Nature, Tue Food, Wed Scenery, Thu Pets,
#  Fri Travel, Sat Festive, Sun Love), a picture header for each, buttons in the rows, and "Your week": entering a day's Free Roll fills that
#  day. 3 days = 200 coins, 5 = 500 coins, all 7 = a free spot in a $5 championship. A missed day can be filled with its photo + 50 votes.
#  Header pictures (week-assets/) are cut from the user's design image; swap in clean ones when they arrive.
# Usage: python3 build-skill/week.py in.html out.html   (preview: after tonight.py)
import sys, os, json, base64
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read(); HERE = os.path.dirname(os.path.abspath(__file__))
if '/* week */' in s: sys.exit('week already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
A = {f[:-5]: 'data:image/webp;base64,' + base64.b64encode(open(f'{HERE}/week-assets/{f}', 'rb').read()).decode() for f in sorted(os.listdir(HERE + '/week-assets'))}

# ---------- themes, by weekday of the Free Roll day ----------
R("const CATS = ['Pets', 'Travel', 'Nature', 'Family', 'Garden', 'Kitchen', 'Home']; /* frcat */", "const CATS = ['Love', 'Nature', 'Food', 'Scenery', 'Pets', 'Travel', 'Festive']; /* frcat */")
R("CATS[Math.floor((Date.now() + 4 * 36e5 - new Date().getTimezoneOffset() * 6e4) / 864e5) % CATS.length]", "CATS[new Date(Date.now() + 4 * 36e5).getDay()]")
R("const FRC = { Pets: ['pets', 'wildlife'], Travel: ['travel', 'arch', 'city', 'street'], Nature: ['night', 'landscape', 'sunrise', 'golden'], Family: ['selfie', 'portrait'], Garden: ['fitness'], Kitchen: ['food'], Home: ['style'] };",
  "const FRC = { Pets: ['pets', 'wildlife'], Travel: ['travel', 'arch', 'city', 'street'], Nature: ['night', 'landscape', 'fitness', 'garden', 'sunrise', 'golden'], Scenery: ['night', 'landscape', 'city', 'arch', 'street', 'sunrise', 'golden'], Food: ['food'], Festive: ['any'], Love: ['selfie', 'portrait'] }; window.__frcOf = c => FRC[c] || [];")
R("Kitchen: ['feast', 'food'], Home: ['villa', 'style'] };", "Kitchen: ['feast', 'food'], Home: ['villa', 'style'], Food: ['feast', 'food'], Scenery: ['villa', 'night'], Festive: ['hugs', 'any'], Love: ['hugs', 'selfie'] };", 2)
R("const ONE = { Pets: 'pet', Travel: 'travel', Nature: 'nature', Family: 'family', Garden: 'garden', Kitchen: 'kitchen', Home: 'home' };", "const ONE = { Pets: 'pet', Travel: 'travel', Nature: 'nature', Food: 'food', Scenery: 'scenery', Festive: 'festive', Love: 'love' };")
R("card.innerHTML = `<span class=\"sf-cat\">🐾 Today’s category: ${c}</span>`;", "card.innerHTML = `<span class=\"sf-cat\">${(window.__wkIc || {})[c] || '📷'} ${new Date().getHours() < 20 ? 'Today' : 'Tomorrow'}’s category: ${c}</span>`;")
R("setTimeout(() => { window.__frPage(); try { toast(today() >= N ?", "setTimeout(() => { if ((window.__wkNow && window.__wkNow()) || document.getElementById('dp')) return; window.__frPage(); try { toast(today() >= N ?")
R("save(); setTimeout(() => { try { toast(`📸 ${alName(p)} is in the Free Roll`); } catch (e) {} }, 1500);", "save();")

# ---------- a free championship spot (the 7 of 7 prize) ----------
R("payCash(JC_FEE, 'The ' + M[m].nm, () => { const id = hid(m), L = E(m), e = L[id] = L[id] || { runs: 0 }; e.seat = 1; save();", "const free = (S.tkt || 0) > 0; (free ? (a, b, f) => f() : payCash)(JC_FEE, 'The ' + M[m].nm, () => { const id = hid(m), L = E(m), e = L[id] = L[id] || { runs: 0 }; e.seat = 1; if (free) { S.tkt--; e.free = 1; } save();")
R("${seat || done ? 'tn-blue' : ''}", "${seat || done || S.tkt > 0 ? 'tn-blue' : ''}")
R("`${lv ? 'Play' : 'Enter'} · $${JC_FEE}`}</button>", "`${lv ? 'Play' : 'Enter'} · ${S.tkt > 0 ? 'Free' : '$' + JC_FEE}`}</button>")
R("e.paid = e.shown = 1; S.cash = +((S.cash || 0) + JC_FEE).toFixed(2); save(); try { paintWallet(); } catch (x) {} toast(`You missed the ${M[m].nm}. Your $${JC_FEE} is back.`); }", "e.paid = e.shown = 1; if (e.free) S.tkt = (S.tkt || 0) + 1; else S.cash = +((S.cash || 0) + JC_FEE).toFixed(2); save(); try { paintWallet(); } catch (x) {} toast(`You missed the ${M[m].nm}. Your ${e.free ? 'free spot' : '$' + JC_FEE} is back.`); }")
R("btn(m, e && e.seat ? 'Play' : '$' + J.FEE, e && e.seat ? 'b' : 'g')", "btn(m, e && e.seat ? 'Play' : S.tkt > 0 ? 'Free' : '$' + J.FEE, (e && e.seat) || S.tkt > 0 ? 'b' : 'g')")
R("e && e.seat ? inn(m, 'You’re in ✓') : btn(m, '$' + J.FEE, 'g')", "e && e.seat ? inn(m, 'You’re in ✓') : btn(m, S.tkt > 0 ? 'Free' : '$' + J.FEE, S.tkt > 0 ? 'b' : 'g')")

# ---------- Games: one line under the schedule ----------
R("<em>${head()}</em></div>${frRow()}", "<em>${head()}</em></div><button class=\"tn-w\" data-tn=\"week\"><b>Your week</b><i>${[0, 1, 2, 3, 4, 5, 6].map(k => `<u class=\"${WK().f[k] ? 'on' : ''}\"></u>`).join('')}</i><span>${wkN()} of 7 ›</span></button>${frRow()}")
R("e.target.closest('.gx-tn .tn-r, #dp .tp-r')", "e.target.closest('.gx-tn .tn-r, .gx-tn .tn-w, #dp .tp-r, #dp .wk-s[data-tn], #dp .wk-c[data-tn]')")
R("const b = r.matches('.tp-r') ? r : r.querySelector('[data-tn]');", "const inP = !!r.closest('#dp'), b = r.dataset.tn ? r : r.querySelector('[data-tn]');")
R("if (r.matches('.tp-r')) { shut(); setTimeout(() => act(k), 280); }", "if (inP) { shut(); setTimeout(() => act(k), 280); }")
R("const act = k => { if (k === 'fr') window.__frPage();", "const act = k => { if (k === 'week') weekPage(); else if (k.startsWith('miss:')) missPop(+k.slice(5)); else if (k === 'fr') window.__frPage();")

# ---------- the pop: picture header ----------
R("d.className = 'dpc tnp' + (o.fan && o.fan.length ? '' : ' nofan');", "d.className = 'dpc tnp' + (o.fan && o.fan.length ? '' : ' nofan') + (o.art ? ' art' : '');")
R("<div class=\"dpc-band\"><small>${o.small}</small>", "<div class=\"dpc-band\">${o.art ? `<img class=\"wk-a l\" src=\"${WKA[o.art + '-l']}\" alt=\"\"><img class=\"wk-a r\" src=\"${WKA[o.art + '-r']}\" alt=\"\">` : ''}<small>${o.small}</small>")
i = s.index("    let ex = SEED.filter(x => x.cat === c && x.src)"); j = s.index("    const r = (k, t, nm, sub, x, on)", i); s = s[:i] + s[j:]
R("const seat = m => { const e = J.E(m)[J.dayId(m)]; return e && e.seat ? '<em>✓</em>' : `<em>$${J.FEE}</em>`; }, late = ph !== 'before';", "const seat = m => { const e = J.E(m)[J.dayId(m)]; return e && e.seat ? '<em class=\"in\">You’re in ✓</em>' : S.tkt > 0 ? '<em class=\"f\">Free</em>' : `<em>$${J.FEE}</em>`; }, late = ph !== 'before', inn = frIn();")
R("const body = `<div class=\"tp-rs\">${late", "const body = `${strip()}<div class=\"tp-rs\">${late")
R("photos`, '<em class=\"f\">Free</em>', 1)}", "photos`, inn ? '<em class=\"in\">You’re in ✓</em>' : '<em class=\"f\">Free</em>', 1)}")
i = s.index("    return pop({ title: `${one[0].toUpperCase() + one.slice(1)} Day`"); j = s.index("\n", i)
s = s[:i] + """    return pop({ title: `${one[0].toUpperCase() + one.slice(1)} Day`, art: c.toLowerCase(), small: 'Tonight’s free prize', big: '$100', line: 'Top 3 photos share $100', body, cta: inn ? 'Start voting' : 'Enter free', go: inn ? goVote : () => window.__frPage(), link: inn ? 'See my week' : 'Start voting', onLink: inn ? weekPage : goVote }); }""" + s[j:]

JS = r"""
  /* week */
  // ---- Complete the week: Monday to Sunday, one photo per daily theme (a Free Roll day runs 8 PM to 8 PM)
  const WKA = window.__WKA, WKT = ['Nature', 'Food', 'Scenery', 'Pets', 'Travel', 'Festive', 'Love'], WKD = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], WKI = { Nature: '⛰️', Food: '🍽️', Scenery: '🏙️', Pets: '🐾', Travel: '✈️', Festive: '🎄', Love: '❤️' }, WKP = { 3: 200, 5: 500 }, CATCH = 50;
  window.__wkIc = WKI;
  const frDate = () => new Date(Date.now() + 4 * 36e5), wkI = () => (frDate().getDay() + 6) % 7;
  const wkKey = () => { const d = frDate(); d.setDate(d.getDate() - wkI()); return d.toDateString(); };
  function WK() { const k = wkKey(); if (!S.wk || S.wk.k !== k) { S.wk = { k, f: {}, m: {}, q: [] }; } return S.wk; }
  const wkN = () => Object.keys(WK().f).length, phOf = id => (S.photos || []).find(p => p.id === id);
  const fits = c => (S.photos || []).filter(p => p.src && p.s && !p.heldBy && window.__frcOf(c).includes(p.cat) && !tnUsed('fr', p)).sort((a, b) => b.s.total - a.s.total)[0];
  function fill(i, id) { const w = WK(); if (w.f[i]) return; w.f[i] = id; delete w.m[i]; const n = wkN(), c = WKP[n] || 0; if (c) { S.gems = (S.gems || 0) + c; try { paintGems(true); } catch (e) {} } if (n === 7) S.tkt = (S.tkt || 0) + 1; w.q.push({ i, id, n, c }); save(); }
  const pic = i => { const w = WK(), p = w.f[i] && phOf(w.f[i]); return p ? `<img src="${p.src}" alt="">` : i < 3 ? `<img class="th" src="${WKA[WKT[i].toLowerCase() + '-l']}" alt="">` : WKI[WKT[i]]; };
  function strip() { const w = WK(), t = wkI(); return `<div class="wk-s" data-tn="week" role="button"><div class="wk-h"><span>Your week</span><em>${wkN()} of 7 complete</em></div><div class="wk-d">${WKD.map((d, i) => `<div class="${w.f[i] ? 'ok' : ''} ${i === t ? 'now' : ''}"><i>${pic(i)}</i>${d}</div>`).join('')}</div></div>`; }
  const grid = () => { const w = WK(), t = wkI(); return `<div class="wk-g">${WKT.map((c, i) => { const ok = w.f[i], m = w.m[i], miss = !ok && i < t; return `<div class="wk-c ${ok ? 'ok' : i === t ? 'now' : miss ? 'ms' : 'e'}" ${!ok && i === t ? 'data-tn="fr" role="button"' : miss && !m ? `data-tn="miss:${i}" role="button"` : ''}><div class="im">${m && phOf(m.id) ? `<img src="${phOf(m.id).src}" alt="">` : pic(i)}</div><b>${c}</b><small>${m ? `${Math.min(CATCH, Math.max(0, (S.votes || 0) - m.v0))}/${CATCH} votes` : miss ? 'Catch up' : i === t && !ok ? 'Today' : WKD[i]}</small></div>`; }).join('')}<div class="wk-c pz"><div class="im">🎁</div><b>Free $5</b><small>All 7</small></div></div>`; };
  function weekPage() { const w = WK(), n = wkN(), t = wkI(), miss = WKT.some((c, i) => i < t && !w.f[i] && !w.m[i]), pc = n >= 7 ? 100 : n > 5 ? 75 : n === 5 ? 50 : n > 3 ? 25 : 0;
    const steps = [[3, '200 coins'], [5, '500 coins'], [7, 'Free $5']].map(([k, x]) => `<div class="${n >= k ? 'on' : ''}"><i>${k}</i>${x}</div>`).join('');
    pop({ title: 'Your week', small: n === 7 ? 'All 7 days filled!' : 'Fill all 7 days to win', big: 'Free $5', line: 'spot in a championship', body: `${grid()}<div class="wk-m"><u style="width:${pc}%"></u>${steps}</div><p class="wk-n">${n === 7 ? 'A new week starts Sunday at 8 PM.' : miss ? 'Missed a day? Tap it to catch up.' : 'Enter each day’s Free Roll to fill it.'}</p>`, cta: w.f[t] ? 'Keep voting' : `Add ${new Date().getHours() < 20 ? 'today’s' : 'tomorrow’s'} photo`, go: w.f[t] ? goVote : () => window.__frPage() }); }
  window.__wkPage = weekPage;
  // a missed day: its photo, then 50 votes
  function missPop(i) { const c = WKT[i], one = ONE[c], p = fits(c), use = id => { WK().m[i] = { id, v0: S.votes || 0 }; tnUse('fr', id); save(); };
    pop({ title: `${one[0].toUpperCase() + one.slice(1)} Day`, art: c.toLowerCase(), small: 'Catch up', big: `${CATCH} votes`, line: `and one ${one} photo`, body: p ? `<img class="wk-p" src="${p.src}" alt=""><h3 class="tp-h">Use <i class="dp-pn">${esc(alName(p))}</i>?</h3><p class="tp-p">Cast ${CATCH} votes and ${WKD[i]} is filled.</p>` : `<h3 class="tp-h">Got a ${one} photo?</h3><p class="tp-p">Add it, cast ${CATCH} votes and ${WKD[i]} is filled.</p>`,
      cta: p ? 'Use this photo' : `Add a ${one} photo`, go: () => { if (p) { use(p.id); goVote(); toast(`Cast ${CATCH} votes to fill ${WKD[i]}`); return; } window.__wkAdd = { i, t: Date.now() }; window.__preCat = window.__frcOf(c)[0]; try { pickPhoto(false); } catch (e) { go('studio'); } }, link: 'Back to my week', onLink: weekPage }); }
  // a day has been filled
  function filled(q) { const p = phOf(q.id), c = WKT[q.i], N = FN(), dv = dayVotes(), today = q.i === wkI(), nm = p ? `<i class="dp-pn">${esc(alName(p))}</i>` : 'Your photo';
    if (q.n === 7) { const J = T(), now = Date.now(), m = now < J.jSt(J.dayId('crowd')) || now >= J.jEnd(J.dayId('streak')) ? 'crowd' : 'streak', id = J.hid(m), tm = new Date(J.jSt(id)).toDateString() !== NOW();
      return pop({ title: 'Full week!', small: 'You filled', big: '7 of 7', line: 'Every day, every theme', body: `${grid()}<div class="wk-w"><span class="wk-tk">FREE</span><div><b>Your free $5 spot</b><small>${J.M[m].nm}<br>${tm ? 'Tomorrow' : 'Tonight'} at ${J.hr(J.jSt(id))}</small></div></div>`, cta: 'Claim my spot', go: () => J.sheet(m), link: 'Play it another night', onLink: goVote }); }
    return pop({ title: `${c} done!`, small: 'Your week', big: `${q.n} of 7`, line: q.c ? `+${q.c} coins` : `${7 - q.n} more for a free $5 game`, fan: p ? [p.src] : [], body: `<h3 class="tp-h">${nm} is in!</h3>${strip()}<p class="wk-n">${!today ? 'You’re all caught up on this day.' : dv >= N ? 'You’re in tonight’s Free Roll ✓' : `Cast ${N - dv} vote${N - dv === 1 ? '' : 's'} to qualify for the $100`}</p>`, cta: 'Keep voting', go: goVote, link: 'See my week', onLink: weekPage }); }
  function tick() { const w = WK(); if (frIn() && !w.f[wkI()]) fill(wkI(), S.frEntry.id);
    Object.keys(w.m).forEach(i => { if ((S.votes || 0) - w.m[i].v0 >= CATCH) fill(+i, w.m[i].id); });
    const a = window.__wkAdd; if (a) { if (Date.now() - a.t > 30 * 6e4) window.__wkAdd = null; else { const p = (S.photos || []).find(x => x.src && x.s && !x.card && (x.at || 0) >= a.t); if (p) { window.__wkAdd = null; WK().m[a.i] = { id: p.id, v0: S.votes || 0 }; tnUse('fr', p.id); save(); toast(`Cast ${CATCH} votes to fill ${WKD[a.i]}`); } } } }
  window.__wkNow = () => { try { tick(); const q = WK().q.pop(); if (!q) return false; WK().q = []; save(); return filled(q); } catch (e) { return false; } };
  setInterval(() => { try { if (!S || !S.user || !T() || !window.__frcOf) return; tick(); const w = WK(); if (!w.q.length || document.getElementById('dp') || document.querySelector('.gemfx, #coach.on, #sheet.on, #flow.on') || (window.__mrBusy && window.__mrBusy())) return; window.__wkNow(); } catch (e) {} }, 900);
"""
R("  // ---- the daily pop: today's theme and tonight's games", JS + "\n  // ---- the daily pop: today's theme and tonight's games")
R("\n/* tonight */\n(() => {", "\n/* tonight */\nwindow.__WKA = " + json.dumps(A) + ";\n(() => {")
H = 'html:is(#tnA,#tnB,html) body:is(#tnC,#tnD,body)'
CSS = f'''<style>/* week css */
{H} #dp.art .dpc-band{{position:relative;overflow:hidden;padding-bottom:2px!important}}{H} #dp.art .dpc-band>:not(.wk-a){{position:relative;z-index:2}}{H} #dp.art .dpc-band em{{margin-bottom:12px!important;text-shadow:0 1px 4px rgba(5,20,90,.8)}}{H} #dp.art .dpc-band small{{text-shadow:0 1px 4px rgba(5,20,90,.7)}}
{H} .wk-a{{position:absolute;bottom:0;height:98px;width:auto;max-width:none;z-index:1}}{H} .wk-a.l{{left:0}}{H} .wk-a.r{{right:0}}
{H} .wk-s{{margin:12px 0 0;padding:9px 9px 9px;border-radius:16px;background:linear-gradient(#E9F2FF,#D6E6FD);border:2px solid #C0D6FA;cursor:pointer}}{H} .tp-h+.wk-s{{margin-top:12px}}
{H} .wk-h{{display:flex;justify-content:space-between;align-items:center;margin:0 2px 7px;font:900 16px/1 Fraunces,Georgia,serif;color:#14213D}}{H} .wk-h em{{font:900 13.5px/1 'Nunito Sans',sans-serif;font-style:normal;color:#1C45B5}}
{H} .wk-d{{display:grid;grid-template-columns:repeat(7,1fr);gap:5px}}{H} .wk-d>div{{position:relative;text-align:center;font:900 12px/1 'Nunito Sans',sans-serif;color:#14213D}}
{H} .wk-d i{{display:grid;place-items:center;width:100%;aspect-ratio:1;border-radius:9px;margin-bottom:5px;border:2px solid #A9C6F6;background:#fff;font-size:20px;line-height:1;font-style:normal;overflow:hidden;box-sizing:border-box}}{H} .wk-d img{{width:100%;height:100%;object-fit:cover;display:block}}{H} .wk-d img.th{{object-position:20% 50%}}
{H} .wk-d .ok i{{border-color:#2A5FDC}}{H} .wk-d .now i{{border:3px solid #F4B51E;background:#FFF3C4}}{H} .wk-d .now{{color:#A86A00}}
{H} .wk-d .ok::after,{H} .wk-c.ok::after{{content:"✓";position:absolute;right:-3px;bottom:12px;width:17px;height:17px;border-radius:50%;background:#2A5FDC;color:#fff;border:2px solid #fff;display:grid;place-items:center;font:900 10px/1 'Nunito Sans',sans-serif;box-sizing:border-box}}
{H} #dp.tnp .tp-r{{grid-template-columns:58px 1fr auto;background:#FFFBF0}}{H} #dp.tnp .tp-r+.tp-r{{border-top:1.5px solid #EFE3C6}}{H} #dp.tnp .tp-r.on{{background:#FFF6DC}}{H} #dp.tnp .tp-r .t{{border-right:1.5px solid #E6D9BA;padding:7px 6px 7px 0}}
{H} #dp.tnp .tp-r em{{min-width:70px;box-sizing:border-box;padding:8px 12px 9px;border-radius:99px;text-align:center;color:#fff;background:linear-gradient(#3DBB6C,#1E8A49);box-shadow:0 2px 0 #14673A}}{H} #dp.tnp .tp-r em.f{{color:#fff;background:linear-gradient(#4C86EE,#2458C8);box-shadow:0 2px 0 #1A3F94}}{H} #dp.tnp .tp-r em.in{{min-width:0;padding:4px 0;background:none;box-shadow:none;color:#1E8A49;font:900 13.5px/1 'Nunito Sans',sans-serif}}
{H} .wk-g{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:14px 0 0}}{H} .wk-c{{position:relative;border-radius:12px;background:#fff;padding:4px 4px 7px;border:2px solid #EEDDB4;text-align:center}}{H} .wk-c .im{{display:grid;place-items:center;aspect-ratio:1;border-radius:8px;background:#F3EDDD;font-size:28px;line-height:1;overflow:hidden}}{H} .wk-c img{{width:100%;height:100%;object-fit:cover;display:block}}{H} .wk-c img.th{{object-position:20% 50%}}
{H} .wk-c b{{display:block;margin-top:5px;font:900 13.5px/1 Fraunces,Georgia,serif;color:#14213D}}{H} .wk-c small{{display:block;margin-top:4px;font:800 11.5px/1 'Nunito Sans',sans-serif;color:#5A6580;white-space:nowrap}}
{H} .wk-c.e{{border-style:dashed}}{H} .wk-c.e .im{{opacity:.6}}{H} .wk-c.now{{border:2.5px solid #F4B51E;box-shadow:0 0 0 2px #FFF0B8;cursor:pointer}}{H} .wk-c.ms{{border:2px dashed #2A5FDC;cursor:pointer}}{H} .wk-c.ms .im{{opacity:.75}}{H} .wk-c.ms small{{color:#1C45B5;font-weight:900}}{H} .wk-c.ok::after{{right:-5px;top:-6px;bottom:auto;width:21px;height:21px;font-size:12px}}
{H} .wk-c.pz{{background:linear-gradient(#FFE98F,#FFC93C);border-color:#D99A12}}{H} .wk-c.pz .im{{background:none;font-size:34px}}{H} .wk-c.pz small{{color:#6B4700}}
{H} .wk-m{{display:flex;align-items:flex-start;justify-content:space-between;margin:15px 4px 0;position:relative}}{H} .wk-m::before,{H} .wk-m u{{content:"";position:absolute;left:28px;right:28px;top:15px;height:10px;border-radius:9px;background:#EADFC6}}{H} .wk-m u{{right:auto;max-width:calc(100% - 56px);background:linear-gradient(#57D08A,#23A05A)}}
{H} .wk-m div{{position:relative;z-index:2;min-width:62px;text-align:center;font:900 13px/1.2 'Nunito Sans',sans-serif;color:#14213D}}{H} .wk-m div i{{display:grid;place-items:center;width:40px;height:40px;margin:0 auto 4px;box-sizing:border-box;border-radius:50%;background:#fff;border:3px solid #EADFC6;font:900 17px/1 Fraunces,Georgia,serif;font-style:normal;color:#14213D}}{H} .wk-m div.on i{{background:#23A05A;border-color:#fff;color:#fff;box-shadow:0 0 0 2px #23A05A}}
{H} p.wk-n{{margin:11px auto 13px!important;max-width:none!important;font:800 15px/1.35 'Nunito Sans',sans-serif!important;color:#3C4A68!important;text-align:center!important}}
{H} .wk-w{{display:flex;align-items:center;gap:13px;margin:12px 0 14px;padding:11px 12px;border-radius:16px;background:#fff;border:2px solid #EEDDB4;text-align:left}}{H} .wk-w b{{display:block;font:900 18px/1.15 Fraunces,Georgia,serif;color:#14213D}}{H} .wk-w small{{display:block;margin-top:3px;font:800 14px/1.3 'Nunito Sans',sans-serif;color:#3C4A68}}{H} .wk-tk{{width:74px;height:48px;flex:none;border-radius:9px;background:linear-gradient(#4C86EE,#2458C8);display:grid;place-items:center;color:#fff;font:900 17px/1 Fraunces,Georgia,serif;box-shadow:0 3px 0 #1A3F94;transform:rotate(-5deg)}}
{H} .wk-p{{display:block;width:128px;height:128px;object-fit:cover;margin:16px auto 0;border:5px solid #FFD24A;border-radius:12px;box-shadow:0 5px 12px rgba(20,30,70,.3);transform:rotate(-2deg)}}{H} #dp .tp-h .dp-pn{{display:inline!important;margin:0!important}}
{H} .tn-w{{display:flex;align-items:center;gap:10px;width:100%;margin:0 0 10px;padding:10px 12px;border:0;border-radius:99px;background:rgba(20,5,60,.45);color:#fff;text-align:left}}{H} .tn-w b{{font:900 17px/1 Fraunces,Georgia,serif;color:#fff}}{H} .tn-w i{{flex:1;display:flex;gap:4px}}{H} .tn-w u{{flex:1;height:9px;border-radius:9px;background:rgba(255,255,255,.22);text-decoration:none}}{H} .tn-w u.on{{background:#FFD24A}}{H} .tn-w span{{font:900 14px/1 'Nunito Sans',sans-serif;color:#FFE08A;white-space:nowrap}}
{H} #dp.tnp .tp>h3.tp-h,{H} #dp.tnp .tp>p{{display:block!important}}
{H} #dp.tnp .tp-r{{grid-template-columns:52px minmax(0,1fr) auto!important;gap:8px!important;padding:9px 9px 9px 4px!important}}{H} #dp.tnp .tp-r b{{font-size:15.5px;white-space:nowrap;letter-spacing:-.1px}}{H} #dp.tnp .tp-r span{{font-size:12.5px;white-space:nowrap}}{H} #dp.tnp .tp-r .t{{font-size:19px}}{H} #dp.tnp .tp-r .t small{{font-size:10px;margin-left:1px}}{H} #dp.tnp .tp-r em{{min-width:60px;font-size:16px;padding:8px 10px 9px}}
</style>'''
k = s.rindex('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s)
