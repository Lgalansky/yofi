"""Grabs in one place (Dec 25, 10:52, user: "I like the icon. Let's build it"). Runs last, after grabword.py.
usage: python3 grabhub.py in.html out.html
- A raccoon icon beside the reels opens Grabs, with a red 1 while a rival has your photo and you haven't looked yet. It appears once grabs unlock after Lake Como. No fourth menu button. The speaker moves to the Photo Bank tab line and the 2x badge to the right of the reels.
- Grabs has two sides: Grab (who has your photo, rivals to grab from) and Guard (each photo: taken, guarded or not). Rivals leaves the Gallery menu.
- "Win <photo> back · Free" is the main button on the raided card, the come-back pop-up, the Photo Bank and the Gallery. It is the duel the app already had, and now uses one of the day's grabs. Buying back is the link; it is the main button only when no grabs are left or there is no other photo to play."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* grabhub */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
# ---- tabs ----
R("  function tabs() { return `<div class=\"rv-tabs\">", """  /* grabhub */ const HUB = { rivals: 1, target: 1, pick: 1, guard: 1 };
  const heldP = () => (S.photos || []).find(p => p.heldBy && p.s), heldK = p => p.id + ':' + (p.heldAt || 0), canWin = p => left() > 0 && (S.photos || []).some(x => x.s && !x.card && !x.heldBy && x.id !== p.id);
  window.__ghNew = () => { const p = heldP(); return !!(p && S.grSeen !== heldK(p)); }; window.__ghHub = () => !!HUB[RV.tab];
  // every "get it back" route goes to the free duel; asking to buy (or having no way to play) opens the 1,000 coin buy-back
  { const _buy = window.__bbBuy; window.__bbBuy = (id, direct, ask) => { const p = (S.photos || []).find(x => x.id === id && x.heldBy); if (!p) return; if (direct || ask || !canWin(p)) { window.__rgOk = Date.now() + 3e4; return _buy(id, direct); } try { closeSheet(); } catch (e) {} RV.win = 0; RV.mode = 'back'; RV.t = id; RV.me = null; RV.fx = null; RV.h = p.heldBy; return window.__rvOpen('pick'); }; window.__ghCan = id => { const p = (S.photos || []).find(x => x.id === id && x.heldBy); return !!(p && canWin(p)); }; }
  function guardView() { const L = (S.photos || []).filter(p => p.s && !p.card), rank = p => p.heldBy ? 0 : p.shield ? 1 : p.s.total >= 80 ? 3 : 2, art = window.__reelArt || {};
    const hrs = p => { const m = Math.max(1, Math.round(((p.heldAt || Date.now()) + RH_MS - Date.now()) / 6e4)); return m >= 60 ? `${Math.floor(m / 60)}h${m % 60 ? ` ${m % 60}m` : ''}` : `${m}m`; };
    const row = p => { const k = rank(p); return `<div class="gh-r k${k}"><img class="gh-ph" src="${p.src}" alt=""><span class="gh-n"><b>${pn(alName(p))}</b><small>${k === 0 ? `${esc(rvName(p.heldBy))} has it<br>Back in ${hrs(p)}` : k === 1 ? 'Guard Dog on duty' : k === 3 ? 'Diamond · can’t be grabbed' : 'Not guarded'}</small></span>${k === 0 ? `<button class="rv-btn gh-b" data-back="${p.id}">Win back</button>` : k === 1 ? `<img class="gh-d" src="${art.shield || ''}" alt="">` : k === 3 ? '<span class="gh-d dm" aria-hidden="true">💎</span>' : `<button class="gh-d no" data-ghmv aria-label="Guard ${esc(alName(p))}">+</button>`}</div>`; };
    return `<h2 class="rv-h top">Guard your photos</h2><p class="rv-sub">Each Guard Dog blocks one grab</p>${L.length ? L.slice().sort((a, b) => rank(a) - rank(b) || b.s.total - a.s.total).map(row).join('') + '<div class="gh-w"><b>Match the crowd to win Guard Dogs</b><button class="rv-btn navy" data-vote>Vote now</button></div>' : '<div class="gh-w"><b>Add a photo to start earning</b><button class="rv-btn navy" data-rvadd>Add a photo</button></div>'}`; }
  function tabs() { if (HUB[RV.tab]) { const g = RV.tab === 'guard', a = window.__reelArt || {}; return `<div class="gh-top"><button class="gh-bk" data-vote aria-label="Back to voting"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="rv-tabs gh-t"><button class="${g ? '' : 'on'}" data-rvt="rivals"><img src="${a.steal || ''}" alt="">Grab</button><button class="${g ? 'on' : ''}" data-rvt="guard"><img src="${a.shield || ''}" alt="">Guard</button></div></div>`; } return `<div class="rv-tabs">""")
R("[['album', 'Cards']] : [], [['rivals', 'Rivals'], ['history', 'History']])", "[['album', 'Cards']] : [], [['history', 'History']])")
R(": RV.tab === 'target' && RV.h ? targetView(RV.h) : rivalsView()}</div>`; bind(g);", ": RV.tab === 'target' && RV.h ? targetView(RV.h) : RV.tab === 'guard' ? guardView() : rivalsView()}</div>`; bind(g); if (HUB[RV.tab]) { const hp = heldP(); if (hp && S.grSeen !== heldK(hp)) { S.grSeen = heldK(hp); save(); } g.querySelectorAll('[data-ghmv]').forEach(b => b.onclick = () => { if ((S.photos || []).some(p => p.shield && !p.heldBy && p.s && p.s.total < 80)) window.__shMove(); else toast('Match the crowd to win a Guard Dog'); }); g.querySelectorAll('[data-buy]').forEach(b => b.onclick = () => window.__bbBuy(b.dataset.buy, 0, 1)); }")
# ---- the raided card: free duel first ----
R("""<button class="rv-btn" data-back="${held.id}">Buy ${esc(alName(held))} back · ${window.__bbTxt ? window.__bbTxt() : '1,000 🪙'}</button>
          <button class="rv-lk" data-raid="${held.heldBy}">Raid ${esc(rvName(held.heldBy))}’s gallery</button>""",
"""${canWin(held) ? `<button class="rv-btn gh-b" data-back="${held.id}">Win ${esc(alName(held))} back · Free</button><button class="rv-lk" data-buy="${held.id}">Buy it back · ${window.__bbTxt ? window.__bbTxt() : '1,000 🪙'}</button>` : `<button class="rv-btn" data-back="${held.id}">Buy ${esc(alName(held))} back · ${window.__bbTxt ? window.__bbTxt() : '1,000 🪙'}</button>`}""")
# ---- a win-back uses one of the day's grabs ----
R("if (!back) { if (!left()) { toast('No raids left today · back tomorrow'); return; } stlDay().n++; }", "if (!left()) { toast('No raids left today · back tomorrow'); return; } stlDay().n++;")
R("data-start ${back || n ? '' : 'disabled'}>${back ? 'Win it back · Free' : n ? 'Start raid · Free' : 'No raids left today'}", "data-start ${n ? '' : 'disabled'}>${!n ? 'No raids left today' : back ? 'Win it back · Free' : 'Start raid · Free'}")
R("${back ? 'Free · doesn’t use a raid' : `Uses 1 of ${n} raid${n === 1 ? '' : 's'} left today`}", "Uses 1 of ${n} raid${n === 1 ? '' : 's'} left today")
# ---- come-back pop-up, Photo Bank ----
R("cta: hp ? `Buy it back · ${bbTxt()}` : 'Back to voting', onCta: () => { if (hp) { try { window.__bbBuy(st.pid, 1); } catch (e) {} } }", "cta: hp ? (window.__ghCan && window.__ghCan(hp.id) ? 'Win it back · Free' : `Buy it back · ${bbTxt()}`) : 'Back to voting', onCta: () => { if (hp) { try { window.__bbBuy(st.pid, window.__ghCan && window.__ghCan(hp.id) ? 0 : 1); } catch (e) {} } }")
R("go: 'Buy back', gc: '', act:", "go: window.__ghCan && window.__ghCan(held.id) ? 'Win back' : 'Buy back', gc: window.__ghCan && window.__ghCan(held.id) ? 'ghf' : '', act:")
R("""data-wb="${p.id}">Buy back</button>""", """data-wb="${p.id}">${window.__ghCan && window.__ghCan(p.id) ? 'Win back' : 'Buy back'}</button>""")
R("""<button type="button" class="gx-i" data-gximp>${held ? 'Win back'""", """<button type="button" class="gx-i${held && window.__ghCan && window.__ghCan(p.id) ? ' ghf' : ''}" data-gximp>${held ? 'Win back'""")
# the buy-back pop-up may open over the Grabs page (the no-pops-during-a-grab rule used to swallow it)
R("celebrate = function (o) { if (!window.__rgBusy()) return _cel.apply(this, arguments);", "celebrate = function (o) { if (!window.__rgBusy() || (window.__rgOk || 0) > Date.now()) return _cel.apply(this, arguments);")
# ---- the icon beside the reels ----
R("spk.style.top = Math.round(m - spk.offsetHeight / 2) + 'px';", "spk.style.top = Math.round(b - r.top + (tab.offsetHeight - spk.offsetHeight) / 2 - 3) + 'px';")
R("el.style.display = spk.style.display = ok ? '' : 'none'; /* boosts */", "el.style.display = spk.style.display = ok ? '' : 'none'; { let g = document.getElementById('vGrab'); const on = ok && S.user && window.__mrGrab && window.__mrGrab(); if (!on) { if (g) g.remove(); } else { if (!g) { g = document.createElement('button'); g.type = 'button'; g.id = 'vGrab'; g.innerHTML = `<img src=\"${ART.steal}\" alt=\"\"><i hidden>1</i>`; g.onclick = () => { S.rlSpHold = 0; window.__rvOpen('rivals'); }; sh.appendChild(g); } const nw = window.__ghNew && window.__ghNew(); g.lastChild.hidden = !nw; g.setAttribute('aria-label', nw ? 'Grabs, a rival has your photo' : 'Grabs'); g.style.top = Math.round(parseFloat(el.style.top || 0) + el.offsetHeight / 2 - g.offsetHeight / 2) + 'px'; g.style.zIndex = el.style.zIndex || 5; } } /* boosts */")
s = s.replace("${ART.steal}", "${(window.__reelArt || {}).steal || ''}").replace("S.rlSpHold = 0; ", "")
# ---- tester's button (preview only, with reeltest.py) ----
R("""id="mRl">Test: play every reel win</button>""", """id="mRl">Test: play every reel win</button><button class="btn quiet block" id="mGr">Test: a rival grabs your photo</button>""")
R("/* reeltest */ if ($('#mRl'))", "if ($('#mGr')) $('#mGr').onclick = () => { closeSheet(); if (!(S.photos || []).some(p => p.s && !p.card && p.s.total < 80)) { toast('Add a photo first'); return; } window.__rlT = 1; S.shields = 0; (S.photos || []).forEach(p => { p.shield = 0; p.heldBy = null; p.heldAt = null; }); if (S.stl) S.stl.n = 0; S.awayNews = null; save(); $('#segJudge').click(); setTimeout(() => window.__raidAway(), 900); };\n  /* reeltest */ if ($('#mRl'))")
P = 'html:is(#ghA,#ghB,#ghC,#ghD,#ghE,#ghF,#ghG,#ghH,html) body:is(#ghI,#ghJ,#ghK,#ghL,#ghM,#ghN,#ghO,#ghP,body)'
BL = "background:linear-gradient(#5C8BFF,#1746D1 55%,#0F33A8)!important;color:#fff!important;border:0!important;box-shadow:inset 0 2px 2px rgba(255,255,255,.55),0 5px 0 #0A2580!important;font-family:Fraunces,serif!important;font-weight:900!important;border-radius:99px!important;text-shadow:0 1px 2px rgba(0,0,40,.45)!important"
C = """
@ #vGrab{position:absolute;left:14px;width:54px;height:54px;padding:0;border:2.500px solid #fff;border-radius:16px;background:#F9EEDB;box-shadow:0 0 0 1.500px #D98C05,0 4px 10px rgba(20,30,70,.35)}
@ #vGrab img{width:100%;height:100%;border-radius:13px;object-fit:cover;display:block}
@ #vGrab i:not([hidden]){position:absolute;top:-11px;right:-11px;min-width:24px;height:24px;border-radius:99px;background:#E3262E;color:#fff;border:2.500px solid #fff;font:900 15px/24px "Nunito Sans",sans-serif;text-align:center;font-style:normal;box-shadow:0 2px 5px rgba(20,30,70,.35);animation:ghPop 1.8s ease-in-out infinite}
@ #rlSnd{right:22px!important;width:31px!important;height:31px!important} @ #rlSnd svg{width:19px!important;height:19px!important}
@ #rlX2{left:auto!important;right:14px!important}
@ #studio .gx-i.ghf,@ #shell #judge #eaCard .ea-go.ghf{%B}
@ .gh-top{display:flex;align-items:center;gap:10px;margin:2px 0 12px}
@ .gh-bk{flex:none;width:48px;height:48px;padding:0;border:0;border-radius:50%;display:grid;place-items:center;color:#fff;background:linear-gradient(#2F55A0,#1D3A78);box-shadow:0 0 0 2px #F0C24B,0 4px 0 #C4932B}
@ .rv-tabs.gh-t{flex:1;min-width:0;display:grid!important;grid-template-columns:1fr 1fr;gap:5px!important;margin:0!important;padding:5px!important}
@ .rv-tabs.gh-t>button{display:flex!important;align-items:center;justify-content:center;gap:8px;height:42px!important;padding:0!important;font:900 19px/1 Fraunces,serif!important}
@ .rv-tabs.gh-t img{width:32px;height:32px;border-radius:9px;object-fit:cover}
@ .rv-fun .rv-btn.navy:not([disabled]),@ .rv-fun .rv-btn.gh-b,@ .rv-fun .rv-btn[data-vote]{%B}
@ .gh-r{display:flex;align-items:center;gap:12px;margin:0 0 11px;padding:11px 13px;border-radius:20px;background:#FFFDF3;box-shadow:0 0 0 2px #E8DDBF,0 4px 0 #E3D3A6;text-align:left}
@ .gh-r.k0{background:#F6EAFB;box-shadow:0 0 0 2px #DCC6EA,0 4px 0 #CDB2DF}
@ .gh-ph{flex:none;width:72px;height:72px;border-radius:15px;object-fit:cover}
@ .gh-n{flex:1;min-width:0} @ .gh-n b{display:block;font:900 21px/1.1 Fraunces,serif;color:#8E2530;overflow-wrap:anywhere} @ .gh-n small{display:block;margin-top:5px;font:800 15.500px/1.25 "Nunito Sans",sans-serif;color:#2D4E86}
@ .rv-btn.gh-b{width:100%} @ .gh-r .rv-btn.gh-b{width:auto;min-height:44px;margin:0;padding:0 17px;font-size:17px;white-space:nowrap;flex:none}
@ .gh-d{flex:none;width:56px;height:56px;border-radius:14px;object-fit:cover;box-sizing:border-box} @ .gh-d.dm{display:grid;place-items:center;font-size:34px}
@ .gh-d.no{display:grid;place-items:center;border:2.500px dashed #9AA6C4;background:none;color:#5B6785;font:900 26px/1 Fraunces,serif;padding:0}
@ .gh-w{margin:16px 0 0;padding:16px;border-radius:22px;background:#E4ECFB;text-align:center} @ .gh-w b{display:block;font:900 20px/1.2 Fraunces,serif;color:#14213D}
@media (max-height:780px){ @ #vGrab{width:48px;height:48px;left:12px} @ #rlX2{right:8px!important} }
@media (prefers-reduced-motion:reduce){ @ #vGrab i:not([hidden]){animation:none} }
@keyframes ghPop{0%,70%,100%{transform:none}80%{transform:scale(1.22)}90%{transform:scale(.95)}}
""".replace('%B', BL).replace('@media', '%m').replace('@keyframes', '%k').replace('@ ', P + ' ').replace('%m', '@media').replace('%k', '@keyframes')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* grabhub css */' + C + '</style>\n' + """<script>/* grabhub: while Grabs is open, no menu button looks pressed; the Guard side follows changes */
(() => { let sig = ''; setInterval(() => { try { const g = document.getElementById('segStudio'), pn = document.getElementById('panes'); if (!g || !pn) return; const at = pn.dataset.at === 'studio', hub = at && window.__ghHub && window.__ghHub(); if (at) { const v = String(!hub); if (g.getAttribute('aria-pressed') !== v) g.setAttribute('aria-pressed', v); } const G = hub && document.querySelector('#studio .gh-w'), S = G && window.__mrTest && window.__mrTest.S(); if (!S) { sig = ''; return; } const n = (S.photos || []).map(p => p.id + (p.shield ? 1 : 0) + (p.heldBy || '')).join(); if (sig && sig !== n && window.__rvOpen) window.__rvOpen('guard'); sig = n; } catch (e) {} }, 250); })();</script>\n""" + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('grabhub ok')
