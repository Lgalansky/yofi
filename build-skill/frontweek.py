# Skill preview (Dec 24, user: "That works" to the front page mock-ups, "Don't prefill the name"): the front page shows the seven daily
#  themes (today's first, the rest with their day) and every tile starts the same welcome as the Free Roll button (5 votes, photo,
#  improve, sign up), with the category already picked. The player types the photo's name himself: no name box is filled in for him.
#  A photo for another day isn't put in today's Free Roll; the photo screen says which day it's for.
# Usage: python3 build-skill/frontweek.py in.html out.html   (preview: after week.py)
import sys, re
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* frontweek */' in s: sys.exit('frontweek already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)

# ---------- front page ----------
m = re.search(r'window\.__WKA = \{[^\n]*?\};', s); assert m
wka = m.group(0); s = s.replace(wka, '', 1)          # the theme pictures now load with the front page (still only once)
i = s.index('<div class="ca-grid">'); j = s.index('</div>', i) + 6
s = s[:i] + '''<div class="ca-grid"></div><script>/* frontweek */ ''' + wka + '''
(() => { const T = ['Love', 'Nature', 'Food', 'Scenery', 'Pets', 'Travel', 'Festive'], D = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'], PIC = { Love: 'love-l', Nature: 'nature-l', Food: 'food-r', Scenery: 'scenery-r', Travel: 'travel-r', Festive: 'festive-l', Pets: 'pets-l' }, A = window.__WKA;
  const day = () => new Date(Date.now() + 4 * 36e5).getDay(); // a Free Roll day runs 8 PM to 8 PM
  window.__fwDay = t => ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'][T.indexOf(t)]; window.__fwToday = () => T[day()];
  window.__fwGo = t => { window.__thm = t || T[day()]; try { if (window.__frFunnel) window.__frFunnel(true); else if (window.__fvEarn) window.__fvEarn(); else window.__ldWait(); } catch (e) {} };
  let was = -1; const draw = () => { const g = document.querySelector('#landing .ca-grid'), n = day(), eve = new Date().getHours() >= 20 ? 1 : 0; if (!g || was === n * 2 + eve) return; was = n * 2 + eve;
    const k = T[n].toLowerCase(), W = eve ? 'Tomorrow' : 'Today';
    g.innerHTML = `<button class="ca-t fw-now" data-t="${T[n]}"><span class="fw-pp"><img src="${A[k + '-l']}" alt=""><img src="${A[k + '-r']}" alt=""></span><span class="fw-tt"><em>${W}</em><b>${T[n]}</b><small>$100 prize pool</small></span></button>` + [1, 2, 3, 4, 5, 6].map(x => { const q = (n + x) % 7; return `<button class="ca-t" data-t="${T[q]}"><img src="${A[PIC[T[q]]]}" alt=""><u>${D[q]}</u><span>${T[q]}</span></button>`; }).join('');
    g.querySelectorAll('[data-t]').forEach(b => { b.onclick = () => window.__fwGo(b.dataset.t); }); const go = document.querySelector('#landing .frc-go'); if (go) go.textContent = `🏆 Enter ${W.toLowerCase()}’s Free Roll`; };
  window.__fwDraw = () => { was = -1; draw(); }; draw(); setInterval(draw, 30000); })();</script>
<style>/* frontweek */
html body #landing .ca-grid{display:grid;grid-template-columns:repeat(3,1fr)}
html body #landing .ca-grid .ca-t{position:relative;height:auto;min-height:0}
html body #landing .ca-grid .ca-t>img{height:84px;object-fit:cover;object-position:50% 30%}
html body #landing .ca-grid .ca-t>span:not(.fw-pp):not(.fw-tt){display:block;padding:7px 9px;font-size:16px;text-align:left}
#landing .ca-t>u{position:absolute;left:7px;top:7px;padding:3px 9px;border-radius:9px;background:#FFFAF0;text-decoration:none;font:900 13px/1.15 'Nunito Sans',sans-serif;color:#14213D;box-shadow:0 1px 4px rgba(10,30,80,.35)}
html body #landing .ca-grid .fw-now{grid-column:1/-1;display:flex;flex-flow:row nowrap;align-items:stretch;height:112px;padding:0;border:0;border-radius:18px;overflow:hidden;background:#fff;box-shadow:0 0 0 3px #F2B53A,0 10px 22px -10px rgba(160,100,0,.6);text-align:left}
html body #landing .fw-now .fw-pp{display:flex;flex:none;width:49%;height:100%;padding:0;background:#0B3FD0}#landing .fw-pp img{width:50%;height:100%;object-fit:cover}
html body #landing .fw-now .fw-tt{flex:1 1 0;width:auto;min-width:0;display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:3px;padding:0 10px 0 14px;color:#14213D}
#landing .fw-tt em{padding:4px 10px;border-radius:9px;background:linear-gradient(#FFE38A,#FFC93C 55%,#F2A818);font:900 13px/1.1 'Nunito Sans',sans-serif;color:#1A2A5A}#landing .fw-tt b{font:900 27px/1.05 Fraunces,Georgia,serif}#landing .fw-tt small{font:800 14.5px/1.2 'Nunito Sans',sans-serif;color:#3A2E29}
html body #landing .frc-go{margin:14px 0 18px;min-height:54px;font-size:19px;white-space:nowrap}
#fv .fw-nm{display:block;margin:0 0 12px;text-align:left}#fv .fw-nm span{display:block;margin:0 0 5px;font:900 18px/1.2 Fraunces,Georgia,serif;color:#14213D}#fv .fw-nm input{box-sizing:border-box;width:100%;height:54px;padding:0 14px;border:2px solid #2A5FDC;border-radius:14px;background:#fff;font:900 22px 'Nunito Sans',sans-serif;color:#14213D;outline:none}#fv .fw-nm input:focus{box-shadow:0 0 0 3px rgba(42,95,220,.25)}#fv .fw-nm input::placeholder{color:#6B768E;font-weight:800;font-size:18px}
html body #fv .fv-card .fv-dd.fw-ch{display:flex!important;justify-content:center;width:max-content;min-height:44px;margin:0 auto 12px;padding:0 18px;border-radius:99px;background:#EAF1FE;box-shadow:inset 0 0 0 1.5px #B9CCEE;font:900 16px 'Nunito Sans',sans-serif;color:#14213D}#fv .fw-ch svg{display:none}#fv .fw-ch u{color:#1D4DC4}
#fv .fw-day{margin:-3px 0 12px!important;text-align:center;font:800 15.5px/1.3 'Nunito Sans',sans-serif!important;color:#3A2E29!important}
#fv .fv-row.fw-row>span{display:none!important}
html body #fv .fv-card:has(.fw-nm[data-c]:not([data-c="pets"])) .sm-d[class*=" p"]{display:none!important}
</style>''' + s[j:]
R("sub.textContent = 'Select a category to compete in.'; /* frcta2 */", "sub.textContent = 'A new category every day.'; /* frcta2 */")
R("go.onclick = () => { try { if (window.__frFunnel) window.__frFunnel(true); else if (window.__fvEarn) window.__fvEarn(); else window.__ldWait(); } catch (e) {} };\n  g.after(go);",
  "go.onclick = () => window.__fwGo();\n  g.after(go); window.__fwDraw();")

