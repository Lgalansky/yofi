# Skill preview (Dec 24, user: "Should we build pack reveals into the missions" + "Card pack always needs voting before it"): one vote mission in
#  every place pays a card pack instead of 50 coins: mission 3 where missions alternate vote / game (mission 1 already leads to a game pop), mission 1
#  in the new-photo places. "Or we could use a pop to show pack": the moment the votes are
#  done a pop shows the sealed pack; one tap opens it and the two cards flip over. The separate 50-votes-a-day pack is gone.
# Usage: python3 build-skill/missionpack.py in.html out.html   (preview: after unlockplay.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* missionpack */' in s: sys.exit('missionpack already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
# ---- missions ----
R("/* missionpay */ L.m[3] =", "/* missionpack */ L.pk = L.m[1].ph ? 0 : 2; L.m[L.pk].pack = 1; /* missionpay */ L.m[3] =")
R("    window.__mrPlace = at => place(at).nm;", """    const pk = k => { try { return !!k.pack && window.__albMore(); } catch (e) { return false; } }; // a full album pays the 50 coins instead
    window.__mrPack = () => { const c = cur(); if (c.k.pack) return { n: Math.max(0, c.k.n - (c.k.v(c.m) || 0)) }; const here = c.m.fin == null && c.m.i < c.L.pk, L = here ? c.L : place(c.lv + 1); return { nm: L.nm }; };
    window.__mrPlace = at => place(at).nm;""")
