"""Add a photo page (Dec 24, the user's own design, sent as a picture). Runs after myweek.py.
usage: python3 addpage.py in.html out.html
- Every "add a photo" button (signed-up players) opens this page instead of a pop.
- The week is now one upload a day, any photo. Themes are inspiration; only the Free Roll has a set theme.
- My week shows the days with the photos that filled them, then the best photo of each theme."""
import sys, os, re, json, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* addpage */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
def cut(a, b, new):  # replace from a up to (not including) b
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); i = s.index(a); j = s.index(b, i); s = s[:i] + new + s[j:]

# ---- the week: Monday to Sunday by the calendar, one upload a day ----
R("const wkKey = () => { const d = frDate(); d.setDate(d.getDate() - wkI()); return d.toDateString(); };",
  "/* addpage */ const dI = () => (new Date().getDay() + 6) % 7, dayAt = t => (new Date(t).getDay() + 6) % 7, wkKey = () => { const d = new Date(); d.setDate(d.getDate() - dI()); return d.toDateString(); };")
R("if (!S.wk || S.wk.k !== k) { S.wk = { k, f: {}, m: {}, q: [] }; } return S.wk; }", "if (!S.wk || S.wk.k !== k || S.wk.v !== 3) { S.wk = { k, v: 3, f: {}, m: {}, q: [] }; } return S.wk; }")
cut("  const pic = i => { const w = WK(), p = w.f[i] && phOf(w.f[i]);", "  function strip()", "  const pic = i => { const w = WK(), p = w.f[i] && phOf(w.f[i]); return p ? `<img src=\"${p.src}\" alt=\"\">` : ''; };\n")
R("function strip() { const w = WK(), t = wkI();", "function strip() { const w = WK(), t = dI();")
R("<em>${wkN()} of 7 complete</em>", "<em>${wkN()} of 7 days</em>")
cut("  function tick() { const w = WK(); if (frIn()", "  window.__wkNow = ", "  function tick() { mwFill(); const a = window.__wkAdd; if (a && Date.now() - a.t > 30 * 6e4) window.__wkAdd = null; }\n")
R("const wk0 = () => new Date(WK().k).getTime() - 4 * 36e5; // the week starts Sunday 8 PM", "const wk0 = () => new Date(WK().k).getTime(); // the week starts Monday")
cut("  // a photo added this week fills its category, whatever the day\n", "  const mwWord = ", """  // the first photo added on a day fills that day, whatever its theme
  function mwFill() { if (document.querySelector('#fv .fv-pop')) return; const w = WK(), t0 = wk0();
    (S.photos || []).filter(p => p.src && p.s && !p.card && (p.at || 0) >= t0 && (p.at || 0) <= Date.now() && !w.f[dayAt(p.at)]).sort((a, b) => a.at - b.at).forEach(p => fill(dayAt(p.at), p.id)); }
  // the next reward that can still be reached this week
  const wkGoal = () => { const w = WK(), n = wkN(), max = n + 7 - dI() - (w.f[dI()] ? 1 : 0); return n >= 7 ? 'Free entry unlocked!' : max >= 7 ? '7 days unlock free entry to the $5 Championship' : n < 3 && max >= 3 ? '3 days unlock 200 coins' : n < 5 && max >= 5 ? '5 days unlock 500 coins' : 'A new week starts on Monday'; };
""")
# reward pops speak in days
R("line: 'Every category', body: `${grid()}", "line: 'Every day', body: `${strip()}")
R("title: `${c} done!`, small: 'Your week'", "title: `${q.n} days done!`, small: 'Your week'")
R("'Fill 5 categories for 500 more coins' : 'Fill all 7 for free entry to the $5 Championship'}", "'' : ''}${wkGoal()}")

# ---- cleaner theme pictures, cut from the same picture ----
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'home-assets', 'add'); m = re.search(r"  const MWA = (\{[^}]*\}), ONEP", s); art = json.loads(m.group(1)); art.pop('ticket', None)
for f in os.listdir(D): art[f[:-5]] = 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(D, f), 'rb').read()).decode()
s = s[:m.start(1)] + json.dumps(art) + s[m.end(1):]

