# cityflow (Jan 2 2027, 15:06, Larry: the end-of-mission pop "should not be on a dark background and it's not fun at all", "pack comes first", "then after maybe 5 votes to complete. I hate pop after pop",
#  and the map should move from Paris to Santorini and zoom in, with a different background for voting). Runs after nextkeep.py.
#  All missions done -> card pack -> back to voting -> 5 votes ("5 votes to finish Paris") -> ONE full screen: Paris, your best photo, a gold seal, Collect 500 coins ->
#  the city closes into its pin, the plane flies, the gold pin and card move to the next city, it zooms in and you land there -> Keep voting, now with that city behind the votes.
#  The five votes start again at one more vote if something else pops up at that moment. `S.finOw` = { pay, pk, nm, bg, lv, v }.
#  Also: pack title letters no longer lose their gold at the right edge on iPhone (solid gold under the gradient).
#  usage: python3 cityflow.py in.html out.html
import sys, re
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)

# ---- pack title: solid gold below the gradient copy, and a subtitle that says why you got it ----
R("${['c1', 'c2', 'c3'].map((c, i) => `<text class=\"${c}\" style=\"font-size:${sz}px\" ${i ? '' : 'transform=\"translate(0 3.5)\"'}>", "${['c1', 'c2', 'c0', 'c3'].map((c, i) => `<text class=\"${c === 'c0' ? 'c3' : c}\" style=\"font-size:${sz}px${c === 'c0' ? ';fill:#FFDE8A!important' : ''}\" ${i ? '' : 'transform=\"translate(0 3.5)\"'}>")
R("say(TITLE, 'Mystery pack')", "say(TITLE, window.__pkSub || 'Mystery pack'); window.__pkSub = ''")

# ---- order: pack, five votes, celebration ----
a = s.index("      if (o.pay) { const d = dy(); if (d.fin) { results(1); return; }"); a = a if a > 0 else 0
b = s.index("    const got = () => {", a)
s = s[:a] + """      /* cityflow */ if (o.pk) { if (!(window.__albMore && window.__albMore())) { o.pk = 0; if (!o.pay) S.finOw = null; save(); return; }
        window.__pkSub = o.nm ? `Your ${o.nm} prize` : ''; window.__albMission(); setTimeout(() => { if (document.getElementById('alp')) { owH = 0; if (o.pay) { o.pk = 0; o.v = S.votes || 0; pkB = 1; } else S.finOw = null; save(); } }, 250); return; }
      if (o.pay && at === 'judge') finale({ lv: o.lv || (dy().fin ? M().lv || 1 : Math.max(1, (M().lv || 1) - 1)), pays: 1 }); }
    // votes left before the city is finished
    const CFV = 5, owing = () => { const o = S.finOw; return o && o.pay ? (o.pk ? CFV : Math.max(0, CFV - ((S.votes || 0) - (o.v == null ? (o.v = S.votes || 0) : o.v)))) : 0; };
    window.__cfOw = () => { try { return S && S.finOw && S.finOw.pay ? 1 : 0; } catch (e) { return 0; } };
    // after the pack the cards land in the album; then back to voting by itself, unless you tap something
    let pkB = 0, pkT = 0; document.addEventListener('pointerdown', () => { if (pkB === 2) pkB = 0; }, true);
    setInterval(() => { if (!pkB) return; if (document.getElementById('alp')) { pkB = 1; pkT = 0; return; } if (!pkT) { pkT = Date.now(); pkB = 2; return; } if (Date.now() - pkT > 2600) { pkB = 0; pkT = 0; if (!document.querySelector('#coach.on, #sheet.on, #flow.on, #dp, #pp')) vote(); } }, 150);
""" + s[b:]
R("const o = isOwed(); if (!o) return; const at =", "const o = isOwed(); if (!o) return; if (o.pay && !o.pk) { const n = owing(); if (n) { owT = 0; return; } if (document.querySelector('#coach.on, .dlv-o, #dp, #pp, .jb-pop, .gm-pop')) { o.v = (S.votes || 0) - CFV + 1; save(); owT = 0; return; } } const at =")
R("if (Date.now() - owT < (owH ? 300 : 1600)) return;", "if (Date.now() - owT < (owH ? 300 : o.pay && !o.pk ? 900 : 1600)) return;")
R("nm: place(m.lv || 1).nm, bg: place(m.lv || 1).bg };", "nm: place(m.lv || 1).nm, bg: place(m.lv || 1).bg, lv: m.lv || 1, v: (S.votes || 0) - (window.__albMore && window.__albMore() ? 0 : 5) };")
# finish() no longer opens the old pop by itself
R(": 0) : 0; save(); results(1); }", ": 0) : 0; save(); }")

