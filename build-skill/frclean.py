# Skill preview (Dec 24, user's own improved mock-up of the Daily Free Roll page, "Improved it."): one screen with no scrolling.
#  Prize, "Winners at 8 PM", category, one large photo with its name, the vote bar, one button "Vote to qualify", then the How to play link
#  and the "Today's top photos" button; those two open in the same card with a way back. Several photos: arrows beside the photo.
#  "Free entry once qualified": the button enters the photo and goes straight to voting; the day in Your week fills, and "Pets done!" shows,
#  when the votes are cast (it used to be before any vote). A photo that never qualified gets its go back.
# Usage: python3 build-skill/frclean.py in.html out.html   (preview: after weekcatch.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* frclean */' in s: sys.exit('frclean already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)

# ---------- the page ----------
R("<em>🕗 ${when}</em>", "<em>🕗 ${when.replace(/^Free entry\\s*·\\s*/i, '')}</em>")
i = s.index("    const th = ent.querySelector('.frp-th'); if (th) { th.querySelectorAll('button').forEach(b => { const i = b.querySelector('i:not(.shb)')")
j = s.index("  setInterval(() => { try { document.querySelectorAll('#sheet.on .frp:not([data-sf])').forEach(deco); }", i)
s = s[:i] + '''    /* frclean */
    f.classList.add('fc');
    const th = ent.querySelector('.frp-th'), inP = inn ? FI.entry : null, one1 = sing || 'photo', bi = x => `<i class="pnm">${x}</i>`, dv = Math.min(okv[0] || 0, FN), left = FN - dv;
    const main = document.createElement('div'); main.className = 'fc-main'; card.appendChild(main);
    const eb = ent.querySelector('.frp-eb'), go = f.querySelector(':scope > .frp-go'), nm = document.createElement('h3'); nm.className = 'sf-h';
    if (inP) { main.insertAdjacentHTML('beforeend', `<div class="fc-ph"><img src="${inP.src}" alt="">${MED(inP.sc)}<i class="fc-ok">✓</i></div>`); nm.innerHTML = bi(inP.nm); }
    else if (th) { const B = [...th.querySelectorAll('button')], w = document.createElement('div'); w.className = 'fc-ph';
      const sc = B.map(b => +(b.querySelector('i:not(.shb)') || {}).textContent || 0), pic = document.createElement('div'); pic.className = 'fc-pic'; w.appendChild(pic); th.hidden = true; w.appendChild(th);
      const show = d => { const at = Math.max(0, B.findIndex(b => b.classList.contains('on'))), n = (at + d + B.length) % B.length; B.forEach((b, k) => b.classList.toggle('on', k === n)); pic.innerHTML = `<img src="${B[n].querySelector('img').src}" alt="">${MED(sc[n])}<i class="fc-ok">✓</i>`; nm.innerHTML = signed ? bi(FI.nm(B[n].dataset.frpick)) : 'Your photo'; };
      if (B.length > 1) [['l', -1, '‹', 'Previous photo'], ['r', 1, '›', 'Next photo']].forEach(([c1, d, t, l]) => { const a = document.createElement('button'); a.type = 'button'; a.className = 'fc-ar ' + c1; a.textContent = t; a.setAttribute('aria-label', l); a.onclick = () => show(d); w.appendChild(a); });
      let x0 = null; w.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true }); w.addEventListener('touchend', e => { if (x0 === null || B.length < 2) return; const d = e.changedTouches[0].clientX - x0; x0 = null; if (Math.abs(d) > 40) show(d < 0 ? 1 : -1); }, { passive: true });
      main.appendChild(w); show(0); }
    else { main.insertAdjacentHTML('beforeend', `<button type="button" class="fc-ph fc-no" aria-label="Add a photo"><span>+</span></button>`); nm.textContent = `Got a ${window.__frUsedUp && window.__frUsedUp() ? 'new ' : ''}${one1} photo?`; if (eb) main.querySelector('.fc-no').onclick = () => eb.click(); }
    main.appendChild(nm);
    main.insertAdjacentHTML('beforeend', `<div class="sf-panel"><h4>${qual ? 'You’ve qualified! ✓' : `Cast ${FN} votes to qualify`}</h4><div class="fc-bar" role="progressbar" aria-valuemin="0" aria-valuemax="${FN}" aria-valuenow="${dv}"><i style="width:${dv / FN * 100}%"></i></div><p>${dv} / ${FN} votes today</p></div>`);
    if (votes) votes.remove();
    const btn = inP ? go : eb, name1 = th && signed ? 1 : 0;
    if (btn) { btn.classList.add('frp-eb'); btn.classList.remove('frp-go'); btn.textContent = inP ? (qual ? 'Keep voting' : 'Vote to qualify') : !th ? `Add a ${one1} photo` : qual ? 'Enter free' : 'Vote to qualify'; main.appendChild(btn); }
    if (go && go !== btn) go.remove();
    const note = inP && qual ? 'You’re in tonight’s Free Roll' : qual ? 'Your votes are done' : 'Free entry once qualified'; main.insertAdjacentHTML('beforeend', `<p class="fc-nt">${new Date().getHours() < 20 ? note : note.replace('tonight', 'tomorrow')}</p>`);
    const mr = !inP && window.__mrOn && window.__mrOn('fr'), foot = document.createElement('div'); foot.className = 'fc-ft'; main.appendChild(foot);
    foot.innerHTML = '<button type="button" class="fc-how">How to play</button><button type="button" class="fc-top">Today’s top photos <em>›</em></button>';
    if (mr) { const no = document.createElement('button'); no.type = 'button'; no.className = 'fc-top sf-no'; no.textContent = 'Not today, next mission'; no.onclick = () => { window.__mrEv('fr'); const x = document.querySelector('#sheet.on [data-shclose]'); if (x) x.click(); }; foot.querySelector('.fc-top').replaceWith(no); }
    ent.remove();
    // How to play and Today's top photos open in the same card
    const side = (cls, title, fill) => { const v = document.createElement('div'); v.className = 'fc-side ' + cls; v.hidden = true; v.innerHTML = `<h3 class="sf-h">${title}</h3>`; fill(v); const b = document.createElement('button'); b.type = 'button'; b.className = 'frp-eb'; b.textContent = 'Back'; b.onclick = () => view(main); v.appendChild(b); card.appendChild(v); return v; };
    const how = side('fc-hw', 'How to play', v => v.insertAdjacentHTML('beforeend', `<ol class="sf-rules"><li><i>🗳️</i>Cast ${FN} votes today to qualify</li><li><i>📷</i>Your ${one1} photo is then in, free. Each photo gets one go</li><li><i>🏆</i>The most-voted photos win: top 3 win cash, 4th–20th win coins</li></ol>`));
    const top = side('fc-tp', 'Today’s top photos', v => { const lb = f.querySelector(':scope > .frp-lb'); if (lb) { [...lb.querySelectorAll('.frp-lr:not(.me)')].forEach((r, i) => r.insertAdjacentHTML('beforeend', `<u>$${[50, 30, 20][i]}</u>`)); v.appendChild(lb); } v.insertAdjacentHTML('beforeend', '<p class="fc-nt">4th to 20th win 50 coins each</p>'); ['.frp-lbh', '.frp-note', '.frp-split'].forEach(q => { const x = f.querySelector(':scope > ' + q); if (x) x.remove(); }); });
    const view = v => { f.classList.toggle('fc-v', v !== main); [main, how, top].forEach(x => { x.hidden = x !== v; }); const sb = document.getElementById('sheetBody'); if (sb) sb.scrollTop = 0; const sh = document.getElementById('sheet'); if (sh) sh.scrollTop = 0; };
    foot.querySelector('.fc-how').onclick = () => view(how); const tb = foot.querySelector('.fc-top:not(.sf-no)'); if (tb) tb.onclick = () => view(top);
  }
  window.__sfDeco = () => { try { document.querySelectorAll('#sheet.on .frp:not([data-sf])').forEach(deco); } catch (e) {} };
''' + s[j:]