# ---- the page ----
cut("  const openRoll = () => {", "  function addFor(i) {", r"""  // opens the camera roll; the page stays put until a photo has been chosen
  const openRoll = () => { const a = pre; window.__thm = a && a.i != null ? WKT[a.i] : null; window.__rollCat = (a && a.cat) || null; window.__preCat = null; window.__wkAdd = null; window.__frAdd = a && a.i === wkI() ? Date.now() : 0;
    const gone = () => { const d = document.querySelector('#dp.adp'); if (d) d.remove(); };
    if ((S.photos || []).length >= CFG.MAX_PHOTOS || !_fp) { gone(); window.__rollRoom(); _pk(false); return; }
    _fp(); clearInterval(window.__adpT); window.__adpT = setInterval(() => { if (!document.querySelector('#dp.adp')) { clearInterval(window.__adpT); return; } if (document.querySelector('#fv .fv-pop')) { clearInterval(window.__adpT); gone(); try { go('judge'); } catch (e) {} } }, 60); };
  const ADO = ['Pets', 'Travel', 'Festive', 'Love', 'Nature', 'Food', 'Scenery'];
  const addPop = window.__addPop = o => { try { closeSheet(); } catch (e) {} const old = document.getElementById('dp'); if (old) old.remove(); pre = o.pre || null; try { tick(); } catch (e) {}
    const w = WK(), n = wkN(), d0 = dI(), t = wkI(), c = WKT[t], k = c.toLowerCase(), big = (window.__hhBig || {})[k], e = frIn() ? phOf(S.frEntry.id) : null, N = FN(), left = Math.max(0, N - dayVotes());
    const days = WKD.map((x, i) => `<span class="${w.f[i] ? 'ok' : ''}${i === d0 ? ' now' : ''}${!w.f[i] && i < d0 ? ' off' : ''}"><i>${w.f[i] ? '✓' : ''}</i>${x}</span>`).join('');
    const ban = `<button type="button" class="ad-f${e ? ' in' : big ? ' full' : ''}${o.fr ? ' hot' : ''}" data-adf><img class="pic" src="${e ? e.src : big || window.__hhPet}" alt=""><i class="tag">${e || mwWord() !== 'Today' ? mwWord() + '’s' : 'Optional daily'} Free Roll</i><b>${e ? (alName(e).length > 7 ? 'You’re in!' : `${esc(alName(e))}’s in!`) : c}</b><span class="z">${cupSvg()}<span><b>$100</b><small>${e ? (left ? `${left} votes to qualify` : 'at 8 PM') : 'prize pool'}</small></span></span></button>`;
    const el = document.createElement('div'); el.id = 'dp'; el.className = 'adp'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-modal', 'true'); el.setAttribute('aria-label', 'Add a photo');
    el.innerHTML = `<div class="ad"><header><strong>Yofi</strong><h2>Add a photo</h2><button type="button" class="x" aria-label="Close">✕</button></header>
      <section class="wk"><div class="h"><h3>Your week</h3><em>${n} of 7 days</em></div><p>Upload once a day. Any photo counts.</p><div class="d">${days}</div><u>${wkGoal()}</u></section>
      <h3 class="q">Need inspiration?</h3><div class="g">${ADO.map(x => `<button type="button" data-ad="${WKT.indexOf(x)}" class="${o.c === x && !o.fr ? 'hot' : ''}"><img src="${MWA[x.toLowerCase()]}" alt=""><b>${x}</b></button>`).join('')}</div>${ban}
      <footer><h3>${o.ask ? `Choose a ${esc(o.ask)} photo.` : 'Choose any photo you like.'}</h3><button type="button" class="go">${CAM}Choose from Camera Roll</button><p>You’ll review it before uploading.</p></footer></div>`;
    document.body.appendChild(el); const base = o.pre || null, roll = p => { pre = p; openRoll(); };
    el.querySelector('.x').onclick = () => { pre = null; el.remove(); }; el.querySelector('.go').onclick = () => roll(base);
    el.querySelectorAll('[data-ad]').forEach(b => { b.onclick = () => { const i = +b.dataset.ad; roll({ i, cat: window.__frcOf(WKT[i])[0] }); }; });
    el.querySelector('[data-adf]').onclick = () => { if (e) { el.remove(); goVote(); return; } roll({ i: t, cat: window.__frcOf(c)[0] }); };
    return el; };
""")
cut("  function addFor(i) {", "  const seen = ", "  function addFor(i) { const c = WKT[i]; addPop({ c, ask: ONEP[c], fr: i === wkI(), pre: { i, cat: window.__frcOf(c)[0] } }); }\n")
cut("const L = lgS(), nm = esc(crownName(k)); addPop({", " }; }", "const c = { pets: 'Pets', travel: 'Travel', night: 'Nature', selfie: 'Love', food: 'Food' }[k]; addPop({ c, ask: c ? ONEP[c] : crownName(k).toLowerCase(), pre: { cat: k } });")