# no bonus grab from the slot between the last mission and the celebration: it pays coins instead (Jan 2, 15:28)
R("if (kind === 'shield' && !window.__vfForce) { const d = S.mr && S.mr.dy, n =", "if (kind === 'steal' && !window.__vfForce) { const d = S.mr && S.mr.dy; if (window.__cfOw() || (d && !d.fin && d.L && d.i >= d.L.length)) kind = 'coins'; } if (kind === 'shield' && !window.__vfForce) { const d = S.mr && S.mr.dy, n =")
# ---- the Vote bar during the five votes ----
R("let h; const of = offer(); if (of) {", "let h; const of = window.__cfOw() ? 0 : offer(); if (window.__cfOw()) { const l = owing(); h = `<span class=\"mr-tl c\"><img src=\"${A[S.finOw.bg || L.bg]}\" class=\"dy-ct\" alt=\"\"></span><div class=\"mr-tx\"><h3>${l < 1 ? 'Here it comes!' : l === 1 ? 'Last vote!' : `${l} votes to go`}</h3><span class=\"mr-bar\"><i style=\"width:${Math.max(4, (CFV - l) / CFV * 100)}%\"></i></span><p>Finish ${S.finOw.nm || L.nm}</p></div><span class=\"mr-py\">${COIN}<b>+${FIN}</b></span>`; if (t) t.textContent = `${S.finOw.nm || L.nm}`; } else if (of) {")
R("if (t && !offer() && t.textContent !== lab)", "if (t && !window.__cfOw() && !offer() && t.textContent !== lab)")
R("const q = dy(); if (offer()) { toPot(); return; } if (q.fin) {", "const q = dy(); if (window.__cfOw()) return; if (offer()) { toPot(); return; } if (q.fin) {")
R("<p>Tap to see how you did</p>", "<p>${place((m.lv || 1) + 1).nm} missions start at 8 AM</p>")
# the Missions road
R("d.fin ? `${place(lv + 1).nm} opens at 8 AM` : cityT(", "d.fin && window.__cfOw() ? 'A few votes to finish' : d.fin ? `${place(lv + 1).nm} missions start at 8 AM` : cityT(")
R("d.fin ? `${PL[nx].nm} opens at 8 AM.` :", "d.fin ? `${PL[nx].nm} missions start at 8 AM.` :")
R("JD.fin ? `${JD.nx} opens at 8 AM` :", "JD.fin ? `${JD.nx} missions start at 8 AM` :")

# ---- you have landed: the next city is behind the votes ----
R("window.__mrBg = () => { try { return A[place(M().lv).bg] || ''; }", "const atLv = () => { const m = M(), d = m.dy; return (m.lv || 1) + (d && d.fin && d.gm && !window.__cfOw() ? 1 : 0); }; window.__mrBg = () => { try { return A[place(atLv()).bg] || ''; }")
R("window.__mrPkBg = () => { try { return A[place(M().lv || 1).bg]; }", "window.__mrPkBg = () => { try { return A[place(atLv()).bg]; }")