# ---------- entering ----------
R("tnUse('fr', on.dataset.frpick); save(); closeSheet(); setTimeout(() => {", "tnUse('fr', on.dataset.frpick); save(); closeSheet(); if (today() < N) { const n = N - today(); setTimeout(() => { try { go('judge'); renderJudge(); } catch (e) {} try { toast(`${n} vote${n === 1 ? '' : 's'} to qualify for the $100`); } catch (e) {} }, 250); return; } setTimeout(() => {")
R("    const g = sb.querySelector('#frpGo'); if (g) g.onclick", "    setTimeout(() => window.__sfDeco && window.__sfDeco(), 0);\n    const g = sb.querySelector('#frpGo'); if (g) g.onclick")
# the day fills when the votes are cast
R("if (frIn() && !w.f[wkI()]) fill(wkI(), S.frEntry.id);", "if (frIn() && !w.f[wkI()] && dayVotes() >= FN()) fill(wkI(), S.frEntry.id);")
R("'Enter each day’s Free Roll to fill it.'", "'Qualify for each day’s Free Roll to fill it.'")
# "Pets done!" is the pop at the last vote; the page only opens by itself for someone who hasn't entered
R("{ S.frQual = td; save(); if (window.__frPage) window.__frPage(); }", "{ S.frQual = td; save(); if (window.__frPage && !(S.frEntry && S.frEntry.d === td)) window.__frPage(); }")
R("inn ? '<em class=\"in\">You’re in ✓</em>' : '<em class=\"f\">Free</em>', 1)}", "inn ? `<em class=\"in\">${dayVotes() >= FN() ? 'You’re in ✓' : `${dayVotes()}/${FN()} votes`}</em>` : '<em class=\"f\">Free</em>', 1)}")
# picked but not qualified yet: the day's tile shows the photo and counts its votes, and the buttons say what's next
R("<div class=\"im\">${m && phOf(m.id) ? `<img src=\"${phOf(m.id).src}\" alt=\"\">` : pic(i)}</div>", "<div class=\"im\">${m && phOf(m.id) ? `<img src=\"${phOf(m.id).src}\" alt=\"\">` : i === t && !ok && frIn() && phOf(S.frEntry.id) ? `<img src=\"${phOf(S.frEntry.id).src}\" alt=\"\">` : pic(i)}</div>")
R("i === t && !ok ? 'Today' : WKD[i]}</small>", "i === t && !ok ? (frIn() ? `${Math.min(dayVotes(), FN())}/${FN()} votes` : 'Today') : WKD[i]}</small>")
R("cta: o ? o.cta : w.f[t] ? 'Keep voting' :", "cta: o ? o.cta : w.f[t] ? 'Keep voting' : frIn() ? 'Vote to qualify' :")
R("go: o ? o.go : w.f[t] ? goVote", "go: o ? o.go : w.f[t] || frIn() ? goVote")
R("body, cta: inn ? 'Start voting' : 'Enter free'", "body, cta: inn ? (dayVotes() >= FN() ? 'Keep voting' : 'Vote to qualify') : 'Enter free'")
# a photo that didn't qualify can enter again another day
R("rk = p ? 4 + ((e.id || '').length * 7 + (p.s ? p.s.total : 60)) % 37 : 0;\n", "rk = p ? 4 + ((e.id || '').length * 7 + (p.s ? p.s.total : 60)) % 37 : 0;\n    if (p && !ok && S.tnUsed && S.tnUsed.fr) S.tnUsed.fr = S.tnUsed.fr.filter(k => k !== p.id && k !== tnKey(p));\n")

