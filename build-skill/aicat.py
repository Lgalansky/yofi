"""The AI picks the photo's category (Dec 31, 10:31, Larry: "AI should select a category not just default pets"). Runs after rollcoins.py.
usage: python3 aicat.py in.html out.html
- Before: a colour count that fell back to Pets. Now Claude looks at the photo (the page's `sample` permission with images, quick tier) and picks one of the app's categories. While it looks, the chip says "Checking your photo".
- If the AI can't answer (no permission, no answer in 12 seconds), nothing is guessed: the chip says "Choose a category" and Score my photo asks for one first.
- A category the player picked, or came in with (a category page, a themed day), is never overwritten.
- Test hook: window.__catAITest = async () => 'pets'."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* aicat */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
# the real check, next to the one the older name sheet uses
R("  let SMP = null, OK = new Set();\n", """  let SMP = null, OK = new Set();
  /* aicat */ const CD = { Pets: 'an animal people keep is the main subject (dog, cat, rabbit, bird, horse)', Travel: 'cities, streets, landmarks, buildings, beaches, holidays, transport', Nature: 'flowers, plants, gardens, trees and wild animals close up', Scenery: 'wide views: mountains, lakes, sea, sky, sunsets, countryside, roads', Food: 'food, drink, cooking, table settings', Kitchen: 'food, drink, cooking, table settings', Festive: 'celebrations: Christmas, birthdays, parties, decorations, lights', Love: 'people of any kind: couples, family, friends, selfies, portraits, groups, characters in a film or painting', Family: 'people of any kind: family, friends, selfies, portraits, groups, characters in a film or painting', Garden: 'gardens, flowers, plants, lawns', Home: 'rooms, furniture, decor, houses' };
  const smpUse = (async () => { try { return window.claude && claude.use ? await claude.use('sample') : null; } catch (e) { return null; } })();
  window.__catAI = async (src, list) => { // list: [[key, name]]; gives a key, or null when there is no answer
    if (window.__catAITest) return window.__catAITest(src, list);
    const smp = await smpUse; if (!smp) return null; const caps = await smp.limits().catch(() => null); if (!caps || !caps.images) return null;
    const r = await smp.json(`Sort this photo into one category for a photo contest. Look at the main subject only.\\n${list.map(([, n]) => `- ${n}: ${CD[n] || n}`).join('\\n')}\\n\\nPick Pets only when a real animal is the main subject. If people are the main subject, pick ${list.some(x => x[1] === 'Love') ? 'Love' : 'Family'}. Always pick the closest one. Reply with only JSON like {"category": "${list[1][1]}"}.`, { images: [await (await fetch(src)).blob()], modelTier: 'quick' });
    const v = String((r && r.category) || '').trim().toLowerCase(), hit = list.find(x => x[1].toLowerCase() === v); return hit ? hit[0] : null; };
""")
R("window.__rollCat || guess(id) };", "window.__rollCat || null };")
i = s.index("  function guess(id) { // simulated AI"); j = s.index("  function catPop() {", i)
s = s[:i] + """  // the AI's answer for the photo on the screen: 'busy' while it looks, 'ask' when the player has to choose
  let CK = null;
  function ckRun() { if (!P || P.cat || (CK && CK.id === P.id)) return; const me = CK = { id: P.id, st: 'busy' }, list = GAL.PATH.map(k => [k, CN(k)]);
    const show = () => { const q = document.querySelector('#fvCv'); if (q && P && P.id === me.id && window.__ckPaint) window.__ckPaint(); };
    const t = setTimeout(() => { if (me.st === 'busy') { me.st = 'ask'; show(); } }, 12000);
    Promise.resolve().then(() => window.__catAI(P.src, list)).catch(() => null).then(k => { if (!P || P.id !== me.id || P.cat || P.s) return; clearTimeout(t); if (k && GAL.PATH.includes(k)) { P.cat = k; me.st = 'ok'; me.ai = 1; } else me.st = 'ask'; show(); if (me.go) { const g = me.go; me.go = 0; g(); } }); }
""" + s[j:]
R("chip = () => `${TI(P)} ${TN(P)} · <u>change</u>`, dayL = () => '';", "chip = () => P.cat ? `${TI(P)} ${TN(P)} · <u>change</u>` : CK && CK.id === P.id && CK.st === 'ask' ? '<u>Choose a category</u>' : '<i class=\"ck-sp\" aria-hidden=\"true\"></i>Checking your photo', dayL = () => ''; ckRun();")
R("""<select id="fvCs" aria-label="Category">${""", """<select id="fvCs" aria-label="Category">${P.cat ? '' : '<option value="" selected disabled>Choose a category</option>'}${""")
R("    wire(d); const sel = d.querySelector('#fvCs');\n", """    wire(d); const sel = d.querySelector('#fvCs');
    window.__ckPaint = () => { const q = d.querySelector('#fvCv'); if (!q || !d.isConnected) return; if (!P.own && /^My (pet|photo)$/.test(P.nm)) P.nm = blank(P); q.innerHTML = chip(); q.closest('.fw-ch').classList.toggle('ck-ask', !P.cat && !!CK && CK.st === 'ask'); if (P.cat) sel.value = P.cat; d.querySelector('#fwQ').textContent = ask(); d.querySelector('.fw-nm').dataset.c = P.cat; }; if (!P.cat) window.__ckPaint();
""")
R("    sel.onchange = () => { P.cat = sel.value; delete P.th;", "    sel.onchange = () => { P.cat = sel.value; if (CK) { CK.st = 'ok'; CK.go = 0; } d.querySelector('.fw-ch').classList.remove('ck-ask'); delete P.th;")
R("    d.querySelector('#fvScore').onclick = () => P.v0 ? upPop() : scorePop();", """    const goB = d.querySelector('#fvScore'), go = () => { if (P.v0) { upPop(); return; } if (P.cat) { scorePop(); return; }
      if (CK && CK.st === 'busy') { goB.textContent = 'Checking your photo'; CK.go = () => { if (!d.isConnected) return; goB.textContent = 'Score my photo'; if (P.cat) go(); else askC(); }; setTimeout(() => { if (CK && CK.st === 'ask' && CK.go) { CK.go = 0; if (d.isConnected && !P.cat) { goB.textContent = 'Score my photo'; askC(); } } }, 12500); return; } askC(); };
    const askC = () => { const c = d.querySelector('.fw-ch'); c.classList.remove('ck-hop'); void c.offsetWidth; c.classList.add('ck-ask', 'ck-hop'); try { sel.showPicker(); } catch (e) { sel.focus(); } };
    goB.onclick = go;""")
P = 'html:is(#akA,#akB,#akC,#akD,#akE,#akF,html) body:is(#akG,#akH,#akI,#akJ,#akK,body) #fv .fv-card '
css = '@keyframes ckS{to{transform:rotate(360deg)}}@keyframes ckH{30%{transform:translateY(-6px)}60%{transform:translateY(2px)}}' + P + '.ck-sp{display:inline-block;width:15px;height:15px;margin:0 9px -2px 0;border-radius:50%;border:3px solid #B9CCEE;border-top-color:#1546D2;box-sizing:border-box;animation:ckS .8s linear infinite}' + P + '.fv-dd.fw-ch.ck-ask{box-shadow:inset 0 0 0 2.500px #1546D2!important}' + P + '.fw-ch.ck-hop{animation:ckH .4s ease-out}@media(prefers-reduced-motion:reduce){' + P + '.ck-sp{animation:none}' + P + '.fw-ch.ck-hop{animation:none}}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* aicat css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('aicat ok')