# ---- globe: a lit pin for the next city, shown on landing ----
R('<clipPath id="gbC">', '<clipPath id="gbC${i}">'); R('clip-path="url(#gbC)"', 'clip-path="url(#gbC${i})"')
R('<g class="gb-nx">${big(nx, 0)}</g>${big(q, 1)}', '<g class="gb-nx">${big(nx, 0)}</g><g class="gb-n2" style="display:none">${big(nx, 1)}</g><g class="gb-q">${big(q, 1)}</g>')
R("> (pn.dataset.at === 'judge' ? 900 : 1900)) world('end');", "> (pn.dataset.at === 'judge' ? 900 : 1900)) window.__cfFly();")
R("nx = g.querySelector('.gb-nx'), lo = Q[6]", "nx = g.querySelector('.gb-nx'), n2 = g.querySelector('.gb-n2'), lo = Q[6]")
R("      if (end) d.gm = 1;" if "      if (end) d.gm = 1;" in s else "if (end) d.gm = 1;", "window.__cfGl = (d, lv) => globe(d, lv, d.L.length, gridC(d, lv), 2); if (end) d.gm = 1;")
i = s.index("window.__cfGl = "); s = s.replace("window.__cfGl = (d, lv) => globe(d, lv, d.L.length, gridC(d, lv), 2); ", "", 1)
R("window.__gbWorld = world;", "window.__gbWorld = world; window.__cfGl = (d, lv) => globe(d, lv, d.L.length, gridC(d, lv), 2);")
# looking at the globe after landing: the plane is at the new city
R("if (!end) return;\n      const put = t =>", "if (!end && !(d.fin && d.gm)) return;\n      const put = t =>"); R("if (calm) { land(); return; }", "if (calm || !end) { land(); return; }")