# ---- My week: the days with their photos, then the best of each theme ----
cut("    const btn = !e ? `Enter a", "    const hero = ", "    const own = window.__frFit && (S.photos || []).some(p => p.src && p.s && !p.heldBy && !p.card && window.__frFit().includes(p.cat) && !tnUsed('fr', p)), btn = e ? 'Add a photo' : own ? `Enter a ${ONEP[c]} photo for free` : 'Choose from Camera Roll';\n")
R("<small>${e ? 'at 8 PM' : 'prize pool'}</small></span></span><button type=\"button\" class=\"mw-b", "<small>${e ? (q ? 'at 8 PM' : `<u data-mwv>${N - dv} votes to qualify</u>`) : 'prize pool'}</small></span></span><button type=\"button\" class=\"mw-b")
R("${e ? '' : CAM}${btn}</button>", "${CAM}${btn}</button>")
cut("    const tile = (c, i) => {", "  const mwSig = ", r"""    const used = [], best = c => { const p = (S.photos || []).filter(p => p.src && p.s && !p.card && !used.includes(p.id) && (p.th ? p.th === c : window.__frcOf(c).includes(p.cat))).sort((a, b) => b.s.total - a.s.total)[0]; if (p) used.push(p.id); return p; }, d0 = dI();
    const tile = (c, i) => { const p = best(c); return `<button type="button" class="mw-c${p ? ' ok' : ''}" data-mwc="${i}" data-p="${p ? p.id : ''}" aria-label="${c}, ${p ? 'your best photo' : 'add a photo'}"><span><img src="${p ? p.src : MWA[c.toLowerCase()]}" alt="">${p ? mwMed(p.s.total) : '<i>+</i>'}</span><b>${c}</b></button>`; };
    const day = (x, i) => { const p = w.f[i] && phOf(w.f[i]), now = i === d0; return `<button type="button" class="${w.f[i] ? 'f' : now ? 'nx' : i < d0 ? 'off' : ''}" ${w.f[i] && p ? `data-mwd="${p.id}"` : now && !w.f[i] ? 'data-mwadd' : 'disabled'} aria-label="${x}${w.f[i] ? ', done' : now ? ', add today’s photo' : ''}"><i>${p ? `<img src="${p.src}" alt="">` : w.f[i] ? '✓' : now ? '+' : ''}</i>${x}</button>`; };
    return `${hero}<div class="mw-wh"><h2>Your week</h2><span>${n} of 7 days</span></div><div class="mw-k7"><div>${WKD.map(day).join('')}</div><p>${wkGoal()}</p></div><div class="mw-wh"><h2>My best photos</h2></div><div class="mw-g nd">${WKT.map(tile).join('')}<button type="button" class="mw-c my" data-mwmy><span><img src="${MWA.mine}" alt=""></span><b>My photos</b></button></div>`; };
""")
R("return [wkI(), mwWord(),", "return [wkI(), dI(), mwWord(),")
cut("    if (h) h.onclick = () => { if (frIn())", "    const my = g.querySelector('[data-mwmy]');", r"""    const open = p => { if (p.heldBy) { window.__rvOpen('rivals'); return; } S.cur = p.id; TU_GAL = false; save(); try { go('studio'); } catch (e) {} };
    if (h) h.onclick = ev => { if (ev.target.closest('[data-mwv]')) { goVote(); return; } if (frIn()) { addPop({}); return; } if (h.querySelector('.mw-b').textContent.startsWith('Enter')) { window.__frPage(); return; } pre = { i: t, cat: window.__frcOf(c)[0] }; openRoll(); };
    g.querySelectorAll('[data-mwd]').forEach(b => { b.onclick = () => { const p = phOf(b.dataset.mwd); if (p) open(p); }; }); const ad = g.querySelector('[data-mwadd]'); if (ad) ad.onclick = () => addPop({});
    g.querySelectorAll('[data-mwc]').forEach(b => { b.onclick = () => { const p = phOf(b.dataset.p); if (p) open(p); else addFor(+b.dataset.mwc); }; });
""")

