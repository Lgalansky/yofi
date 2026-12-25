"""Grab and Guard work together (Dec 25, 11:14, user: "Perfect" to the five preview pictures). Runs last, after grabhub.py.
usage: python3 grabguard.py in.html out.html
- The names stay Grab and Guard (user: keep the guard dog), "Protected" is the label on a safe photo.
- Three Guard Dogs on the reels open Guard, where the player picks the photo to protect, then "Back to voting". Leaving without picking puts the dog on the best photo under 80, as before. With no photo to guard, the old pop still shows.
- The icon opens Guard while a rival's grab hasn't been looked at (red 1 on the icon and on the Guard tab), otherwise Grab.
- The grabbed photo (countdown, Win back free, buy back) moves from Grab to Guard. Each unprotected photo shows the points left to 80 and Improve."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* grabguard */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("""alt="">Grab</button><button class="${g ? 'on' : ''}" data-rvt="guard"><img src="${a.shield || ''}" alt="">Guard</button>""",
  """alt="">Grab</button><button class="${g ? 'on' : ''}" data-rvt="guard"><img src="${a.shield || ''}" alt="">Guard${!g && window.__ghNew() ? '<i class="sh-n">1</i>' : ''}</button>""")
# the icon lands on Shield while something new has happened, otherwise on Rivals
R("window.__rvOpen('rivals'); }; sh.appendChild(g);", "window.__rvOpen(window.__ghNew && window.__ghNew() ? 'guard' : 'rivals'); }; sh.appendChild(g);")
R("if (hp && S.grSeen !== heldK(hp)) {", "if (hp && RV.tab === 'guard' && S.grSeen !== heldK(hp)) {")
# the grabbed card moves from Rivals to Shield
R("const hero = held ? `<div class=\"rv-hero\">", "const hero = held && RV.tab === 'guard' ? `<div class=\"rv-hero\">")
R("    return `${hero}${held ? `<h3 class=\"rv-h3\">Your rivals", "    if (RV.tab === 'guard') return held ? hero : '';\n    return `${hero}${0 ? `<h3 class=\"rv-h3\">Your rivals")
R("window.__rvTab = t =>", """/* grabguard */ window.__ghDogWin = () => { if (!window.__shTarget || !window.__shTarget()) return false; window.__ghDog = 1; RV.dog = 1; RV.fx = null; RV.mode = null; setTimeout(() => { if ($('#panes').dataset.at !== 'judge') return dogEnd(); window.__rvOpen('guard'); RV.dogOn = 1; }, 1750); return true; };
  // left without picking: the dog goes to the best photo under 80
  const dogEnd = () => { const w = RV.dog === 1; RV.dog = RV.dogOn = 0; window.__ghDog = 0; if (w) { const t = window.__shPlace(); if (t) toast(`Guard Dog is on ${alName(t)}`); try { vfShPaint(); } catch (e) {} } };
  setInterval(() => { try { if (RV.dogOn && ($('#panes').dataset.at !== 'studio' || RV.tab !== 'guard')) dogEnd(); } catch (e) {} }, 250);
  const dogOn = id => { const p = (S.photos || []).find(x => x.id === id); if (!p || RV.dog !== 1 || !(S.shields > 0)) return; S.shields--; p.shield = 1; RV.dog = 2; RV.dogNm = alName(p); window.__ghDog = 0; save(); try { vfShPaint(); } catch (e) {} renderGalleries(); $('#studio').scrollTop = 0; };
  window.__rvTab = t =>""")
R("const place = () => { let t = null", "window.__shTarget = () => target(); window.__shPlace = () => place(); const place = () => { if (window.__ghDog) return null; let t = null")
# three dogs on the reels open Guard
R("S.shields = Math.min(VF_MAXSH, (S.shields || 0) + 1); save(); vfShPaint(); setTimeout(() => { t.remove(); try { const m", "S.shields = Math.min(VF_MAXSH, (S.shields || 0) + 1); save(); if (window.__ghDogWin && window.__ghDogWin()) { t.remove(); return; } vfShPaint(); setTimeout(() => { t.remove(); try { const m")
R("g.querySelectorAll('[data-ghmv]')", "g.querySelectorAll('[data-guard]').forEach(b => b.onclick = () => dogOn(b.dataset.guard)); g.querySelectorAll('[data-ghmv]')")
# winning a photo back belongs to the Guard side
R("const g = RV.tab === 'guard', a =", "const g = RV.tab === 'guard' || (RV.tab === 'pick' && RV.mode === 'back'), a =")
R("backTo = back ? `<button class=\"rv-backlk\" data-rvt=\"rivals\">‹ Rivals</button>`", "backTo = back ? `<button class=\"rv-backlk\" data-rvt=\"guard\">‹ Guard</button>`")
R("RV.tab = RV.mode === 'back' ? 'rivals' : 'target'; RV.mode = null; return RV.tab === 'rivals' ? rivalsView()", "RV.tab = RV.mode === 'back' ? 'guard' : 'target'; RV.mode = null; return RV.tab === 'guard' ? guardView()")
R("hub && document.querySelector('#studio .gh-w')", "hub && document.querySelector('#studio .gh-r')")
a = s.index("    const row = p => { const k = rank(p); return `<div class=\"gh-r"); b = s.index("  function tabs() { if (HUB[RV.tab])")
s = s[:a] + """    const row = p => { const k = rank(p), v = p.s.total; return `<div class="gh-r shx-no k${k}"><img class="gh-ph" src="${p.src}" alt=""><span class="gh-n"><b>${pn(alName(p))}</b>${k === 1 ? '<small>Protected · blocks 1 grab</small>' : k === 3 ? '<small>Protected for good</small>' : `<span class="sh-bar"><i style="width:${Math.round(v / 80 * 100)}%"></i></span><small>${80 - v} point${80 - v === 1 ? '' : 's'} to go</small>`}</span>${k === 1 ? `<button class="sh-dg" data-ghmv aria-label="Move Guard Dog"><img class="gh-d" src="${art.shield || ''}" alt=""></button>` : k === 3 ? '<span class="sh-ok" aria-label="Protected"><svg viewBox="0 0 24 24" width="50" height="50"><path d="M12 1.800 4 5v6.500c0 5 3.400 9 8 10.700 4.600-1.700 8-5.700 8-10.700V5z" fill="#3d73c4" stroke="#fff" stroke-width="1.400"/><path d="m8 12 2.800 2.800L16 9.300" fill="none" stroke="#fff" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round"/></svg></span>' : RV.dog === 1 ? `<button class="rv-btn gh-b" data-guard="${p.id}">Guard</button>` : `<button class="rv-btn sh-im" data-imp="${p.id}">Improve</button>`}</div>`; };
    const O = [2, 1, 3], L2 = L.filter(p => !p.heldBy).sort((a, b) => O.indexOf(rank(a)) - O.indexOf(rank(b)) || b.s.total - a.s.total), held = L.some(p => p.heldBy);
    return `${rivalsView()}${L.length && !L2.length ? '' : L.length ? `${held ? '<h3 class="rv-h3">Protect the rest</h3>' : `${RV.dog ? `<div class="rlg" role="heading" aria-level="2" aria-label="Guard Dog!"><b>Guard Dog!</b><span>${`<i><img src="${art.shield || ''}" alt=""></i>`.repeat(3)}</span></div>` : '<h2 class="rv-h top">Guard your photos</h2>'}`}<p class="rv-sub">${RV.dog === 1 ? 'Pick a photo to protect' : RV.dog === 2 ? `${pn(RV.dogNm)} is protected` : 'Reach 80 points to protect a photo'}</p>${RV.dog === 2 ? '<button class="rv-btn navy sh-bv" data-vote>Back to voting</button>' : ''}${L2.map(row).join('')}` : '<div class="gh-w"><b>Add a photo to start earning</b><button class="rv-btn navy" data-rvadd>Add a photo</button></div>'}`; }
