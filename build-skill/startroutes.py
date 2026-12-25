"""Start page: two clear routes (Dec 25, 12:02, user: "the daily free roll should open the daily free roll pop. The other buttons maybe open the voting for sign up offer. But we need to add the right CTA. Start voting free."). Runs last, after grabguard.py.
usage: python3 startroutes.py in.html out.html
1. "Enter a photo for free" and "real cash" open the Daily Free Roll pop over the start page; its Add button opens the camera roll for today's category. It asks for 20 votes on the first day (as in the app), not 50.
2. The six pictures and a new "Start voting free" button open the welcome voting (5 votes, 50 coins). "Need inspiration?" becomes "Vote for your favourites". The first pair matches the picture tapped where there are photos for it.
3. After the gift a voter without an account sees the sign-up card "Keep your 75 coins" (same card as the photo sign-up) instead of being asked for a photo. "Keep voting without signing up" still works.
The jackpot tiles are unchanged."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* startroutes */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
# ---- 1. the Free Roll pop on the start page ----
R("window.__fwGo = t => window.__pick0({ thm: t || T[day()] });", """/* startroutes */ window.__fwGo = () => { if (window.__frStart) window.__frStart(); else window.__ldWait(() => window.__fwGo()); };
  window.__voteGo = t => { if (window.__fvEarn && window.__frFunnel) { window.__fvFirst = t || null; window.__fvEarn(); } else window.__ldWait(() => window.__voteGo(t)); };""")
R("if (b.closest('.fw-row')) window.__pick1({ thm: b.dataset.t }); else window.__fwGo(b.dataset.t); }; });", "if (b.closest('.fw-row')) window.__voteGo(b.dataset.t); else window.__fwGo(); }; }); { const v = g.querySelector('.sr-go'); if (v) v.onclick = () => window.__voteGo(); }")
R('<h2 class="hh-u">Need inspiration?</h2><div class="fw-row">', '<h2 class="hh-u">Vote for your favourites</h2><p class="sr-p">Cast 5 votes and get <b>50 coins</b>.</p><div class="fw-row">')
R("""<span>${T[q]}</span></button>`; }).join('') + '</div>'; /* startrow */""", """<span>${T[q]}</span></button>`; }).join('') + '</div><button type="button" class="sr-go">Start voting free</button>'; /* startrow */""")
R("const ay = document.querySelector('#dp.ay'); if (ay) ay.remove();", "const ay = document.querySelector('#dp.ay'); if (ay) ay.remove(); if (window.__frStartOff) window.__frStartOff();")
R("adf = window.__frAddGo = () => { closeSheet();", "adf = window.__frAddGo = () => { if (document.getElementById('sheet').classList.contains('sr-top')) { window.__pick1({ thm: window.__fwToday() }); return; } closeSheet();")
R("  window.__frPage = () => { N = (window.__frN ? window.__frN() : 50);", """  // over the start page: the sheet is lifted out of the hidden app while it is open
  window.__frStart = () => { const sh = document.getElementById('sheet'); if (!sh) return; if (!S.user) { S.fr20 = window.__frD(); save(); } const home = sh.__home || sh.parentElement, nx = sh.__home ? sh.__nx : sh.nextSibling; sh.__home = home; sh.__nx = nx; document.body.appendChild(sh); sh.classList.add('sr-top'); window.__frPage();
    clearInterval(sh.__iv); const back = window.__frStartOff = () => { clearInterval(sh.__iv); window.__frStartOff = null; if (sh.classList.contains('on')) { try { closeSheet(); } catch (e) {} } sh.classList.remove('sr-top'); if (sh.parentElement !== home) home.insertBefore(sh, nx && nx.parentNode === home ? nx : null); };
    setTimeout(() => { sh.__iv = setInterval(() => { if (!sh.classList.contains('on')) back(); }, 200); }, 600); };
  window.__frPage = () => { N = (window.__frN ? window.__frN() : 50);""")
# ---- 2. welcome voting starts with the picture tapped ----
R("  function start() { picks = []; S.fvV = S.fvV || 0;", "  function start() { { const k = window.__fvFirst && FWC[window.__fvFirst], i = k ? PAIRS.findIndex(x => x.k === k) : -1; if (i > 0 && !S.fvV) PAIRS.unshift(PAIRS.splice(i, 1)[0]); window.__fvFirst = null; } picks = []; S.fvV = S.fvV || 0;")
# ---- 3. the sign-up offer after five votes ----
R("  function giftPop() { /* firstadd */", "  function giftPop() { if (!(S.user && !S.user.guest)) { P = null; signPop(); return; } /* firstadd */")
R("""  function signPop() {
    const nm = esc(P.nm), v = P.s.total;
    const d = pop(`<div class="lvn sn" role="group" aria-label="Create a free account">${window.__lvTop(P, `Enter ${nm} for free`, TN(P), TI(P), '""", """  function signPop() {
    const V = !P, nm = V ? '' : esc(P.nm), v = V ? 0 : P.s.total, C = S.gems || 0;
    const d = pop(`<div class="lvn sn${V ? ' srv' : ''}" role="group" aria-label="Create a free account">${window.__lvTop(V ? { src: PAIRS[0] ? sm(PAIRS[0].a) : '', s: { total: 70 } } : P, V ? `Keep your ${C} coins` : `Enter ${nm} for free`, V ? '' : TN(P), V ? '' : TI(P), '""")
R("""<p class="say">Create a free account to enter ${nm} and track every vote.</p>""", """${V ? `<div class="sr-g"><span aria-hidden="true">🎁</span><b>${COIN}+${C}</b></div>` : ''}<p class="say">${V ? 'You earned them with 5 votes. Create a free account to keep them and win more.' : `Create a free account to enter ${nm} and track every vote.`}</p>""")
R("done({ h: (P.nm || 'player')", "done({ h: ((P && P.nm) || 'player')")
R("  function later() { S.fvStage = 'done'; S.fvLater = 1; try { if (Array.isArray(S.liveShown)", "  function later() { S.fvStage = 'done'; S.fvLater = 1; if (!P) { save(); close(); return; } try { if (Array.isArray(S.liveShown)")
R("S.fvStage = 'done'; S.tutDone = 1;\n    P.live = 1;", "S.fvStage = 'done'; S.tutDone = 1;\n    if (!P) { save(); try { paintAvatar(); } catch (e) {} close(); setTimeout(() => { try { toast(`Welcome! Your ${S.gems} coins are safe`); } catch (e) {} }, 500); return; }\n    P.live = 1;")
PX = 'html:is(#srA,#srB,#srC,#srD,html) body:is(#srE,#srF,#srG,#srH,body)'
C = """
@ #landing .ca-grid h2.hh-u{margin-bottom:3px!important}
@ #landing .sr-p{grid-column:1/-1;margin:0 0 12px 5px;font:700 18px/1.3 "Nunito Sans",sans-serif;color:#14213D;text-align:left}
@ #landing .sr-go{grid-column:1/-1;display:block;width:100%;height:58px;margin:16px 0 4px;padding:0;border:0;border-radius:99px;background:linear-gradient(#3F85FF,#1558EA 55%,#0A3FC4);box-shadow:inset 0 2px 0 rgba(255,255,255,.4),0 4px 0 #0A2F92;color:#fff;font:900 23px/1 Fraunces,serif;font-variation-settings:'opsz' 9;text-shadow:0 2px 0 rgba(8,30,110,.5);white-space:nowrap;cursor:pointer}
@ #landing .sr-go:active{transform:translateY(3px)}
@ #sheet.sr-top{position:fixed!important;inset:0!important;width:auto!important;height:auto!important;z-index:2147482000!important}
@ .lvn.srv .ph{display:none!important}
@ .sr-g{position:relative;text-align:center;margin:6px 0 2px} @ .sr-g>span{display:block;font-size:104px;line-height:1.12}
@ .sr-g>b{display:inline-flex;align-items:center;gap:7px;margin-top:-6px;padding:6px 16px 6px 9px;border-radius:99px;background:#1346CC;color:#fff;font:900 22px/1 Fraunces,serif}
@media (max-height:780px){ @ .sr-g>span{font-size:78px} }
""".replace('@media', '%m').replace('@ ', PX + ' ').replace('%m', '@media')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* startroutes css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('startroutes ok')