# ---------- styles ----------
H = 'html body #sheet .frp.sf.fc'
k = s.index('</head>')
css = '''<style>/* frclean */
H{padding-bottom:12px!important;background:linear-gradient(180deg,#FFFBF0,#FFF1D9)!important;margin-bottom:8px!important}
H .sf-head{padding:34px 12px 16px!important;border-radius:28px 28px 50% 50%/28px 28px 22px 22px!important;box-shadow:0 3px 0 #F2C04A}
H .sf-pz p{font-size:17px!important;margin:2px 0 0!important}H .sf-pz em{font-size:16px!important;margin-top:4px!important}
H .sf-card{padding:10px 14px 0!important}H .sf-card::before{display:none!important}
H .sf-cat{margin:0 auto 9px!important;background:#fff!important}
H .fc-main[hidden],H .fc-side[hidden]{display:none!important}
H .fc-ph{position:relative;display:block;width:216px;height:122px;margin:0 auto;padding:0;border:0;background:none;overflow:visible}
H .fc-ph .frp-th{display:none!important}H .fc-ph img{display:block;width:100%!important;height:100%!important;max-width:none!important;object-fit:cover;object-position:50% 32%;border:5px solid #2A5FDC!important;border-radius:16px!important;box-shadow:0 4px 10px rgba(20,30,70,.25)!important;margin:0!important}H .fc-pic{width:100%;height:100%}
H .fc-ph .sf-md{position:absolute!important;left:auto!important;right:-12px!important;bottom:-12px!important;top:auto!important;width:50px!important;height:50px!important;margin:0!important;transform:none!important}H .fc-ph .sf-md b{font-size:20px!important}
H .fc-ph .fc-ok{position:absolute;right:-9px;top:-9px;width:32px;height:32px;box-sizing:border-box;border-radius:50%;background:#2A5FDC;border:3px solid #fff;display:grid;place-items:center;font:900 15px/1 'Nunito Sans',sans-serif;font-style:normal;color:#fff;box-shadow:0 2px 5px rgba(20,30,70,.3)}
H .fc-ar{position:absolute;top:50%;width:44px;height:44px;margin-top:-22px;padding:0 0 4px;border:0;border-radius:50%;background:#fff;box-shadow:0 2px 7px rgba(20,30,70,.28);font:900 28px/1 'Nunito Sans',sans-serif;color:#1C45B5;cursor:pointer}H .fc-ar.l{left:-60px}H .fc-ar.r{right:-60px}
H .fc-no{border:3px dashed #2A5FDC;border-radius:16px;background:#EAF1FE;cursor:pointer}H .fc-no span{font:900 54px/1 'Nunito Sans',sans-serif;color:#1C45B5}
H .sf-h{margin:9px 0 9px!important;font-size:26px!important;line-height:1.1!important}
H .sf-panel{margin:0 0 12px!important;padding:10px 16px 10px!important}H .sf-panel h4{font-size:20px!important;margin:0 0 8px!important}H .sf-panel p{margin:7px 0 0!important;font-size:15.5px!important}
H .fc-bar{height:15px;border-radius:99px;background:#DADCE3;box-shadow:inset 0 1px 3px rgba(20,30,70,.22);overflow:hidden}H .fc-bar i{display:block;height:100%;border-radius:99px;background:linear-gradient(#4C86F5,#1C45B5)}
H .frp-eb{display:block!important;width:100%!important;margin:0!important;min-height:58px!important;font-size:25px!important}
H .fc-nt{margin:12px 0 0!important;text-align:center;font:800 15.5px/1.2 'Nunito Sans',sans-serif!important;color:#14213D!important}
H .fc-ft{display:flex;flex-direction:column;align-items:center}
H .fc-how{min-height:44px;margin:0;padding:0 18px;border:0;background:none;font:900 17px/1 'Nunito Sans',sans-serif;color:#1D4DC4;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px;cursor:pointer}
H .fc-top{display:block;width:100%;min-height:44px;margin:0!important;padding:0 14px;border:0;border-radius:99px;background:linear-gradient(#FFF0C4,#FBDD94);box-shadow:inset 0 0 0 1.5px #E9C877,0 2px 0 #DDBB6B;font:900 17px/1 'Nunito Sans',sans-serif!important;color:#14213D!important;text-decoration:none!important;cursor:pointer}H .fc-top em{font-style:normal;margin-left:4px}
H .fc-side{padding:2px 0 6px}H .fc-side .frp-eb{margin-top:16px!important}H .fc-side .sf-h{margin-top:4px!important}
H .sf-rules li{font-size:17px!important;text-align:left!important;justify-content:flex-start}
H.fc-v .sf-cat{display:none!important}H .fc-tp .frp-lr{min-height:50px!important;padding-top:4px!important;padding-bottom:4px!important}H .fc-tp .frp-lr span:not(.frp-you){font-size:15px!important;white-space:nowrap}H .fc-tp .frp-lr b{white-space:nowrap}H .fc-tp u{min-width:44px;text-align:right;text-decoration:none;font:900 19px/1 Fraunces,Georgia,serif;color:#21784A}
html body #sheet.on:has(.frp.sf.fc) #sheetBody{padding-top:46px!important}html body #sheet.on:has(.frp.sf.fc) .ceg-x{top:42px!important}
H .sf-pz small{font-size:23px!important}H .sf-pz b{font-size:72px!important;margin:2px 0 7px!important;gap:14px!important}H .sf-pz p{font-size:18.5px!important}H .sf-pz em{font-size:17.5px!important}
html body #sheet.on:has(.frp.sf.fc) .ceg-x{width:38px!important;height:38px!important;min-width:0!important;min-height:0!important}
@media (max-height:799px){H .sf-head{padding:28px 12px 9px!important}H .sf-pz b{font-size:68px!important}H .sf-pz small{font-size:21px!important}H .sf-pz em{margin-top:0!important}H .sf-card{padding-top:4px!important}H .sf-cat{margin-bottom:8px!important}H .fc-ph{height:108px}H .sf-h{margin:6px 0!important;font-size:25px!important}H .frp-eb{min-height:55px!important}H .fc-nt{margin-top:10px!important}H .sf-panel{margin-bottom:10px!important;padding:8px 16px!important}H .sf-panel h4{margin-bottom:6px!important}H .sf-panel p{margin-top:5px!important}
H .fc-ft{flex-direction:row;justify-content:space-between;gap:6px;margin-top:6px}H .fc-how{flex:none;padding:0 6px;font-size:16px}H .fc-top{flex:1;width:auto;min-width:0;padding:0 8px;font-size:15.5px!important;white-space:nowrap}}
@media (min-height:800px){H .fc-ph{width:236px;height:142px}H .fc-ar.l{left:-52px}H .fc-ar.r{right:-52px}H .sf-panel{padding:14px 16px!important}H .sf-head{padding-top:42px!important}}
</style>
'''.replace('H', H).replace(H + 'TML', 'HTML')
s = s[:k] + css + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('frclean ok')
