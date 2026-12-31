"""One photo ask, and it is the Free Roll (Dec 31, 10:37 and 11:11, Larry: "Thinking of replacing this pop for daily new photo free roll", "Ok"). Runs after aicat.py.
usage: python3 oneask.py in.html out.html
- Every general add a photo button opens the New Photo Daily Free Roll page instead of the "Add your photo / Any photo counts" pop. Already in today's Free Roll: the camera roll opens straight away. A button for one category still opens the camera roll. The welcome for people who have not signed up is unchanged.
- The automatic asks while voting (after sign-up, then at 15 votes) are gone. Only the mission asks.
- No photo yet: Photo Duel and Shield wait until one is in. They move to the end of the day's missions, after the Free Roll ("After your photo" on the road).
- The start page card says "New photo" instead of the category of the day.
- The "3 days done!" pop carries the free $5 Championship ticket line the old pop had."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* oneask */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
# ---- the pop ----
R("function anyPop(o) { try { tick(); } catch (e) {} const P0 =", "function anyPop(o) { try { tick(); } catch (e) {}\n    /* oneask */ if (!o.mis && !o.start && !o.first && !isNewP()) { const old = document.getElementById('dp'); if (old) old.remove(); const a = o.pre; pre = null; if (a && (a.i != null || (a.cat && a.cat !== 'any'))) roll1(a); else if (frIn()) roll1({}); else window.__frPage(); return null; }\n    const P0 =")
# ---- no automatic asks ----
R("window.__addGate = keep => { const el = anyPop({ keep }), d = document.getElementById('dp'); if (!d) return false;", "window.__addGate = keep => { return false; const d = null;")
R("window.__askPhoto = (now, gap) => { S.adAsk = { v: (S.votes || 0) + (now ? 0 : 5), gap, n: 2 }; try { save(); } catch (e) {} };", "window.__askPhoto = () => { S.adAsk = null; try { save(); } catch (e) {} };")
R("const A = S.adAsk; if (!A || !(A.n > 0)", "const A = null; if (!A || !(A.n > 0)")
# ---- missions that need a photo wait for one ----
R("function step() { const d = dy(); if (d.cu) { d.sk.shift(); d.cu = 0; } else d.i++;", "const waits = x => (x === 'duel' || x === 'shield') && !mine().length;\n    function step() { const d = dy(); if (d.cu) { d.sk.shift(); d.cu = 0; } else d.i++; while (d.i < d.L.length && waits(d.L[d.i])) { (d.wt = d.wt || []).push(d.L[d.i]); d.sk.push(d.L[d.i]); d.i++; }")
R("const x = dNow(), k = DS[x]; ownT = Date.now(); d.gap = 0;", "if (!d.cu && waits(dNow())) { d.i--; step(); return; } const x = dNow(), k = DS[x]; ownT = Date.now(); d.gap = 0;")
R("${sk && !dn ? '<small>Skipped</small>' : ''}", "${sk && !dn ? `<small>${waits(x) ? 'After your photo' : (d.wt || []).includes(x) ? 'Coming up' : 'Skipped'}</small>` : ''}")
# ---- the ticket on the week pop ----
R("    return `<div class=\"ay-w\"><h4>${title}</h4>", "    if (window.__ayTk) return `<div class=\"ay-t oa-t\"><img src=\"${AYA.tstar}\" alt=\"\"><b>${tk}</b></div>`;\n    return `<div class=\"ay-w\"><h4>${title}</h4>")
R("${strip()}<p class=\"wk-n\">${q.n < 5 ? '' : ''}${wkGoal()}</p>`, cta: 'Keep voting'", "${strip()}${/^7 days/.test(wkGoal()) ? '' : `<p class=\"wk-n\">${wkGoal()}</p>`}${(() => { window.__ayTk = 1; try { return ayWeek(); } finally { window.__ayTk = 0; } })()}`, cta: 'Keep voting'")
# ---- start page: any new photo, not the day's category (missed by rollany.py) ----
R('<em>${W}’s Free Roll</em><b class="hh-t">${T[n]}</b>', '<em>${W}’s Free Roll</em><b class="hh-t oa-n">New photo</b>')
R("</svg>Enter a photo for free</button>", "</svg>Add a new photo free</button>")
P = 'html:is(#oaA,#oaB,#oaC,#oaD,#oaE,html) body:is(#oaF,#oaG,#oaH,#oaI,#oaJ,body) #dp '
css = 'html:is(#oaA,#oaB,#oaC,#oaD,#oaE,html) body:is(#oaF,#oaG,#oaH,#oaI,#oaJ,body) #landing .hh .hh-t.oa-n{font-size:clamp(20px,6.3vw,27px)!important;white-space:nowrap!important;line-height:1.7!important}' + P + '.oa-t{display:flex!important;align-items:center;justify-content:center;gap:10px;margin:2px 0 14px;padding:7px 10px;border-radius:14px;background:linear-gradient(90deg,#FFE48F,#FFF1C2 50%,#FFE48F)}' + P + '.oa-t img{height:36px!important;width:auto!important}' + P + '.oa-t b{font:900 15.500px/1.18 Fraunces,Georgia,serif;color:#0B1550;text-align:center}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* oneask css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('oneask ok')