# ---------- the welcome: category from the tile, his own name ----------
R("const CN = k => (GAL.NAME && GAL.NAME[k]) || k, IC =", """const FWC = { Pets: 'pets', Travel: 'travel', Nature: 'night', Scenery: 'night', Food: 'food', Love: 'selfie' };
  const TN = P => P.th || CN(P.cat), TI = P => (P.th && window.__wkIc && window.__wkIc[P.th]) || IC(P.cat), blank = P => (P.cat === 'pets' ? 'My pet' : 'My photo');
  const fits = P => { const f = window.__frFit ? window.__frFit() : []; return P.th ? P.th === window.__fwToday() : f.includes('any') || f.includes(P.cat); };
  const CN = k => (GAL.NAME && GAL.NAME[k]) || k, IC =""")
R("file0 = { id, src, cat: cat || guess(id) };\n    P = { id: uid(), src, orig: src, cat: file0.cat, nmAsk: 1, at: Date.now() }; P.nm = nm || alName(P);",
  "const th = !cat && window.__thm; file0 = { id, src, cat: cat || (th && FWC[th]) || guess(id) };\n    const typed = P && !P.s && P.own ? P.nm : ''; P = { id: uid(), src, orig: src, cat: file0.cat, nmAsk: 1, at: Date.now() }; if (th) P.th = th; if (typed) { P.nm = typed; P.own = 1; } else P.nm = nm || blank(P);")