# ---- the celebration ----
a = s.index("function results(pays) {"); b = s.index("/* dayroad */", a)
s = s[:a] + r"""function results() { finale({ lv: M().lv || 1, view: 1 }); }
    window.__cfFly = () => finale({ lv: M().lv || 1, fly: 1 });
    const SEAL = n => { let p = ''; for (let i = 0; i < 40; i++) { const r = i % 2 ? 54 : 60, a = i * Math.PI / 20; p += (i ? 'L' : 'M') + (64 + r * Math.cos(a)).toFixed(1) + ' ' + (64 + r * Math.sin(a)).toFixed(1); } return `<svg viewBox="0 0 128 128" aria-hidden="true"><defs><linearGradient id="cfS" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF3B4"/><stop offset=".5" stop-color="#FFC83A"/><stop offset="1" stop-color="#E8960F"/></linearGradient></defs><path d="${p}Z" fill="url(#cfS)" stroke="#fff" stroke-width="3" stroke-linejoin="round"/><circle cx="64" cy="64" r="44" fill="none" stroke="#B96F08" stroke-width="2.500" stroke-dasharray="1 6" stroke-linecap="round"/><path d="M42 52l14 14 29-32" fill="none" stroke="#0F2A66" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/><text x="64" y="93" text-anchor="middle" font-family="Nunito Sans,sans-serif" font-weight="900" font-size="17" fill="#0F2A66">${n}</text></svg>`; };
    // one screen from "Paris complete!" to standing in the next city. o: { lv, pays | view | fly }
    function finale(o) {
      const sh = document.getElementById('shell'); if (!sh || document.getElementById('gbm')) return;
      const d = dy(), L = place(o.lv), N = place(o.lv + 1), here = o.lv === (M().lv || 1), calm = matchMedia('(prefers-reduced-motion: reduce)').matches, snd = (...a) => { try { window.__snd(...a); } catch (e) {} };
      const rib = (t, id) => window.__dstRib(t).replace(/dsrP/g, id + 'P').replace(/id="(\w+)"/g, `id="$1${id}"`).replace(/url\(#(\w+)\)/g, `url(#$1${id})`).replace(/href="#(\w+)"/g, `href="#$1${id}"`);
      const X = mine().map(p => ({ p, v: ((d.ph || {})[p.id] || {}).v || 0 })).sort((a, b) => b.v - a.v || b.p.s.total - a.p.s.total)[0], vn = here ? d.vn || 0 : 0, vr = d.vr || 0;
      const h1 = X && X.v && here ? `<i class="mr-nm">${nm(X.p)}</i> got ${X.v} vote${X.v === 1 ? '' : 's'}!` : vn ? `${vr} of ${vn} picks right!` : 'All missions done!', p1 = X && X.v && vn ? `You picked ${vr} of ${vn} right` : '';
      const e = document.createElement('div'); e.id = 'gbm'; e.className = 'cf'; e.setAttribute('role', 'dialog'); e.setAttribute('aria-modal', 'true'); e.setAttribute('aria-label', `${L.nm} complete`); e.tabIndex = -1;
      const conf = Array.from({ length: 34 }, (_, i) => `<i style="left:${(i * 37) % 100}%;background:${['#2A5FDC', '#FFC629', '#fff', '#F2685C', '#2FB36B'][i % 5]};animation-duration:${3.2 + (i * 7 % 10) * .28}s;animation-delay:${-(i * 13 % 40) / 10}s;--r:${i % 2 ? 540 : -480}deg;--x:${(i * 29 % 70) - 35}px"></i>`).join('');
      e.innerHTML = `<div class="cf-g"><div class="mr jn gbm-i">${window.__cfGl({ ...d, fin: 1 }, o.lv)}</div></div>
        ${o.fly ? '' : `<div class="cf-s cf-a" style="background-image:url('${A[L.bg]}')"><span class="cf-ray"></span><span class="cf-cf">${conf}</span>
          <div class="cf-rb">${rib(`${L.nm} complete!`, 'cfA')}</div><div class="cf-ph"><span><img src="${X ? X.p.src : A[L.bg]}" alt=""></span><em>${SEAL(`${(o.lv - 1) % PL.length + 1} of ${PL.length}`)}</em></div>
          <div class="cf-c"><h3>${h1}</h3>${p1 ? `<p>${p1}</p>` : ''}<button type="button" class="gbm-b cf-b1">${o.pays ? `Collect ${FIN} coins` : 'Keep voting'}</button></div>${o.pays ? `<b class="cf-w">${COIN}<span>${Math.floor(S.gems || 0).toLocaleString('en-US')}</span></b>` : ''}</div>`}
        ${o.view ? '' : `<div class="cf-s cf-z" style="background-image:url('${A[N.bg]}')"><div class="cf-rb">${rib(`Welcome to ${N.nm}!`, 'cfZ')}</div><div class="cf-c"><h3>City ${o.lv % PL.length + 1} of ${PL.length}</h3><p>${here ? 'New missions start at 8 AM' : 'Your new missions are ready'}</p><button type="button" class="gbm-b cf-b2">Keep voting</button></div></div>`}`;
      sh.appendChild(e); try { e.focus({ preventScroll: true }); } catch (x) {}
      const $q = q => e.querySelector(q), a = $q('.cf-a'), z = $q('.cf-z'), go = f => { if (e.isConnected) f(); }, T = (f, ms) => setTimeout(() => go(f), calm ? Math.min(ms, 80) : ms);
      const done = () => { e.classList.add('out'); setTimeout(() => e.remove(), 260); vote(); };
      if (a) { snd('fan'); T(() => { snd('land', 1); $q('.cf-ph em').classList.add('hit'); $q('.cf-ph').classList.add('bump'); }, 950); } else if (!o.view) T(fly, 300);
      const g = $q('svg[data-q]'), G = $q('.gb-g'), Q = g.dataset.q.split(',').map(Number), pl = g.querySelector('.gb-pl'), gd = g.querySelector('.gb-gold'), lo = Q[6], hi = Q[7], at = t => [0, 1].map(i => (1 - t) ** 2 * Q[i] + 2 * t * (1 - t) * Q[2 + i] + t * t * Q[4 + i]);
      const put = t => { const q = at(t), c = at(t + .02); pl.setAttribute('transform', `translate(${q}) rotate(${Math.atan2(c[1] - q[1], c[0] - q[0]) * 180 / Math.PI}) scale(1.15)`); gd.setAttribute('stroke-dasharray', `${(t * 100).toFixed(1)} 200`); }; put(lo);
      const spot = i => { const r = g.getBoundingClientRect(), b = e.getBoundingClientRect(), k = r.width / 852; return [r.left - b.left + Q[i] * k, r.top - b.top + (Q[i + 1] - 66) * k]; };
      const iris = (el, p, from, to, ms, f) => { const c = r => `circle(${r}px at ${p[0].toFixed(1)}px ${p[1].toFixed(1)}px)`; if (calm || !el.animate) { f(); return; } el.style.willChange = 'clip-path'; const an = el.animate([{ clipPath: c(from), webkitClipPath: c(from) }, { clipPath: c(to), webkitClipPath: c(to) }], { duration: ms, easing: 'cubic-bezier(.5,.05,.25,1)', fill: 'both' }); an.onfinish = () => go(f); };
      const BIG = Math.hypot(e.clientWidth, e.clientHeight) + 40;
      // the gold card slides along with the plane
      const C = [...e.querySelectorAll('.gb-r .gb-c')]; let fr = null;
      if (C.length > 1) { fr = document.createElement('i'); fr.className = 'cf-fr'; C[0].parentElement.appendChild(fr); const c = C[0]; Object.assign(fr.style, { left: c.offsetLeft + 'px', top: c.offsetTop + 'px', width: c.offsetWidth + 'px', height: c.offsetHeight + 'px' }); }
      let st = 0;
      function fly() { if (st) return; st = 1; if (a) a.remove(); snd('fly'); const c0 = C[0], c1 = C[1]; let t0 = 0; const DUR = 2300;
        const step = now => { if (!e.isConnected || st > 1) return; if (!t0) t0 = now; const k = Math.max(0, Math.min(1, (now - t0 - 350) / DUR)), q = k < .5 ? 2 * k * k : 1 - (-2 * k + 2) ** 2 / 2; put(lo + (hi - lo) * q); if (fr) fr.style.transform = `translateX(${(c1.offsetLeft - c0.offsetLeft) * q}px)`; if (k < 1) requestAnimationFrame(step); else land(); };
        if (calm) land(); else requestAnimationFrame(step); }
      function land() { if (st > 1) return; st = 2; put(hi); if (fr) fr.style.transform = `translateX(${C[1].offsetLeft - C[0].offsetLeft}px)`; g.querySelector('.gb-nx').style.display = 'none'; const n2 = g.querySelector('.gb-n2'); n2.style.display = ''; n2.classList.add('hop'); { const l = C[1] && C[1].querySelector('b svg'); if (l) l.remove(); } pl.style.opacity = 0; snd('good');
        T(() => { snd('rise', .5); e.classList.add('dive'); const p = spot(4); G.style.transformOrigin = `${Q[4] / 8.52}% ${(Q[5] - 66) / 8.77}%`; if (!calm) G.animate([{ transform: 'none' }, { transform: 'scale(7)' }], { duration: 1150, easing: 'cubic-bezier(.6,0,.6,1)', fill: 'both' });
          T(() => { z.classList.add('on'); iris(z, p, 24, BIG, 900, () => { z.style.clipPath = ''; }); T(() => { z.classList.add('in'); snd('fan'); }, 520); if (here) { d.gm = 1; d.gp = 1; save(); } }, 420); }, 850); }
      if (a) $q('.cf-b1').onclick = ev => { ev.stopPropagation(); const b = ev.currentTarget; if (b.disabled) return; b.disabled = true; if (!o.pays) { done(); return; }
        const g0 = Math.floor(S.gems || 0); S.finOw = null; S.gems = (S.gems || 0) + FIN; d.gp = 1; save(); try { paintGems(); } catch (x) {} snd('coins');
        const w = $q('.cf-w'), ws = w.querySelector('span'), B = b.getBoundingClientRect(), W = w.getBoundingClientRect(), E = e.getBoundingClientRect(); b.textContent = `+${FIN} coins`;
        if (!calm) for (let i = 0; i < 16; i++) { const c = document.createElement('span'); c.className = 'cf-co'; c.innerHTML = COIN; a.appendChild(c); const x0 = B.left + B.width * (.2 + .6 * (i * 7 % 16) / 16) - E.left, y0 = B.top - E.top, x1 = W.left + 18 - E.left, y1 = W.top + 18 - E.top; c.animate([{ transform: `translate(${x0}px,${y0}px) scale(.5)`, opacity: 1 }, { transform: `translate(${x0 + (i % 2 ? 1 : -1) * (20 + i * 5)}px,${y0 - 110 - i * 7}px) scale(1.5)`, opacity: 1, offset: .4 }, { transform: `translate(${x1}px,${y1}px) scale(.8)`, opacity: 1 }], { duration: 900, delay: i * 45, easing: 'ease-in-out', fill: 'both' }).onfinish = () => c.remove(); }
        const t1 = performance.now() + 500, cnt = n => { if (!ws.isConnected) return; const k = Math.max(0, Math.min(1, (n - t1) / 900)); ws.textContent = Math.round(g0 + FIN * k).toLocaleString('en-US'); if (k < 1) requestAnimationFrame(cnt); }; requestAnimationFrame(cnt);
        T(() => { a.classList.add('bye'); snd('fly'); iris(a, spot(0), BIG, 22, 850, fly); }, 1750); };
      if (z) $q('.cf-b2').onclick = ev => { ev.stopPropagation(); done(); };
    }
    """ + s[b:]

