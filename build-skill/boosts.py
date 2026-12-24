"""Double coins shown once, clearly; upbeat music only in voting (Dec 25, 00:50 to 00:52, user: "Only start the music when you enter voting", "make the music a little more upbeat", "Double bonus for voting not displayed well"). Runs last, after reelspecials.py.
usage: python3 boosts.py in.html out.html
- 2x votes: one gold badge left of the reels, counting down. 2x photos: on the Photo Bank tab. The two badges under the balance and the bar behind the reels are gone.
- "Which is better?" shrinks a little when needed so the Win pill never covers it.
- Music: his own "Hopscotch Upbeat" upload (00:58), 139.6 BPM, 27.5 s, gapless, instead of the 128 BPM loop. Silent during the start page, upload, score, improve and sign-up."""
import sys, os, re, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* boosts */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# ---- music ----
M = base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'home-assets', 'sound', 'hopscotch-upbeat.mp3'), 'rb').read()).decode()
s, k = re.subn(r"const MUS = '[A-Za-z0-9+/=]+'", "const LEN = 27.5, MUS = '" + M + "'", s); assert k == 1, k
R("(pos + T - at0) % 30;", "(pos + T - at0) % LEN;"); R("src.loopEnd = 30.2;", "src.loopEnd = .2 + LEN;"); R("(pos + .07) % 30)", "(pos + .07) % LEN)")
R("const playing = () => { const pn = document.getElementById('panes'), l = document.getElementById('landing');", "let since = 0; const playing = () => { const p = inVote(); if (!p) { since = 0; return false; } if (src) return true; if (!since) since = Date.now(); return Date.now() - since > 900; }; // a moment on the Vote screen first\n  const inVote = () => { const pn = document.getElementById('panes'), l = document.getElementById('landing'), fv = document.getElementById('fv'); if ((fv && fv.getClientRects().length) || document.querySelector('.lvn') || (!src && document.getElementById('dp'))) return false;")
R("function x2Paint() { const pill = $('#gemPill');", "function x2Paint() { return; const pill = $('#gemPill');")
R("function chip() { const pill = $('#gemPill'); if (!pill) return; let c = pill.querySelector('#x2pChip');", "function chip() { return; const pill = $('#gemPill'); if (!pill) return; let c = pill.querySelector('#x2pChip');")
# ---- badge beside the reels, title fit, Photo Bank tag ----
R("el.style.display = spk.style.display = ok ? '' : 'none'; if (!ok) return; pill();", """el.style.display = spk.style.display = ok ? '' : 'none'; /* boosts */ let x = document.getElementById('rlX2'); const bn = S.boostN || 0; if (!ok || !(bn > 0)) { if (x) x.remove(); x = null; } if (!ok) return; pill(); fitT();
    if (bn > 0) { if (!x) { x = document.createElement('button'); x.type = 'button'; x.id = 'rlX2'; x.onclick = () => toast(`Every coin you win voting is doubled for your next ${S.boostN || 0} vote${S.boostN === 1 ? '' : 's'}.`); sh.appendChild(x); } const h = `<b>2×</b><span>${bn} vote${bn === 1 ? '' : 's'}</span>`; if (x.dataset.n !== String(bn)) { x.dataset.n = bn; x.innerHTML = h; x.setAttribute('aria-label', `Double coins, ${bn} votes left`); } x.style.top = (parseFloat(el.style.top) + el.offsetHeight / 2 - x.offsetHeight / 2) + 'px'; x.style.zIndex = el.style.zIndex || 5; }
    const pm = Math.ceil(((S.x2p || 0) - Date.now()) / 6e4); if (pm > 0) tab.dataset.x2 = `2× · ${pm}m`; else delete tab.dataset.x2;""")
R("  const place = () => { const sh = document.getElementById('shell'), tab", """  const fitT = () => { const h = document.querySelector('#judge .vch > h2'), b = document.querySelector('#judge .vch .rl-g'); if (!h || !b) return; const w = h.parentNode.clientWidth, key = b.offsetWidth + '|' + w + '|' + h.textContent; if (h.dataset.fit !== key) h.style.removeProperty('font-size'); h.dataset.fit = key; const m = () => { const r = document.createRange(); r.selectNodeContents(h); return r.getBoundingClientRect().right > b.getBoundingClientRect().left - 8; }; let z = parseFloat(getComputedStyle(h).fontSize), n = 0; while (m() && n++ < 24) { z -= .75; h.style.setProperty('font-size', z + 'px', 'important'); } };
  const place = () => { const sh = document.getElementById('shell'), tab""")
P = 'html:is(#boA,#boB,#boC,#boD,#boE,html) body:is(#boF,#boG,#boH,#boI,#boJ,body)'
C = """
@ #shell #gemPill #x2Chip,@ #shell #gemPill #x2pChip,@ #judge #jcStrip{display:none!important}
@ #rlX2{position:absolute;left:10px;width:66px;padding:5px 0 6px;border:2.500px solid #fff;border-radius:16px;background:linear-gradient(#FFE27A,#F2A91D);box-shadow:0 3px 0 #B87408,0 6px 12px rgba(20,30,70,.28);color:#14213D;display:flex;flex-direction:column;align-items:center;transform:rotate(-4deg);animation:boIn .35s cubic-bezier(.3,1.7,.5,1)}
@ #rlX2 b{font:900 25px/1 Fraunces,serif;font-variation-settings:'opsz' 9} @ #rlX2 span{font:900 12.500px/1.1 "Nunito Sans",sans-serif;white-space:nowrap}
@ .pb-tab[data-x2]::after{content:attr(data-x2);display:inline-block;margin-left:8px;padding:3px 8px;border-radius:99px;background:#1346CC;color:#fff;font:900 12.500px/1.1 "Nunito Sans",sans-serif;vertical-align:2px}
@ #judge .rl-g,@ #judge .rl-g.rlsp{flex-direction:row!important;flex-wrap:nowrap!important;width:auto!important;height:auto!important;border-radius:99px!important}
@media (max-width:400px){ @ #rlX2{left:6px;width:60px;padding:3px 0 4px} @ #rlX2 b{font-size:21px} @ #rlX2 span{font-size:11.500px} }
@keyframes boIn{from{transform:scale(.3)}}
""".replace('@media', '%m').replace('@keyframes', '%k').replace('@ ', P + ' ').replace('%m', '@media').replace('%k', '@keyframes')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* boosts css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('boosts ok')