i = s.index("function catPop() {"); j = s.index("// ---------- score, improve with the 50 coins", i); c = s[i:j]
def C(a, b):
    global c
    assert c.count(a) == 1, (c.count(a), a[:90]); c = c.replace(a, b)
C("<h2>Meet ${nm}</h2>", "<h2>Your photo</h2>")
C('<div class="fv-row"><span>Suggested category</span>', '<div class="fv-row fw-row"><span></span>')
C('<label class="fv-dd"><span id="fvCv">${IC(P.cat)} ${CN(P.cat)}</span>', '<label class="fw-nm" data-c="${P.cat}"><span id="fwQ">${ask()}</span><input id="fwN" maxlength="16" autocomplete="off" autocapitalize="words" enterkeyhint="done" placeholder="${P.own || /^My (pet|photo)$/.test(P.nm) ? \'Type a name\' : nm}" value="${P.own ? nm : \'\'}"></label>\n      <label class="fv-dd fw-ch"><span id="fvCv">${chip()}</span>')
C("    const nm = esc(P.nm);\n", "    const nm = esc(P.nm), ask = () => P.cat === 'pets' ? 'What’s your pet’s name?' : 'Name your photo', chip = () => `${TI(P)} ${TN(P)} · <u>change</u>`, dayL = () => P.th && P.th !== window.__fwToday() ? `The $100 ${P.th} Free Roll is on ${window.__fwDay(P.th)}.` : '';\n")
C('</select></label>\n', '</select></label>\n      <p class="fw-day" id="fwD" ${dayL() ? \'\' : \'hidden\'}>${dayL()}</p>\n')
C("P.cat = sel.value; d.querySelector('#fvCv').textContent = `${IC(P.cat)} ${CN(P.cat)}`; if (P.s) save(); };", "P.cat = sel.value; delete P.th; if (!P.own && /^My (pet|photo)$/.test(P.nm)) P.nm = blank(P); d.querySelector('#fvCv').innerHTML = chip(); d.querySelector('#fwQ').textContent = ask(); d.querySelector('.fw-nm').dataset.c = P.cat; d.querySelector('#fwD').hidden = true; if (P.s) save(); };\n    const inp = d.querySelector('#fwN'), nm0 = P.own ? blank(P) : P.nm; inp.oninput = () => { const v = inp.value.trim(); P.nm = v || (P.own ? blank(P) : nm0); if (v) P.own = 1; else delete P.own; if (P.s) save(); }; inp.onkeydown = e => { if (e.key === 'Enter') inp.blur(); };")
s = s[:i] + c + s[j:]
R("if (window.__frWant) { S.frEntry =", "const want = window.__frWant && fits(P); window.__frWant = 0; window.__thm = null; if (want) { S.frEntry =")
R("${IC(P.cat)} ${CN(P.cat).toUpperCase()}", "${TI(P)} ${TN(P).toUpperCase()}", 2)
R("to enter ${nm} in ${CN(P.cat)} and see", "to enter ${nm} in ${TN(P)} and see")
R("const cn0 = CN(P.cat); shut();", "const cn0 = TN(P); shut();")
R("const nm = esc(P.nm || alName(P)), cn = CN(P.cat);", "const nm = esc(P.nm || alName(P)), cn = TN(P);")
# ---------- every other "Name your photo" box starts empty ----------
R('<input id="upNm" maxlength="16" value="${esc(sug)}" aria-label="Photo name">', '<input id="upNm" maxlength="16" value="" placeholder="Type a name" aria-label="Photo name">')
R("done(v || sug), 250)", "done(v || (window.__preCat === 'pets' ? 'My pet' : 'My photo')), 250)")
R('<input id="upNm" maxlength="16" value="${esc(sug(cat || \'pets\'))}" aria-label="Photo name">', '<input id="upNm" maxlength="16" value="" placeholder="Type a name" aria-label="Photo name">')
R("if (!typed) $('#upNm').value = sug(cat); ", "")
R("done(v || sug(cat)), 250)", "done(v || (cat === 'pets' ? 'My pet' : 'My photo')), 250)")
R('<input id="nmIn" maxlength="16" value="${esc(alName(p))}" aria-label="Photo name">', '<input id="nmIn" maxlength="16" value="${esc(p.nm || \'\')}" placeholder="Type a name" aria-label="Photo name">')
open(p, 'w', encoding='utf-8').write(s); print('frontweek ok')