R("${k.rw ? `<span class=\"mr-rw\">${COIN}+${k.rw} coins</span>` : ''}", "${pk(k) ? `<span class=\"mr-rw pk\">${window.__albPk}Card pack</span>` : k.rw ? `<span class=\"mr-rw\">${COIN}+${k.rw} coins</span>` : ''}")
R(": `${COIN}<b>+${k.rw}</b>`}</span>`; }", ": pk(k) ? `<i class=\"mr-pk\">${window.__albPk}</i><b>Card pack</b>` : `${COIN}<b>+${k.rw}</b>`}</span>`; }")
R("if (m.i < L.m.length) { save(); pay(k.rw);", "if (m.i < L.m.length) { save(); if (pk(k)) { ownT = Date.now(); window.__albMission(); return; } pay(k.rw);")
q = "[...document.querySelectorAll('#coach.on, #sheet.on, #flow.on, .jb-pop, .gm-pop, #fv, #dp,"; assert s.count(q) == 2; s = s.replace(q, q.replace('#fv, #dp,', '#fv, #alp, #dp,'))
R("t: () => 'Enter the $100 Free Roll', n: 1, v: m => m.ev.fr || (m.ev.frSeen && frIn())", "t: () => '$100 Free Roll', n: 1, v: m => m.ev.fr || (m.ev.frSeen && frIn())")
# never straight after another pop: three votes come first, and the bar says the pack is on its way
R("    let since = 0; const T0 = Date.now();\n    function tick() { if (!S || !S.user) return; welcome();", "    let since = 0, popV = -9; const T0 = Date.now();\n    function tick() { if (!S || !S.user) return; welcome(); if (busyEl()) popV = S.votes || 0;")
R("      const { m, L, k } = c; if (m.i === L.m.length - 1 && !k.fin) {", "      const { m, L, k } = c; if (pk(k) && ((S.votes || 0) - popV < 3 || (window.__popWait && window.__popWait('pack')))) return;\n      if (m.i === L.m.length - 1 && !k.fin) {")
R("<p>${k.s(val(k, m))}</p>` : `<span class=\"mr-mb", "<p>${pk(k) && val(k, m) >= k.n ? 'Your pack is coming' : k.s(val(k, m))}</p>` : `<span class=\"mr-mb")
# ---- the reveal ----
R("    got.push(IDS[Math.floor(Math.random() * 9)]);\n", "    { const L = IDS.filter(id => id !== first); got.push(L[Math.floor(Math.random() * L.length)]); } // never the same card twice in one pack\n")
a = s.index("    const n = a.got.length, o = offer(), newN = res.filter(r => r[1] === 'New').length;"); b = s.index("  function trade(o) { pop(`", a)
k = s.rindex("    if (!missing().length) return complete();\n", 0, a)
s = s[:k] + """    const n = a.got.length, o = offer(), newN = res.filter(r => r[1] === 'New').length, full = !missing().length, tr = o && missing().length === 1;
    const bar = v => `<span class="al-pg"><i><u style="width:${v / 9 * 100}%"></u></i><b>${v} / 9</b></span>`;
    return pop(`<p class="al-k">${TITLE.toUpperCase()}</p><h3>You earned a pack!</h3><div class="al-two fl shut">${res.map(r => card(r[0], r[1], 'dn')).join('')}<button type="button" class="al-seal" aria-label="Open pack">${PACK}</button></div>
        <div class="al-pw">${bar(n - newN)}<p class="al-t">Two cards for your album</p></div><button class="al-btn" data-fl>Open pack</button><button class="al-lk" data-x style="visibility:hidden">See my album</button>`,
      (d, close) => { const C = [...d.querySelectorAll('.al-card')], btn = d.querySelector('[data-fl]'), lk = d.querySelector('[data-x]'), calm = matchMedia('(prefers-reduced-motion: reduce)').matches; let shut = 0, up = n - newN;
        const seen = () => { d.querySelectorAll('.al-pg u').forEach(u => { u.style.width = up / 9 * 100 + '%'; }); d.querySelector('.al-pg b').textContent = `${up} / 9`; };
        const stars = c => { if (calm) return; for (let i = 0; i < 10; i++) { const e = document.createElement('i'); e.className = 'al-spk'; e.textContent = '★'; c.appendChild(e); const g = i * 36 * Math.PI / 180, r = 78 + (i % 3) * 22; e.animate([{ transform: 'translate(-50%,-50%) scale(.3)', opacity: 1 }, { transform: `translate(calc(-50% + ${Math.cos(g) * r}px),calc(-50% + ${Math.sin(g) * r}px)) scale(1.2) rotate(120deg)`, opacity: 0 }], { duration: 750, easing: 'cubic-bezier(.2,.7,.3,1)', fill: 'forwards' }).onfinish = () => e.remove(); } };
        const end = () => { const t = full ? 'Album complete!' : newN === 2 ? 'Two new cards!' : newN === 1 ? 'A new card!' : 'Two spares!'; d.querySelector('h3').textContent = t; d.querySelectorAll('.pt-rib textPath').forEach(x => { x.textContent = t; });
          d.querySelector('.al-t').innerHTML = full ? `All nine collected. ${REWARD} coins are yours` : tr ? `${esc(rvName(o.h))} has ${NM[o.get]}, the last one you need` : `Collect all 9 by Sunday for ${REWARD} coins`;
          btn.style.visibility = ''; btn.textContent = full ? `Collect ${REWARD} coins` : tr ? `Trade with ${esc(rvName(o.h))}` : 'Keep voting'; lk.textContent = tr && !full ? 'Keep voting' : 'See my album'; lk.style.visibility = '';
          const vote = () => { close(); try { go('judge'); } catch (e) {} };
          btn.onclick = () => { if (full) { if (!a.claimed) { a.claimed = 1; S.gems = (S.gems || 0) + REWARD; save(); close(); try { go('judge'); } catch (e) {} setTimeout(() => { try { gemExplosion(REWARD, { mid: 1 }); } catch (e) { try { paintGems(); } catch (e2) {} } rerender(); }, 260); } else close(); } else if (tr) { close(); setTimeout(() => trade(o), 230); } else vote(); }; lk.onclick = tr && !full ? vote : () => { close(); openAlbum(); }; };
        const flip = i => { const c = C[i]; if (!c || !c.classList.contains('dn') || c.dataset.f) return; c.dataset.f = 1; const show = () => { c.classList.remove('dn'); c.removeAttribute('role'); if (res[i][1] === 'New') { up++; seen(); stars(c); } if (++shut === C.length) setTimeout(end, calm ? 0 : 420); };
          if (calm || !c.animate) { show(); return; } c.animate([{ scale: '1 1' }, { scale: '0 1.06' }], { duration: 170, easing: 'ease-in' }).onfinish = () => { show(); c.animate([{ scale: '0 1.06' }, { scale: '1.06 1.06', offset: .7 }, { scale: '1 1' }], { duration: 300, easing: 'ease-out' }); }; };
        C.forEach((c, i) => { c.insertAdjacentHTML('beforeend', `<i class="al-bk" aria-hidden="true"><em>${PAW}</em></i>`); c.setAttribute('role', 'button'); c.setAttribute('aria-label', 'Flip card ' + (i + 1)); c.onclick = () => flip(i); });
        const two = d.querySelector('.al-two'), seal = d.querySelector('.al-seal'); let opened = 0;
        const open = () => { if (opened) return; opened = 1; btn.style.visibility = 'hidden'; const out = () => { seal.remove(); two.classList.remove('shut'); if (calm) { flip(0); flip(1); return; } stars(two); C.forEach((c, i) => c.animate([{ scale: '.3', translate: `${i ? -70 : 70}px 0` }, { scale: '1', translate: '0 0' }], { duration: 380, easing: 'cubic-bezier(.2,1.4,.4,1)' })); setTimeout(() => flip(0), 750); setTimeout(() => flip(1), 1500); };
          if (calm || !seal.animate) { out(); return; } seal.animate([{ transform: 'rotate(0)' }, { transform: 'rotate(-7deg) scale(1.05)' }, { transform: 'rotate(7deg) scale(1.08)' }, { transform: 'rotate(-7deg) scale(1.1)' }, { transform: 'rotate(5deg) scale(1.15)' }, { transform: 'scale(1.35)', opacity: 0 }], { duration: 620, easing: 'ease-in-out' }).onfinish = out; };
        seal.onclick = open; btn.onclick = open; }); }
  window.__albPk = PACK; window.__albMore = () => missing().length > 0; window.__albMission = () => { const a = A(); a.opened = 0; a.ready = 1; openPack(); };
""" + s[b:]
# ---- the 50-votes-a-day pack is gone ----
R("if (!a.opened && !a.ready) { a.pv = Math.min(PACK_V, a.pv + d); if (a.pv >= PACK_V) { a.ready = 1; setTimeout(() => { try { toast('Pack ready! Open it in Cards'); } catch (e) {} }, 600); } save(); } else save(); }", "save(); }")
R("'50 votes earned you a pack of cards for your album.'", "'You’ve got a pack of cards for your album.'")
R("Every 50 votes earns a pack once the set opens.", "Packs come from your vote missions.")
R("`<button class=\"al-cta\" data-vote>${PACK}<span><b>${a.opened ? 'Pack opened today' : 'Vote for a pack'}</b><small>${a.opened ? 'Next pack tomorrow' : `${togo} more vote${togo === 1 ? '' : 's'} today`}</small></span></button>`",
  "(() => { const q = window.__mrPack ? window.__mrPack() : { n: 20 }; return `<button class=\"al-cta\" ${q.nm ? 'data-miss' : 'data-vote'}>${PACK}<span><b>${q.nm ? 'Get your next pack' : 'Vote for a pack'}</b><small>${q.nm ? `Vote mission in ${q.nm}` : `${q.n} more vote${q.n === 1 ? '' : 's'}`}</small></span></button>`; })()")