""" + s[b:]
P = 'html:is(#ghA,#ghB,#ghC,#ghD,#ghE,#ghF,#ghG,#ghH,#ghQ,html) body:is(#ghI,#ghJ,#ghK,#ghL,#ghM,#ghN,#ghO,#ghP,body)'
C = """
@ .rv-tabs.gh-t>button{position:relative}
@ .sh-n{position:absolute;top:-9px;right:-3px;min-width:24px;height:24px;border-radius:99px;background:#E3262E;color:#fff;border:2.500px solid #fff;font:900 15px/24px "Nunito Sans",sans-serif;font-style:normal;text-align:center}
@ .sh-bar{display:block;height:10px;margin-top:8px;border-radius:9px;background:#E8DDBF;overflow:hidden} @ .sh-bar i{display:block;height:100%;border-radius:9px;background:#3d73c4}
@ .gh-r .rv-btn.sh-im{width:auto;min-height:44px;margin:0;padding:0 16px;font-size:17px;flex:none;white-space:nowrap}
@ .gh-r .rv-btn.sh-im{background:linear-gradient(#FFE27A,#F5B81F 55%,#DB9310)!important;color:#4A2E00!important;border:0!important;border-radius:99px!important;font-family:Fraunces,serif!important;font-weight:900!important;box-shadow:inset 0 2px 2px rgba(255,255,255,.7),0 5px 0 #A86A06!important}
@ .gh-r .rv-btn{min-width:92px} 
@ .rv-btn.sh-bv{width:100%;margin:2px 0 16px}
@ .sh-dg{border:0;background:none;padding:0;flex:none} @ .sh-ok{flex:none;width:56px;display:grid;place-items:center}
""".replace('@ ', P + ' ')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* grabguard css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('grabguard ok')