# ---- looks: measured from the picture (430 pt wide) ----
A = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #dp.adp'
M = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #studio .mw'
a = lambda n: f'calc(var(--a)*{n})'; v = lambda n: f'calc(var(--v)*{n})'
SER = "Fraunces,Georgia,serif;font-variation-settings:'opsz' 9"; SAN = '"Nunito Sans",sans-serif'; BLU = 'linear-gradient(#2F78FF,#1150EA 55%,#0A38BE)'
def css(root, *rules): return ''.join(root + sel + '{' + body + '}' for sel, body in rules)
C = css(A, ('', '--a:min(.23256vw,1.1px);position:fixed!important;inset:0!important;z-index:2400!important;overflow:hidden auto!important;background:#FEF9F0!important;color:#0B1637;padding:0!important'), ('::before', 'display:none!important'),
  (' .ad', f'display:flex;flex-direction:column;min-height:100%;max-width:473px;margin:0 auto;padding:calc({a(8)} + env(safe-area-inset-top)) {a(11)} 0;box-sizing:border-box'),
  (' button', 'cursor:pointer;-webkit-tap-highlight-color:transparent'),
  (' header', f'position:relative;display:flex;align-items:center;justify-content:center;height:{a(46)};margin-bottom:{a(6)}'), (' header strong', f'position:absolute;left:{a(5)};top:50%;transform:translateY(-52%);font:900 {a(33)}/1 {SER};color:#1C44A8;letter-spacing:-.5px'), (' header h2', f'margin:0;font:900 {a(33)}/1 {SER};color:#0B1637;letter-spacing:-.4px'),
  (' .x', f'position:absolute;right:{a(5)};top:1px;width:{a(44)};height:{a(44)};padding:0;border:0;border-radius:50%;background:#fff;box-shadow:0 2px 9px rgba(40,40,70,.17);font:900 {a(21)}/1 {SAN};color:#0B1637'),
  (' .wk', f'padding:{a(13)} {a(14)} {a(13)};border:{a(2)} solid #F5C244;border-radius:{a(17)};background:linear-gradient(135deg,#1C46CE,#0F2D92 48%,#050F4C);box-shadow:0 4px 8px -3px rgba(20,30,80,.35);color:#fff;text-align:center'),
  (' .wk .h', 'display:flex;align-items:center;justify-content:space-between'), (' .wk h3', f'margin:0;font:900 {a(30)}/1 {SER};color:#fff'), (' .wk em', f'font:900 {a(23)}/1 {SER};font-style:normal;color:#FFDA5E'), (' .wk p', f'margin:{a(12)} 0 {a(12)};font:700 {a(17.5)}/1.2 {SAN};color:#fff'),
  (' .wk .d', 'display:flex;justify-content:space-between'), (' .wk .d span', f'width:{a(42)};font:700 {a(15)}/1.2 {SAN};color:#fff'), (' .wk .d i', f'display:grid;place-items:center;width:{a(37)};height:{a(37)};margin:0 auto {a(5)};box-sizing:border-box;border:{a(2.2)} solid #fff;border-radius:50%;font:900 {a(23)}/1 {SAN};font-style:normal;color:#fff'),
  (' .wk .d .now i', 'border-color:#FFD34E'), (' .wk .d .ok i', 'border-color:#FFD34E;background:linear-gradient(#59B7F7,#2350DF)'), (' .wk .d .off', 'opacity:.42'), (' .wk u', f'display:block;margin-top:{a(13)};text-decoration:none;font:900 {a(15.3)}/1.1 {SER};letter-spacing:{a(-.25)};color:#FFDA5E;white-space:nowrap'),
  (' .q', f'margin:{a(17)} 0 {a(13)};text-align:center;font:900 {a(28)}/1 {SER};color:#0B1637'),
  (' .g', f'display:grid;grid-template-columns:repeat(12,1fr);gap:{a(9)} {a(4)};padding:0 {a(6)}'), (' .g button', f'grid-column:span 3;min-width:0;padding:0;border:{a(1.6)} solid #fff;border-radius:{a(13)};overflow:hidden;background:#FDF5E6;box-shadow:0 2px 5px rgba(70,60,40,.28);color:#0B1637'), (' .g button:nth-child(n+5)', 'grid-column:span 4'),
  (' .g img', f'display:block;width:100%;height:{a(84)};object-fit:cover;object-position:50% 35%'), (' .g button:nth-child(n+5) img', f'height:{a(91)}'), (' .g b', f'display:block;padding:{a(4)} 0 {a(6)};font:900 {a(17)}/1.1 {SER}'), (' .hot', f'position:relative;z-index:2;outline:{a(3.5)} solid #FFC928;box-shadow:0 0 {a(16)} {a(5)} rgba(255,200,50,.8)!important'),
  (' .ad-f', f'position:relative;display:block;flex:none;width:auto;height:{a(130)};margin:{a(13)} {a(6)} 0;padding:0;border:{a(2.2)} solid #F2BE3E;border-radius:{a(17)};overflow:hidden;background:radial-gradient(70% 100% at 74% 40%,#7CC3FA,transparent 75%),linear-gradient(100deg,#DDF0FF,#A9D7FB 55%,#69B7F7);color:#0B1637;text-align:left'),
  (' .ad-f .pic', f'position:absolute;right:{a(12)};bottom:0;height:{a(126)};width:auto'), (' .ad-f.full .pic', 'inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 22%'), (' .ad-f.in .pic', f'right:{a(16)};bottom:auto;top:{a(14)};width:{a(140)};height:{a(98)};object-fit:cover;object-position:50% 35%;border:{a(4)} solid #fff;outline:{a(3)} solid #E7AE2B;box-sizing:border-box'),
  (' .ad-f .tag', f'position:absolute;left:{a(13)};top:{a(9)};padding:{a(4)} {a(10)};border-radius:99px;background:linear-gradient(#FFDB5C,#F6BE27);font:900 {a(13)}/1.15 {SAN};text-transform:uppercase;white-space:nowrap'), (' .ad-f>b', f'position:absolute;left:{a(20)};top:{a(36)};font:900 {a(35)}/1 {SER};white-space:nowrap'), (' .ad-f.in>b', f'font-size:{a(30)};top:{a(39)}'),
  (' .ad-f .z', f'position:absolute;left:{a(18)};top:{a(75)};display:flex;align-items:center;gap:{a(8)}'), (' .ad-f .z svg', f'width:{a(43)};height:{a(42)}'), (' .ad-f .z b', f'display:block;font:900 {a(28)}/1 {SER}'), (' .ad-f .z small', f'display:block;font:900 {a(14)}/1.15 {SAN};white-space:nowrap'),
  (' footer', f'position:sticky;bottom:0;z-index:5;margin:auto {a(-11)} 0;padding:{a(14)} {a(14)} calc({a(9)} + env(safe-area-inset-bottom));background:linear-gradient(rgba(254,249,240,0),#FEF9F0 {a(14)});text-align:center'), (' footer h3', f'margin:0 0 {a(10)};font:900 {a(26.5)}/1 {SER};color:#0B1637;white-space:nowrap'),
  (' .go', f'display:flex;align-items:center;justify-content:center;gap:{a(11)};width:100%;height:{a(52)};padding:0;border:0;border-radius:99px;background:{BLU};box-shadow:inset 0 2px 0 rgba(255,255,255,.45),0 {a(4)} 0 #0A2682;font:900 {a(22.5)}/1 {SER};color:#fff;text-shadow:0 2px 0 rgba(8,30,110,.5)'), (' .go svg', f'width:{a(28)};height:{a(25)}'), (' footer p', f'margin:{a(11)} 0 0;font:700 {a(16)}/1.2 {SAN};color:#0B1637'))
