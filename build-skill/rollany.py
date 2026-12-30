"""The Daily Free Roll takes any photo (Dec 31, 00:30, Larry). Runs after nokids.py.
usage: python3 rollany.py in.html out.html
- No category of the day in the Free Roll: any of the player's photos can enter (each photo still gets one go). The best one that has not played yet is picked; swipe or dots show the other best ones (8 at most).
- The "add another" slide is gone. One "Add a new photo" button sits under the photo; the new photo goes straight in.
- Everything that named the day's category for the Free Roll now says "your best photo" (Larry, 00:32: "it just enter your best photo"): Games row, mission pop, start of the day pop, add-a-photo pop, How to play, level 1 mission. The weekly themes (Your week) are untouched."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* rollany */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
# ---- any photo fits ----
R("window.__frFit = () => FRC[cat()] || [];", "/* rollany */ const ANY = []; ANY.includes = () => true; window.__frFit = () => ANY;")
R("window.__frUsedUp = () => (S.photos || []).some(p => p.src && !p.heldBy && (FRC[cat()] || []).includes(p.cat) && tnUsed('fr', p));", "window.__frUsedUp = () => (S.photos || []).some(p => p.src && p.s && !p.card && !p.heldBy && tnUsed('fr', p));")
R("const e = entry(), fit = FRC[cat()] || [], mine = (S.photos || []).filter(p => p.src && !p.heldBy && fit.includes(p.cat) && !tnUsed('fr', p)).slice(0, 24);", "const e = entry(), mine = (S.photos || []).filter(p => p.src && p.s && !p.card && !p.heldBy && !tnUsed('fr', p)).sort((a, b) => b.s.total - a.s.total).slice(0, 8);")
R("<p class=\"frp-es\">Add a ${cat().toLowerCase()} photo to enter free.</p>", "<p class=\"frp-es\">Add a photo to enter free.</p>")
R("Enter a ${cat().toLowerCase()} photo</b>", "Enter a photo</b>")
R("return P.th ? P.th === window.__fwToday() : f.includes('any') || f.includes(P.cat); };", "return f.includes(P.cat); };")
# ---- adding a photo for the Free Roll: no theme, it goes in by itself ----
R("window.__frAdd = !first && a && a.i === wkI() ? Date.now() : 0;", "window.__frAdd = !first && a && (a.fr || a.i === wkI()) ? Date.now() : 0;")
R("window.__frRoll = () => rollT(wkI());", "window.__frRoll = () => roll1({ fr: 1 });")
R("if (window.__frAdd && Date.now() - window.__frAdd < 3000) { addFor(wkI()); return; }", "if (window.__frAdd && Date.now() - window.__frAdd < 3000) { roll1({ fr: 1 }); return; }")
R("if (window.__frWant) { window.__frWant = 0; addFor(wkI()); return; }", "if (window.__frWant) { window.__frWant = 0; roll1({ fr: 1 }); return; }")
R("window.__pick1({ thm: window.__fwToday() }); return; }", "window.__pick1({ fr: 1 }); return; }")
R("window.__frWant = o.thm ? 1 : 0;", "window.__frWant = o.thm || o.fr ? 1 : 0;")
R("if (e) { el.remove(); goVote(); return; } roll({ i: t, cat: window.__frcOf(c)[0] }); };", "if (e) { el.remove(); goVote(); return; } roll({ fr: 1 }); };")
R("`${esc(alName(e))}’s in!`) : c}</b>", "`${esc(alName(e))}’s in!`) : 'Your best photo'}</b>")
# ---- words ----
R("`<u>$100</u> · ${c}`", "'<u>$100</u> · Best photo'", 2)
R("`${one[0].toUpperCase() + one.slice(1)} photos · top 3 win`", "'Your best photo · top 3 win'")
R("title: `${one[0].toUpperCase() + one.slice(1)} Day`", "title: 'Daily Free Roll'")
R("Enter one photo in today’s category, free.", "Enter your best photo, free. Each photo gets one go.")
R('<b class="mr-un">Today: ${c}</b>Winners ', '<b class="mr-un">Enter your best photo</b>Winners ')
R(" at 8 PM.<br>Any photo earns you 50 coins.`, cta: `Enter a ${oneC()} photo`, onCta: () => setTimeout(roll, 260), later: 'Add any other photo', onLater: () => setTimeout(anyPh, 260) });", " at 8 PM.<br>Entering earns you 50 coins.`, cta: 'Enter free', onCta: () => setTimeout(() => window.__frPage(), 260), later: '', onLater: null });")
R("t: () => `Get a ${frC()} photo to 70`", "t: () => 'Get a photo to 70'")
R("Add your own ${frC().toLowerCase()} photo to enter", "Add your own photo to enter")
R("<li><i>📷</i>Add a ${one1} photo, free. Each photo gets one go</li>", "<li><i>📷</i>Enter your best photo, free. Each photo gets one go</li>")
R("rw: '$100', b: 'Add photo', v: m => mine()", "rw: '$100', b: 'Enter free', v: m => mine()")
# ---- the page ----
R("const c = cn(cat ? cat.textContent : ''), sing", "const c = 'Any', sing")
R("<span>Today’s category:</span><b>${c}</b></span>`;", "<b>${inn ? 'Your photo is in!' : window.__frUsedUp && window.__frUsedUp() && !ent.querySelector('.frp-th') ? 'Enter a new photo' : 'Enter your best photo'}</b></span>`;")
R("(window.__rollPic || {})[c] || (window.__rollPic || {}).Nature", "(window.__rollPic || {}).Pets")
R("one1 = sing || 'photo'", "one1 = 'photo'")
R("const T = B.length + 1, dots", "const T = B.length, dots")
R("dots.hidden = T > 9;", "dots.hidden = T < 2;")
R("(w.classList.toggle('fc-add', add)", "(w.classList.toggle('fc-add', add)", 0)
R("w.appendChild(a); });\n      w.appendChild(dots);", "if (T > 1) w.appendChild(a); });\n      w.appendChild(dots);")
R("if (x0 === null) return; const d = e.changedTouches[0].clientX - x0; x0 = null; if (Math.abs(d) > 40)", "if (x0 === null) return; const d = e.changedTouches[0].clientX - x0; x0 = null; if (T > 1 && Math.abs(d) > 40)")
R("'<p class=\"rd-ch\">Choose your photo</p>'", "''")
R("main.appendChild(nm); { const dt = main.querySelector('.fc-dots'); if (dt) main.appendChild(dt); }", "main.appendChild(nm); { const dt = main.querySelector('.fc-dots'); if (dt) main.appendChild(dt); } if (th && !inP) { const ab = document.createElement('button'); ab.type = 'button'; ab.className = 'ra-add'; ab.innerHTML = '<i>+</i>Add a new photo'; ab.onclick = () => window.__frAddGo(); main.appendChild(ab); }")
s = s.replace("? 'new ' : ''}${one1} photo`)}", "? 'new ' : ''}photo`)}").replace("Got a ${window.__frUsedUp && window.__frUsedUp() ? 'new ' : ''}${one1} photo?", "Got a ${window.__frUsedUp && window.__frUsedUp() ? 'new ' : ''}photo?")
R("!th ? `Add a ${one1} photo` : 'Enter free'", "!th ? `Add a ${window.__frUsedUp && window.__frUsedUp() ? 'new ' : ''}photo` : 'Enter free'")
P = 'html:is(#raA,#raB,#raC,#raD,#raE,#raF,#raG,#raH,#raI,#raJ,#raK,#raL,#raM,#raN,html) body:is(#raO,#raP,#raQ,#raR,#raS,#raT,#raU,#raV,#raW,#raX,#raY,#raZ,body) #sheet .frp.sf.fc.rwd '
J = lambda L: ''.join(P + a + '{' + b + '}' for a, b in L)
css = J([('.sf-cat .rd-ic', 'display:none!important'), ('.sf-cat', 'justify-content:center!important;margin-bottom:10px!important'), ('.sf-cat>b', 'font-size:28px!important;white-space:nowrap'), ('.rd-ch', 'display:none!important'), ('.ra-add', 'display:flex;align-items:center;justify-content:center;gap:8px;margin:2px auto 13px;padding:0 20px;height:44px;border:0;border-radius:99px;background:#DCE8FF;color:#1546D2;font:800 17px/1 "Nunito Sans",sans-serif;cursor:pointer'),
 ('.ra-add i', 'display:grid;place-items:center;width:22px;height:22px;border-radius:50%;background:#1546D2;color:#fff;font:900 18px/1 "Nunito Sans",sans-serif;font-style:normal;padding-bottom:2px;box-sizing:border-box'),
 ('.ra-add:focus-visible', 'outline:3px solid #1546D2;outline-offset:2px'), ('.fc-ph:not(.fc-no)', 'height:168px!important')])
css += '@media(max-width:380px){' + J([('.sf-cat>b', 'font-size:25px!important')]) + '}'
css += '@media(max-height:750px){' + J([('.sf-cat', 'margin-bottom:7px!important'), ('.fc-ph:not(.fc-no)', 'height:112px!important'), ('.ra-add', 'height:38px;margin:0 auto 8px;font-size:15.500px')]) + '}'
css += '@media(max-height:690px){' + J([('.fc-ph:not(.fc-no)', 'height:96px!important'), ('.ra-add', 'height:36px;margin-bottom:7px')]) + '}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* rollany css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('rollany ok')