B = 'html:is(#gcA,#gcB,#gcC,#gcD,#gcE,#gcF,#gcG,#gcH,#gcI,#gcJ,#gcK,#gcM,#gcA1,#gcB1,html) body:is(#gcN,#gcO,#gcP,#gcQ,#gcR,#gcS,#gcT,#gcU,#gcV,#gcW,#gcX,#gcN1,body) '
css = ''.join(B + a + '{' + b + '}' for a, b in [
 ('#gbm.cf', 'padding:0;display:block;background:#FDF1E4'), ('#gbm.cf.out', 'opacity:0;transition:opacity .25s;pointer-events:none'),
 ('#gbm:is(.view,.in) .gb-g', 'width:min(100%,47vh)!important'), ('#gbm.view .gbm-b', 'position:relative;z-index:2;margin-top:12px'),
 ('#gbm.cf .cf-g', 'position:absolute;inset:0;display:flex;flex-direction:column;padding:max(16px,2.500vh) 0;box-sizing:border-box'), ('#gbm.cf .gb-r', 'position:relative'), ('#gbm.cf .gb-c.on', 'background:#FFFCF4!important;box-shadow:0 3px 9px rgba(60,40,10,.18)!important'), ('#gbm.cf .jn-w.gb p', 'display:none'), ('#gbm.cf .jn-w.gb h3', 'margin-bottom:12px!important'),
 ('#gbm.cf .cf-fr', 'position:absolute;z-index:3;box-sizing:border-box;border-radius:15px;border:4px solid #F0B52E;box-shadow:0 0 0 2px #FFE9A0,0 4px 14px rgba(200,140,10,.55);pointer-events:none'),
 ('#gbm.cf.dive :is(h3,.gb-day,.gb-r):not(.cf-c h3)', 'opacity:0!important;transition:opacity .25s'), ('#gbm.cf.dive .gb-g>svg', 'opacity:0;transition:opacity .45s .3s'), ('#gbm.cf.dive :is(.gbm-i,.jn-w.gb)', 'overflow:visible!important'), ('#gbm.cf .gb-n2', 'transform-box:fill-box;transform-origin:50% 72%'), ('#gbm.cf .gb-n2.hop', 'animation:gbH .7s cubic-bezier(.3,1.6,.5,1)'),
 ('#gbm.cf .cf-s', 'position:absolute;inset:0;z-index:5;overflow:hidden;background-size:cover;background-position:50% 35%;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:max(54px,8vh) 0 max(22px,3.500vh);box-sizing:border-box'), ('#gbm.cf .cf-z', 'display:none;z-index:6'), ('#gbm.cf .cf-z:not(.in)', 'pointer-events:none'), ('#gbm.cf .cf-ray', 'pointer-events:none'), ('#gbm.cf .cf-z.on', 'display:flex;animation:cfK 1.600s cubic-bezier(.2,.7,.3,1)'),
 ('#gbm.cf .cf-z>*', 'opacity:0'), ('#gbm.cf .cf-z.in>*', 'opacity:1;animation:cfP .6s cubic-bezier(.3,1.5,.5,1)'),
 ('#gbm.cf .cf-ray', 'position:absolute;left:50%;top:44%;width:170vmax;height:170vmax;margin:-85vmax 0 0 -85vmax;background:repeating-conic-gradient(rgba(255,255,255,.34) 0 9deg,rgba(255,255,255,0) 9deg 18deg);-webkit-mask-image:radial-gradient(circle,#000 8%,transparent 46%);mask-image:radial-gradient(circle,#000 8%,transparent 46%);animation:cfR 40s linear infinite'),
 ('#gbm.cf .cf-cf', 'position:absolute;inset:0;pointer-events:none;overflow:hidden'), ('#gbm.cf .cf-cf i', 'position:absolute;top:-20px;width:9px;height:15px;border-radius:3px;animation:cfF 4s linear infinite'),
 ('#gbm.cf .cf-rb', 'position:relative;z-index:2;width:100%;max-width:400px;filter:drop-shadow(0 6px 8px rgba(10,30,90,.3))'), ('#gbm.cf .cf-rb svg', 'display:block;width:100%;height:auto'), ('#gbm.cf .cf-a .cf-rb', 'animation:cfD .7s cubic-bezier(.3,1.4,.5,1)'),
 ('#gbm.cf .cf-ph', 'position:relative;z-index:2;width:min(230px,31vh);height:min(230px,31vh);animation:cfP .7s .2s cubic-bezier(.3,1.5,.5,1) backwards'), ('#gbm.cf .cf-ph.bump', 'animation:cfB .35s ease-out'), ('#gbm.cf .cf-ph>span', 'display:block;width:100%;height:100%;box-sizing:border-box;border:8px solid #fff;border-radius:18px;overflow:hidden;transform:rotate(-4deg);box-shadow:0 14px 30px rgba(10,30,80,.4)'), ('#gbm.cf .cf-ph img', 'display:block;width:100%;height:100%;object-fit:cover'),
 ('#gbm.cf .cf-ph>span>:not(img:first-child), #gbm.cf .cf-ph>:not(span:first-child,em)', 'display:none!important'), ('#gbm.cf .cf-ph>span::after, #gbm.cf .cf-ph>span::before', 'display:none!important'), ('#gbm.cf .cf-ph em', 'position:absolute;right:-34px;bottom:-26px;width:112px;height:112px;opacity:0;transform:rotate(14deg);filter:drop-shadow(0 6px 8px rgba(60,30,0,.4))'), ('#gbm.cf .cf-ph em.hit', 'opacity:1;animation:cfH .38s cubic-bezier(.5,0,.8,.4)'), ('#gbm.cf .cf-ph em svg', 'display:block;width:100%'),
 ('#gbm.cf .cf-c', 'position:relative;z-index:2;width:min(90%,362px);box-sizing:border-box;padding:20px 18px 20px;border-radius:26px;background:#FFFDF4;box-shadow:0 12px 30px rgba(10,30,80,.32);text-align:center'), ('#gbm.cf .cf-a .cf-c', 'animation:cfU .6s .3s cubic-bezier(.3,1.3,.5,1) backwards'), ('#gbm.cf .cf-c h3', 'margin:0;font:900 29px/1.1 Fraunces,Georgia,serif;font-variation-settings:"opsz" 9;color:#0F1B4D;letter-spacing:-.01em'), ('#gbm.cf .cf-c h3 .mr-nm', 'color:#8E2530;font-style:italic'), ('#gbm.cf .cf-c p', 'margin:7px 0 0;font:800 19px/1.25 "Nunito Sans",sans-serif;color:#2D4E86'), ('#gbm.cf .gbm-b', 'display:block;width:100%;margin:16px 0 0'),
 ('#gbm.cf .cf-w', 'position:absolute;z-index:4;right:14px;top:max(10px,1.500vh);display:flex;align-items:center;gap:6px;height:36px;padding:0 14px 0 7px;border-radius:99px;background:#17336F;color:#fff;font:900 18px/1 "Nunito Sans",sans-serif'), ('#gbm.cf :is(.cf-w,.cf-co) :is(svg,img,i)', 'width:24px;height:24px;flex:none'), ('#gbm.cf .cf-co', 'position:absolute;left:0;top:0;z-index:6;pointer-events:none'),
 ('#gbm.cf .cf-a.bye>*:not(.cf-ray)', 'opacity:0;transition:opacity .3s')])
css += '@keyframes cfR{to{transform:rotate(360deg)}}@keyframes cfF{to{transform:translate(var(--x),105vh) rotate(var(--r))}}@keyframes cfD{from{transform:translateY(-130%)}to{transform:none}}@keyframes cfP{0%{transform:scale(.3);opacity:0}60%{opacity:1}100%{transform:none}}@keyframes cfU{from{transform:translateY(120%)}to{transform:none}}@keyframes cfB{0%{transform:none}40%{transform:scale(.94) rotate(2deg)}100%{transform:none}}@keyframes cfH{from{transform:scale(3.4) rotate(-20deg);opacity:0}to{transform:rotate(14deg);opacity:1}}@keyframes cfK{from{background-size:auto 190%}to{background-size:auto 100%}}@media(prefers-reduced-motion:reduce){' + B + '#gbm.cf *{animation:none!important}' + B + '#gbm.cf .cf-cf{display:none}}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* cityflow css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('cityflow ok')