R("const b = g.querySelector('[data-vote]'); if (b) b.onclick = () => go('judge');\n    const t = g.querySelector('[data-tr]')", "const b = g.querySelector('[data-vote]'); if (b) b.onclick = () => go('judge'); const ms = g.querySelector('[data-miss]'); if (ms) ms.onclick = () => window.__rvOpen('photos');\n    const t = g.querySelector('[data-tr]')")
Z = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) '
i = s.index('</head>')
s = s[:i] + '<style>/* missionpack css */\n' + Z + '.mr-pk{display:block;width:40px;height:48px;margin:-2px 0 -2px}' + Z + '.mr-pk svg{display:block;width:100%;height:100%;filter:drop-shadow(0 2px 3px rgba(20,33,61,.35))}' + Z + '.mr-rw.pk svg{width:24px;height:30px;margin-right:6px;vertical-align:middle}\n' + \
 Z + '#alp .al-card.dn{cursor:pointer;background:#F2C75C}' + Z + '#alp .al-card.dn>:not(.al-bk){visibility:hidden}' + Z + '#alp .al-bk{position:absolute;inset:0;display:none;place-items:center;border-radius:12px;border:4px solid #F2C75C;background:repeating-linear-gradient(45deg,#6A3BC6 0 9px,#5E31B8 9px 18px);font-style:normal}' + Z + '#alp .al-card.dn .al-bk{display:grid}' + \
 Z + '#alp .al-bk em{display:grid;place-items:center;width:88px;height:88px;border-radius:50%;background:#4A2399;box-shadow:0 0 0 3px #F2C75C;color:#F6D87A}' + Z + '#alp .al-bk svg{width:60px;height:60px;display:block}' + Z + '#alp .al-spk{position:absolute;left:50%;top:45%;z-index:5;color:#FFC93C;font:400 22px/1 sans-serif;text-shadow:0 0 2px #B8780B;pointer-events:none}\n' + \
 Z + '#alp .al-two{position:relative}' + Z + '#alp .al-two.shut .al-card{visibility:hidden!important}' + Z + '#alp .al-two.shut .al-card *{visibility:hidden!important}' + Z + '#alp .al-seal{position:absolute;inset:-14px 0;margin:auto;width:150px;padding:0;border:0;background:none;cursor:pointer;z-index:4}' + Z + '#alp .al-seal svg{display:block;width:100%;height:100%;filter:drop-shadow(0 10px 14px rgba(20,33,61,.35))}' + Z + '#alp .al-pg{display:flex;align-items:center;gap:10px;margin:14px 6px 8px}' + Z + '#alp .al-pg i{flex:1;height:14px;border-radius:9px;background:#DDE4F2;overflow:hidden;box-shadow:inset 0 1px 2px rgba(20,33,61,.18)}' + Z + '#alp .al-pg u{display:block;height:100%;border-radius:9px;background:linear-gradient(#4A8BFF,#1C45B5);transition:width .5s;text-decoration:none}' + Z + "#alp .al-pg b{font:900 18px/1 Fraunces,Georgia,serif;font-variation-settings:'opsz' 9;color:#14213D}\n</style>\n" + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('missionpack ok')