C += css(M, (' .mw-z small u', 'color:#1150EA;text-decoration:underline;white-space:nowrap'), (' .mw-wh', f'align-items:center'), (' .mw-wh span', 'margin-top:0'), (' .mw-g.nd .mw-c>b', f'margin:{v(10)} 0 {v(4)}'), (' .mw-g.nd .mw-c.my>b', f'margin:{v(10)} 0 {v(4)}'),
  (' .mw-k7', f'margin:0 3px {v(26)};padding:{v(24)} {v(20)} {v(22)};border-radius:{v(34)};background:#FFF6E6;box-shadow:0 0 0 2.5px #F2BE3E;text-align:center'), (' .mw-k7>div', f'display:grid;grid-template-columns:repeat(7,1fr);gap:{v(11)}'),
  (' .mw-k7 button', f'min-width:0;padding:0;border:0;background:none;font:900 {v(27)}/1.1 {SAN};color:#0E1B45'), (' .mw-k7 button i', f'position:relative;display:grid;place-items:center;height:{v(128)};margin-bottom:{v(8)};box-sizing:border-box;border:2px dashed #9DB6E8;border-radius:{v(20)};background:#EAF2FF;overflow:hidden;font:900 {v(60)}/1 {SER};font-style:normal;color:#1150EA'),
  (' .mw-k7 .nx i', 'border:3px solid #2F78FF;background:#fff'), (' .mw-k7 .f i', 'border:3.5px solid #FFC928;box-shadow:0 0 0 1.5px #fff,0 3px 9px rgba(180,120,0,.45)'), (' .mw-k7 .off', 'opacity:.5'), (' .mw-k7 img', 'position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 35%'), (' .mw-k7 p', f'margin:{v(16)} 0 0;font:900 {v(33)}/1.1 {SER};color:#1150EA;white-space:nowrap'))
i = s.rindex('</body>'); s = s[:i] + '<style>/* addpage */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('addpage ok')
