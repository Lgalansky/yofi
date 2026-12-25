"""The last spin delivers the mission prize (Dec 25, 13:14, user: "Let's try this"). Runs last, after votepct.py.
usage: python3 lastspin.py in.html out.html
- 3 votes to go: the mission bar glows, the prize wobbles, the line counts down ("3 votes to go", "Last vote!").
- Before the last vote the prize flies from the mission card onto the reels, which wait with three faint copies; the pill says "Last vote!".
- The last spin always lands the prize, whether or not the pick matched (matching still pays its coins). The third reel slows for about a second with a drum roll.
- The three tiles slam together, grow, and the "unlocked" pop opens from them. Full version for games and card packs; missions that only pay coins get a short one on the reels.
- Preview only: "Test: mission payoff" in Settings puts the player three votes from the end of the place they are in (remove before live, with reeltest.py)."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* lastspin */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
# ---- mission side ----
R("n, v: m => (S.votes || 0) - m.v0, s: v => `${v} of ${n} votes`,", "n, v: m => (S.votes || 0) - m.v0, s: v => n - v === 1 ? 'Last vote!' : n - v > 1 && n - v < 4 ? `${n - v} votes to go` : `${v} of ${n} votes`,")
R("window.__mrTest = { S: () => S, M, place, cur };", """/* lastspin */ window.__mrDlv = () => { try { if (!S.user) return null; const { m, L, k } = cur(); if (k.tap !== vote || !k.bar || k.gold) return null; const left = k.n - (k.v(m) || 0); if (left < 1) return null; let P;
      if (k.fin) P = L.win ? { c: 1, rw: k.rw } : { img: L.img(), nm: L.prize, full: 1 };
      else if (pk(k)) { if ((S.votes || 0) + left - popV < 3) return null; P = { html: window.__albPk, nm: 'Card pack', full: 1 }; }
      else if (k.nx) P = { img: k.nx.ic(), nm: k.nx.st, full: 1 };
      else { const nk = L.m[m.i + 1]; P = nk && nk.pop && !(nk.fr && frIn()) ? { img: (nk.pop.img || nk.ic)(), nm: nk.pop.nm, full: 1 } : { c: 1, rw: k.rw }; }
      return Object.assign({ left, key: [m.lv, m.i, m.fin, m.mid].join('.') }, P); } catch (e) { return null; } };
    window.__mrTest = { S: () => S, M, place, cur };""")
R("      if (!c || val(c.k, c.m) < c.k.n) { since = 0; return; }", "      if ((window.__dlvHold || 0) > Date.now()) { since = 0; return; }\n      if (!c || val(c.k, c.m) < c.k.n) { since = 0; return; }")
R("(at === 'studio' && !r ? 1500 : 600)) return; since = 0;", "(at === 'studio' && !r ? 1500 : window.__dlvGo ? 0 : 600)) return; since = 0; window.__dlvGo = 0;")
# ---- reels ----
R("if (SP()) o[2] = SP(); return `<span class=\"rl-s\">", "if (SP()) o[2] = SP(); if (dlv && !dlv.c) o[1] = 'dlv'; return `<span class=\"rl-s\">")
R("  let cur = null, el = null, spk = null, spins = 0, last = ['c', 'h', 'coins'], busy = 0;", """  let cur = null, el = null, spk = null, spins = 0, last = ['c', 'h', 'coins'], busy = 0;
  let dlv = null, armed = null; const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches, dNow = () => window.__mrDlv ? window.__mrDlv() : null, dSY = D => { SY.dlv = D.c ? SY.c : D.img ? `<img class="rc dlvi" src="${D.img}" alt="">` : `<span class="rc dlvh">${D.html || ''}</span>`; };
  const sDrum = ms => { if (!audio()) return; const t = ac.currentTime, E = ms / 1000; for (let x = 0, g = .075; x < E - .04; x += g, g = Math.max(.042, g * .965)) { const v = .16 + .34 * x / E; noise(t + x, .035, v, 420); tone(t + x, 128, .05, v * .9, 'sine', 84); } try { dip(E + .4); } catch (e) {} };
  // before the last vote: the prize leaves the mission card and waits on the reels
  const arm = D => { armed = D.key; dSY(D); const wait = () => { if (busy || armed !== D.key || !el) return; el.classList.add('ls-arm'); if (!D.c) { el.innerHTML = [0, 1, 2].map(() => `<i class="on ls-gh">${SY.dlv}</i>`).join(''); try { sStop(2); } catch (e) {} } };
    const a = document.querySelector('#gmV .mr-py img, #gmV .mr-py .mr-pk'), sh = document.getElementById('shell'); if (D.c || calm() || !a || !a.getClientRects().length) { wait(); return; }
    const s = sh.getBoundingClientRect(), p = a.getBoundingClientRect(), q = el.getBoundingClientRect(), f = document.createElement('div'); f.className = 'dlv-f'; f.innerHTML = SY.dlv; f.style.cssText = `left:${p.left - s.left}px;top:${p.top - s.top}px;width:${p.width}px;height:${p.height}px`; sh.appendChild(f);
    const dx = q.left + q.width / 2 - p.left - p.width / 2, dy = q.top + q.height / 2 - p.top - p.height / 2; f.animate([{ transform: 'none' }, { transform: `translate(${dx * .12}px,-14px) scale(1.45) rotate(-7deg)`, offset: .28 }, { transform: `translate(${dx * .62}px,${dy * .52}px) scale(1.6) rotate(5deg)`, offset: .66 }, { transform: `translate(${dx}px,${dy}px) scale(.9)` }], { duration: 820, easing: 'cubic-bezier(.45,0,.35,1)' }).onfinish = () => { f.remove(); wait(); }; setTimeout(() => f.remove(), 1500); };
  const dTick = () => { const D = dNow(), g = document.getElementById('gmV'); if (g) { const n = D && D.left < 4 ? String(D.left) : ''; if ((g.dataset.dlv || '') !== n) { if (n) g.dataset.dlv = n; else delete g.dataset.dlv; } }
    if (D && D.left === 1) { const jc = document.getElementById('jcard'); if (!busy && !judging && armed !== D.key && jc && !jc.classList.contains('out') && !(window.__mrBusy && window.__mrBusy())) arm(D); } else if (armed && !busy) { armed = null; if (el) { el.classList.remove('ls-arm'); if (el.querySelector('.ls-gh')) { last = ['c', 'h', 'coins']; show(); } } } };
  // three tiles slam into one, which grows into the pop
  const merge = D => new Promise(done => { const sh = document.getElementById('shell'), s = sh.getBoundingClientRect(), K = [...el.children].map(c => c.getBoundingClientRect()), fin = () => { last = ['c', 'h', 'coins']; if (!busy) show(); done(); }; if (calm()) { setTimeout(fin, 900); return; }
    const o = document.createElement('div'); o.className = 'dlv-o'; o.innerHTML = '<u></u>' + K.map(k => `<div class="dlv-t" style="left:${k.left - s.left}px;top:${k.top - s.top}px;width:${k.width}px;height:${k.height}px">${SY.dlv}</div>`).join(''); const T = [...o.querySelectorAll('.dlv-t')], m = K[1];
    setTimeout(() => { sh.appendChild(o); el.classList.add('ls-emp'); T.forEach((t, i) => t.animate([{ transform: 'none' }, { transform: `translate(${(i - 1) * 9}px,0) scale(1.06)`, offset: .45 }, { transform: `translate(${m.left - K[i].left}px,0)` }], { duration: 300, easing: 'ease-in', fill: 'forwards' }));
      setTimeout(() => { try { sStop(2); } catch (e) {} T[0].remove(); T[2].remove(); const t = T[1], z = Math.min(200, s.width * .47) / m.width, dy = s.height * .4 - (m.top - s.top + m.height / 2); o.classList.add('ls-lit'); t.classList.add('ls-one'); t.animate([{ transform: 'scale(1.35)' }, { transform: `translate(0,${dy * .85}px) scale(${z * 1.14}) rotate(-4deg)`, offset: .62 }, { transform: `translate(0,${dy}px) scale(${z})` }], { duration: 560, easing: 'cubic-bezier(.3,.8,.4,1)', fill: 'forwards' });
        setTimeout(() => { el.classList.remove('ls-emp'); fin(); const t0 = Date.now(), iv = setInterval(() => { if (Date.now() - t0 > 2400 || document.querySelector('#coach.on, #alp, .al-pop, .gm-pop')) { clearInterval(iv); o.classList.add('ls-bye'); setTimeout(() => o.remove(), 260); } }, 60); }, 820); }, 300); }, 620); });""")
R("busy = 1; const sp = SP(), to = hit ?", "busy = 1; { const D = dNow(); dlv = D && D.left === 1 ? D : null; if (dlv) dSY(dlv); document.querySelectorAll('.dlv-f').forEach(f => f.remove()); } const sp = SP(), W = dlv ? [320, 640, dlv.full ? 1950 : 1200] : STOP, to = dlv ? (dlv.c ? ['c', 'c', 'c'] : ['dlv', 'dlv', 'dlv']) : hit ?")
R("cur = hit ? sp : null; spins++;", "cur = hit && !dlv ? sp : null; spins++;")
R("    STOP.forEach((ms, i) => setTimeout(() => { const c = el.children[i];", "    if (dlv) setTimeout(() => { const c = el.children[2]; if (c) c.classList.add('ls-slow'); el.classList.add('ls-hold'); try { sDrum(W[2] - W[1] - 60); } catch (e) {} }, W[1] + 30);\n    W.forEach((ms, i) => setTimeout(() => { const c = el.children[i];")
R("const sp = hit && cur && S.rlSp ? S.rlSp : null; b.textContent = sp ?", """const D = dlv; if (D) { dlv = null; armed = null; el.classList.remove('ls-arm', 'ls-hold'); b.className = 'rl-t sp'; b.textContent = D.c ? `Mission done! +${D.rw}` : `${D.nm}!`; b.style.top = (el.offsetTop - 38) + 'px'; document.getElementById('shell').appendChild(b); el.classList.add('win', 'big'); setTimeout(() => { b.remove(); el.classList.remove('big'); if (!busy) el.classList.remove('win'); }, D.full ? 620 : 1300); try { sWin(8); } catch (e) {}
      if (D.full) { window.__dlvHold = Date.now() + 5000; window.__dlvP = merge(D).then(() => { window.__dlvGo = 1; window.__dlvHold = 0; }); } return; }
    const sp = hit && cur && S.rlSp ? S.rlSp : null; b.textContent = sp ?""")
R("const pill = () => { const h = document.querySelector('#judge .vch'); if (!h || busy) return; const n = next();", "const pill = () => { const h = document.querySelector('#judge .vch'); if (!h || busy) return; const n = next(), D = dNow(), lv = D && D.left === 1 && armed === D.key ? D : null;")
R("b.onclick = () => { const w = {", "b.onclick = () => { const D1 = dNow(); if (D1 && D1.left === 1) { toast(D1.c ? 'Your next vote finishes the mission.' : `Your next vote wins the ${D1.nm}, whichever photo you pick.`); return; } const w = {")
R("const sp = SP(), key = sp || String(n);", "const sp = lv ? 'dlv' : SP(), key = lv ? 'dlv' + lv.key : sp || String(n);")
R("b.innerHTML = sp ? `Win ${SY[sp]}` :", "b.innerHTML = lv ? `Last vote!${lv.c ? '' : SY.dlv}` : sp ? `Win ${SY[sp]}` :")
R("if (!ok) return; pill(); fitT();", "if (!ok) return; dTick(); pill(); fitT();")
R("await sleep(agree ? 380 : 900);", "await sleep(agree ? 380 : 900); if (window.__dlvP) { await window.__dlvP; window.__dlvP = null; }")
# ---- tester's button ----
R("""id="mGr">Test: a rival grabs your photo</button>""", """id="mGr">Test: a rival grabs your photo</button><button class="btn quiet block" id="mMp">Test: mission payoff</button>""")
R("if ($('#mGr')) $('#mGr').onclick", "if ($('#mMp')) $('#mMp').onclick = () => { closeSheet(); const m = window.__mrTest.M(); m.i = 3; m.mid = null; m.fin = (S.votes || 0) - 7; save(); $('#segJudge').click(); };\n  if ($('#mGr')) $('#mGr').onclick")
P = 'html:is(#lsA,#lsB,#lsC,#lsD,html) body:is(#lsE,#lsF,#lsG,#lsH,body)'
C = """
@ #shell #gmV[data-dlv] .mr-bar i{animation:lsGlow .9s ease-in-out infinite alternate}
@ #shell #gmV[data-dlv] .mr-tx p{color:#1346CC!important;font-weight:900!important}
@ #shell #gmV[data-dlv] .mr-py img,@ #shell #gmV[data-dlv] .mr-py .mr-pk{animation:lsWob 2.2s ease-in-out infinite}
@ #shell #gmV[data-dlv="2"] .mr-py img,@ #shell #gmV[data-dlv="2"] .mr-py .mr-pk{animation-duration:1.4s}
@ #shell #gmV[data-dlv="1"] .mr-py img,@ #shell #gmV[data-dlv="1"] .mr-py .mr-pk{animation-duration:.8s}
@ #shell .dlv-f{position:absolute;z-index:60;pointer-events:none;border-radius:13px;overflow:hidden;box-shadow:0 0 0 2.500px #fff,0 0 22px 8px #FFE27A}
@ .dlv-f .rc,@ .dlv-t .rc,@ #rl .dlvh{width:100%!important;height:100%!important;object-fit:cover!important;display:block!important;margin:0!important}
@ #shell .dlvi.rc,@ #shell #rl .dlvi.rc,@ #shell #rl .rl-s>.dlvi.rc{object-fit:contain!important;background:#0A1346!important}
@ #shell #rl>i>.dlvi.rc,@ #shell #rl>i>.dlvh.rc{position:absolute!important;inset:0!important;height:100%!important;min-height:0!important}
@ #shell #rl .dlvh{display:grid!important;place-items:center} @ #shell #rl .dlvh>*{width:auto!important;height:92%!important}
@ .dlvh{background:linear-gradient(#EAF1FF,#C9DAFF)} @ .dlvh>*{width:100%!important;height:100%!important;display:block!important;object-fit:contain!important}
@ #shell #rl.ls-arm{animation:lsArm .8s ease-in-out infinite alternate}
@ #shell #rl .ls-gh .rc{opacity:.38;filter:saturate(.55)}
@ #shell #rl.ls-hold{animation:lsShk .09s linear infinite}
@ #shell #rl .ls-slow .rl-s{animation-duration:.62s!important;filter:none!important}
@ #shell #rl.ls-hold>i:not(.ls-slow){box-shadow:0 0 0 2px #fff,0 0 14px 4px #FFE27A!important}
@ #shell #rl.ls-emp>i>*{visibility:hidden}
@ #judge .rl-g .dlvh{display:inline-block!important;width:27px!important;height:27px!important;border-radius:7px;overflow:hidden;vertical-align:middle}
@ #shell .dlv-o{position:absolute;inset:0;z-index:62;pointer-events:none}
@ #shell .dlv-o u{position:absolute;inset:0;opacity:0;background:radial-gradient(circle at 50% 40%,rgba(255,226,122,.95) 0,rgba(255,226,122,.35) 22%,rgba(11,20,48,.72) 58%);transition:opacity .35s}
@ #shell .dlv-o.ls-lit u{opacity:1} @ #shell .dlv-o.ls-bye{opacity:0;transition:opacity .24s}
@ #shell .dlv-t{position:absolute;border-radius:12px;overflow:hidden;box-shadow:0 0 0 1.500px #C27C0C}
@ #shell .dlv-t.ls-one{box-shadow:0 0 0 2px #fff,0 0 12px 5px #FFE27A}
@media (prefers-reduced-motion:reduce){ @ #shell #gmV[data-dlv] *,@ #shell #rl.ls-arm,@ #shell #rl.ls-hold{animation:none!important} }
@keyframes lsGlow{to{filter:brightness(1.35);box-shadow:0 0 10px 2px #7FB0FF}}
@keyframes lsWob{0%,55%,100%{transform:none}62%{transform:rotate(-7deg) scale(1.08)}72%{transform:rotate(7deg) scale(1.08)}82%{transform:rotate(-4deg)}}
@keyframes lsArm{to{filter:brightness(1.1) drop-shadow(0 0 13px #FFE27A)}}
@keyframes lsShk{0%,100%{margin-left:0}50%{margin-left:2px}}
""".replace('@media', '%m').replace('@keyframes', '%k').replace('@ ', P + ' ').replace('%m', '@media').replace('%k', '@keyframes')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* lastspin css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('lastspin ok')
