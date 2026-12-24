"""Add a photo with no category chosen: the user's "Add your photo" pop (Dec 24, 20:21, user's design picture; 20:22: "Use this when there is no category chosen"). Runs last, after nodays.py.
usage: python3 anypop.py in.html out.html
With a category the pop names it (20:22: "And when there is too I think"). Only the start page goes straight to the camera roll. The full Add a photo page still opens by itself on the first visit of a day and from "See my week"; its Camera Roll button opens this pop."""
import sys, os, json, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* anypop */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'home-assets', 'anypop')
A = {f[:-5]: 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(D, f), 'rb').read()).decode() for f in os.listdir(D)}
JS = r"""/* anypop */ const AYA = __ART__;
  // week strip: rewards sit on the day they would really be earned, if every day from today is filled
  function ayWeek() { const w = WK(), n = wkN(), d0 = dI(), dn = !!w.f[d0], at = {}; let c = 0; for (let i = 0; i < 7; i++) if (w.f[i] || i >= d0) { c++; if (c === 3 || c === 5 || c === 7) at[i] = c; }
    let run = 0; for (let i = dn ? d0 : d0 - 1; i >= 0 && w.f[i]; i--) run++;
    const title = !n ? 'Start your streak' : run === n ? `${n}-day streak` : `${n} day${n > 1 ? 's' : ''} this week`, max = n + 7 - d0 - (dn ? 1 : 0), nx = [3, 5, 7].find(x => x > n), ok = nx && max >= nx, what = { 3: '200 coins', 5: '500 coins', 7: 'free entry' }[nx], more = nx - n;
    const line = n >= 7 ? 'Your week is complete!' : !ok ? (dn ? 'Today’s done. New week on Monday.' : 'A new week starts on Monday.') : !dn && more === 1 ? `Upload today to ${nx === 7 ? 'unlock' : 'earn'} ${what}.` : `${more} ${dn ? 'more ' : ''}day${more > 1 ? 's' : ''} to ${dn ? '' : nx === 7 ? 'unlock ' : 'earn '}${what}.`;
    const col = WKD.map((x, i) => { const k = at[i], f = w.f[i], got = k && f; return `<span class="${f ? 'ok' : ''}${i === d0 ? ' now' : ''}${!f && i < d0 ? ' off' : ''}"><em>${k ? `<img src="${AYA[k === 3 ? 'c200' : k === 5 ? 'c500' : 't5']}" class="r${k}" alt="${k === 7 ? '$5 entry' : 'coins'}">${k < 7 ? `<b>${got ? '✓ ' : ''}${WKP[k]}</b>` : ''}` : ''}</em><i>${f ? '<svg viewBox="0 0 24 24"><path d="M5.5 12.5l4.3 4.3 8.7-9" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>' : i === d0 ? '<svg viewBox="0 0 24 24"><path d="M12 3.6l2.6 5.4 5.9.8-4.3 4.1 1 5.9L12 17l-5.2 2.8 1-5.9L3.500 9.8l5.900-.8z" fill="#FFD23F" stroke="#FFD23F" stroke-width="1.600" stroke-linejoin="round"/></svg>' : ''}</i><u>${i === d0 ? 'Today' : x}</u></span>`; }).join('');
    const tk = n >= 7 ? 'You’ve unlocked free entry<br>to the $5 Championship' : max >= 7 ? '7 days unlocks free entry<br>to the $5 Championship' : 'Fill 7 days next week for<br>free $5 Championship entry';
    return `<div class="ay-w"><h4>${title}</h4><div class="ay-d">${col}</div><p>${line}</p><div class="ay-t"><img src="${AYA.tstar}" alt=""><b>${tk}</b></div></div>`; }
  function anyPop(o) { try { tick(); } catch (e) {} const P0 = o.pre && (o.pre.i != null || (o.pre.cat && o.pre.cat !== 'any')) ? o.pre : null, C = P0 ? (P0.i != null ? WKT[P0.i] : { pets: 'Pets', travel: 'Travel', landscape: 'Nature', night: 'Scenery', selfie: 'Love', food: 'Food' }[P0.cat]) : null, nm = P0 && (P0.i != null ? ONEP[C] : crownName(P0.cat).toLowerCase().replace(/ (&|moment).*$/, '').replace(/s$/, '')), fr = P0 && P0.i === wkI() && !frIn(), mid = C || 'Pets', sd = ['Travel', 'Food', 'Pets', 'Nature'].filter(x => x !== mid); pre = null; o.first = o.first || isNewP();
    pop({ title: 'Add your photo', small: '', big: '', line: '', fan: [sd[0], mid, sd[1]].map(x => MWA[x.toLowerCase()]), body: `<h3 class="ay-h">${!P0 ? 'Any photo counts.' : `Add ${/^[aeiou]/i.test(nm) ? 'an' : 'a'} ${esc(nm)} photo.`}</h3><p class="ay-s">${fr ? `It goes into ${mwWord().toLowerCase()}’s $100 Free Roll.` : 'Earn coins every time someone votes for it.'}</p>${ayWeek()}`, cta: 'Choose my photo', go: () => {}, link: o.first ? 'Use a Yofi demo photo' : '' });
    const d = document.getElementById('dp'); d.classList.add('ay'); if (o.first) d.classList.add('first'); d.setAttribute('aria-label', 'Add your photo'); const band = d.querySelector('.dpc-band'); band.innerHTML = ''; band.appendChild(d.querySelector('.tp-f')); document.body.appendChild(d);
    d.querySelector('.dpc-x').onclick = () => { d.remove(); if (o.back) o.back(); else if (o.keep) o.keep(); };
    d.querySelector('.tp-b').onclick = () => { pre = P0; openRoll(); }; // the pop stays until a photo is picked
    const l = d.querySelector('.tp-l'); if (l) l.onclick = () => { d.remove(); window.__frWant = 0; const z = window.__frDemoP && window.__frDemoP(); if (z) window.__fvDemo(z.src, z.cat, z.nm); };
    return d; }
""".replace('__ART__', json.dumps(A))
R("  const addPop = window.__addPop = o => { try { closeSheet(); } catch (e) {}", JS + "  const addPop = window.__addPop = o => { try { closeSheet(); } catch (e) {} if (!o.page) return anyPop(o);")
R("el.querySelector('.go').onclick = () => roll(base);", "el.querySelector('.go').onclick = () => { anyPop({ pre: base, first: o.first, back: () => addPop(o) }); };")
# a chosen category gets the pop too (20:22: "And when there is too I think"); the start page itself still opens the camera roll
R("window.__addRoll = p => { pre = p; openRoll(); }", "window.__addRoll = p => { anyPop({ pre: p }); }")
R("roll = p => { pre = p; openRoll(); };", "roll = p => { anyPop({ pre: p, first: o.first, back: () => addPop(o) }); };")
R("document.querySelector('#dp.adp'); if (d) d.remove(); };\n    if ((S.photos", "document.querySelector('#dp.adp,#dp.ay'); if (d) d.remove(); };\n    if ((S.photos")
# the full page: first visit of the day, and "See my week"
R("if (!o) { window.__addPop({}); return true; }", "if (!o) { window.__addPop({ page: 1 }); return true; }")
R("if (!WK().f[dI()]) window.__addPop({}); }", "if (!WK().f[dI()]) window.__addPop({ page: 1 }); }")
P = 'html:is(#ayA,#ayB,#ayC,#ayD,html) body:is(#ayE,#ayF,#ayG,#ayH,body) #dp.ay'
C = """
@ { z-index:2147483200!important; position:fixed!important; inset:0!important; display:flex!important; align-items:center!important; justify-content:center!important; padding:34px 14px 14px!important; background:rgba(4,12,48,.86)!important; box-sizing:border-box!important; overflow:auto!important }
@ .dp-in { margin:auto!important; width:100%!important; max-width:392px!important }
@ .dpc-band { padding:52px 0 12px!important; min-height:0!important; height:auto!important; background:linear-gradient(180deg,#0B36C9,#0A2DB4)!important; border-radius:0 0 22px 22px!important; display:block!important }
@ .dpc-band .tp-f { margin:0 auto!important; height:122px!important; width:300px!important; position:relative!important; display:block!important }
@ .dpc-band .tp-f img { position:absolute!important; margin:0!important; box-sizing:border-box!important; object-fit:cover!important }
@ .dpc-band .tp-f img.a { width:112px!important; height:104px!important; left:4px!important; top:12px!important; transform:rotate(-8deg)!important; border:4px solid #fff!important; border-radius:10px!important }
@ .dpc-band .tp-f img.c { width:112px!important; height:104px!important; right:4px!important; left:auto!important; top:12px!important; transform:rotate(8deg)!important; border:4px solid #fff!important; border-radius:10px!important }
@ .dpc-band .tp-f img.m { width:122px!important; height:122px!important; left:89px!important; top:0!important; transform:none!important; border:5px solid #FFD530!important; border-radius:14px!important; z-index:2!important }
@ .tp { padding:10px 12px 18px!important; display:block!important; text-align:center!important }
@ .ay-h { font:900 28px/1.1 Fraunces,Georgia,serif!important; font-variation-settings:'opsz' 9!important; color:#0B1550!important; margin:0!important; letter-spacing:-.3px!important }
@ .ay-s { font:800 15.500px/1.2 Fraunces,Georgia,serif!important; font-variation-settings:'opsz' 9!important; color:#0B1550!important; margin:5px 0 11px!important; white-space:nowrap!important; letter-spacing:-.2px!important }
@ .ay-w { background:#D3E8FD!important; border:2px solid #1673EA!important; border-radius:20px!important; padding:9px 9px 9px!important; margin:0 0 13px!important }
@ .ay-w h4 { font:900 24px/1.1 Fraunces,Georgia,serif!important; font-variation-settings:'opsz' 9!important; color:#0B1550!important; margin:0!important }
@ .ay-d { display:grid!important; grid-template-columns:repeat(7,1fr)!important; margin-top:3px!important }
@ .ay-d span { display:flex!important; flex-direction:column!important; align-items:center!important; min-width:0!important }
@ .ay-d em { height:50px!important; display:flex!important; flex-direction:column!important; align-items:center!important; justify-content:flex-end!important; font-style:normal!important; padding-bottom:3px!important; box-sizing:border-box!important }
@ .ay-d em img { width:auto!important; display:block!important } @ .ay-d em .r3 { height:23px!important } @ .ay-d em .r5 { height:27px!important } @ .ay-d em .r7 { height:36px!important; margin-bottom:2px!important }
@ .ay-d em b { font:900 16px/1.1 Fraunces,Georgia,serif!important; font-variation-settings:'opsz' 9!important; color:#0B1550!important; white-space:nowrap!important }
@ .ay-d i { width:33px!important; height:33px!important; box-sizing:border-box!important; border-radius:50%!important; border:2.500px solid #0B1550!important; display:grid!important; place-items:center!important; background:transparent!important }
@ .ay-d i svg { width:24px!important; height:24px!important; display:block!important }
@ .ay-d .ok i { background:#169AF5!important; border-color:#169AF5!important }
@ .ay-d .now i { background:#0A2DB4!important; border:2.500px solid #FFC91F!important; box-shadow:0 0 0 1.500px #B87800!important }
@ .ay-d .now.ok i { background:#169AF5!important }
@ .ay-d .off { opacity:.42!important } @ .ay-d .off i { border-style:dashed!important }
@ .ay-d u { text-decoration:none!important; font:800 14px/1 'Nunito Sans',sans-serif!important; color:#0B1550!important; margin-top:5px!important; white-space:nowrap!important }
@ .ay-w > p { border-top:1.500px solid #5FB0F5!important; margin:8px 5px 0!important; padding:7px 0 8px!important; font:800 16.500px/1.150 Fraunces,Georgia,serif!important; font-variation-settings:'opsz' 9!important; color:#0B1550!important }
@ .ay-t { display:flex!important; align-items:center!important; justify-content:center!important; gap:12px!important; background:linear-gradient(90deg,#FFE48F,#FFF1C2 50%,#FFE48F)!important; border-radius:14px!important; padding:6px 8px!important }
@ .ay-t img { height:38px!important; width:auto!important } @ .ay-t b { font:900 16px/1.160 Fraunces,Georgia,serif!important; font-variation-settings:'opsz' 9!important; color:#0B1550!important; white-space:nowrap!important }
@ .tp-b { margin:0!important; width:100%!important }
@ .tp-l { margin:10px auto 0!important }
@media (max-width:400px) { @ .ay-s { font-size:14.500px!important } @ .ay-t { gap:8px!important } @ .ay-t b { font-size:15px!important } @ .ay-w > p { font-size:15.500px!important } }
""".replace('@media', '%%').replace('@ ', P + ' ').replace('%%', '@media')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* anypop */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('anypop ok')
