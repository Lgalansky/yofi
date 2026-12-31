"""Winning your photo back flies it home (Jan 1, 09:41, Larry sent four pictures of the moment he wants: the photo leaves Sophie on a gold trail, crosses to You, and lands on a "Back in your gallery!" card). Runs after duelfirst.py, last.
usage: python3 wonback.py in.html out.html
- Win back only. The scores land as before ("You won it back!"), then after about a second the moment plays. Tap to skip to the card.
- "Back to voting" goes to Vote. X closes it and leaves the scores, with "Back to rivals", underneath.
- Sound (Larry, 09:47: "Make sure you have sound effects"): pops for the two faces, a whoosh as the photo leaves, another as it crosses, a landing, then the duel win fanfare and confetti with the card, and a pop on the button. The voting win sound is never used. All follow the speaker button.
- Everything is drawn in code (shadow root, so no app style leaks in). Reduced motion: straight to the card. The photo is already home and saved when the scores land, so leaving early loses nothing."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* wonback */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("else window.__snd('miss'); /* grabwin */ if (won && !back)", "else window.__snd('miss'); if (won && back) setTimeout(() => { if (RV.fx && RV.fx.t === t && $('#panes').dataset.at === 'studio') window.__wonBack(t, rvName(t.h), () => go('judge')); }, 1300); /* grabwin */ if (won && !back)")
js = r'''<script>/* wonback */ (() => {
  const SPK = 'M12 0c.8 8.6 3.4 11.2 12 12-8.600.8-11.2 3.4-12 12-.8-8.600-3.4-11.2-12-12C8.600 11.2 11.2 8.600 12 0z', spk = (x, y, z, d) => `<svg class="sp" style="left:${x}px;top:${y}px;width:${z}px;height:${z}px;animation-delay:${d}s" viewBox="0 0 24 24" aria-hidden="true"><path d="${SPK}" fill="#FFFDF0" stroke="#FFC21C" stroke-width="1.1" stroke-linejoin="round"/></svg>`;
  const G = '<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF0A0"/><stop offset=".5" stop-color="#FFC92B"/><stop offset="1" stop-color="#E08F0C"/></linearGradient>';
  const CROWN = `<svg class="cr" viewBox="0 0 100 78" aria-hidden="true"><defs>${G}</defs><path d="M12 62 5 22l24 17L50 8l21 31 24-17-7 40z" fill="url(#g)" stroke="#A9650A" stroke-width="3" stroke-linejoin="round"/><path d="M12 60q38-9 76 0l-2 13q-36-8-72 0z" fill="url(#g)" stroke="#A9650A" stroke-width="3" stroke-linejoin="round"/><g stroke="#A9650A" stroke-width="2.5" fill="#FFD84A"><circle cx="5" cy="20" r="5"/><circle cx="50" cy="8" r="6"/><circle cx="95" cy="20" r="5"/></g><circle cx="50" cy="46" r="6.5" fill="#E3283A"/><circle cx="29" cy="65" r="3.6" fill="#E3283A"/><circle cx="50" cy="63" r="3.6" fill="#2F6BE6"/><circle cx="71" cy="65" r="3.6" fill="#E3283A"/></svg>`;
  const CSS = `:host{position:absolute;inset:0;z-index:99990;display:block;overflow:hidden;-webkit-tap-highlight-color:transparent}*{box-sizing:border-box;margin:0}
  .bg{position:absolute;inset:0;background:radial-gradient(90% 60% at 50% 42%,rgba(40,84,170,.86),rgba(14,28,84,.95));backdrop-filter:blur(9px);-webkit-backdrop-filter:blur(9px);animation:fd .3s backwards}.bg2{position:absolute;inset:0;background:rgba(9,16,48,.58);opacity:0;transition:opacity .4s}.open .bg2{opacity:1}
  .bg{transition:opacity .4s .3s}.open .bg{opacity:0}
  .st i{position:absolute;width:3px;height:3px;border-radius:50%;background:#FFE9A6;box-shadow:0 0 6px 1px rgba(255,214,110,.8);animation:tw 1.8s infinite alternate}.st{transition:opacity .4s}.open .st{opacity:0}
  canvas{position:absolute;inset:0;width:100%;height:100%}
  .sg{position:absolute;left:50%;top:50%;width:368px;height:678px;margin:-339px 0 0 -184px;transform:scale(var(--k,1))}
  .cd{position:absolute;inset:0;border-radius:44px;border:7px solid #F0B428;background:radial-gradient(62% 40% at 50% 41%,#FFD860 0,#FFEBB0 48%,rgba(255,240,196,0) 76%),#FCEFD9;box-shadow:inset 0 0 0 2px #B97A10,0 0 0 2px #B97A10,0 18px 40px rgba(5,10,40,.45);opacity:0;transform:scale(.72);overflow:hidden}
  .cd:before{content:"";position:absolute;left:50%;top:41%;width:760px;height:760px;margin:-380px 0 0 -380px;background:repeating-conic-gradient(rgba(255,196,50,.5) 0 5deg,rgba(255,205,70,0) 5deg 15deg);-webkit-mask:radial-gradient(closest-side,#000 18%,transparent 56%);mask:radial-gradient(closest-side,#000 18%,transparent 56%);animation:sp 40s linear infinite}
  .open .cd{opacity:1;transform:none;transition:opacity .22s,transform .5s cubic-bezier(.2,1.35,.4,1)}
  h2{position:absolute;left:16px;right:16px;top:24px;text-align:center;font:900 47px/48px Fraunces,Georgia,serif;letter-spacing:-.02em;color:#0E1550;-webkit-text-stroke:7px #fff;paint-order:stroke fill;filter:drop-shadow(0 2px 2px rgba(80,60,20,.25));opacity:0;transform:translateY(14px)}.open h2{opacity:1;transform:none;transition:.35s .22s}
  .ph{position:absolute;left:66px;top:140px;width:236px;height:268px;transform:rotate(-7deg)}
  .fr{position:absolute;left:0;top:0;width:236px;height:236px;padding:9px;border-radius:26px;background:linear-gradient(135deg,#FFF3B8,#FFC928 32%,#D98D0C 52%,#FFE58A 70%,#E79A0E);box-shadow:inset 0 0 0 1.5px #A9650A,0 10px 20px rgba(60,40,0,.35)}.fr img{display:block;width:100%;height:100%;object-fit:cover;border-radius:18px;border:4px solid #fff;background:#fff}
  .rb{position:absolute;left:-26px;top:182px;width:288px;height:84px;overflow:visible;filter:drop-shadow(0 5px 5px rgba(20,20,60,.3))}.rb text{font-family:Fraunces,Georgia,serif;font-weight:900;fill:#fff}
  .p{position:absolute;top:436px;width:112px;text-align:center}.p.me{left:28px}.p.th{left:228px}.fc{position:relative;display:block;width:88px;height:88px;margin:0 auto;border-radius:50%;padding:5px;box-shadow:0 5px 10px rgba(20,20,60,.3);animation:pp .4s .12s cubic-bezier(.2,1.5,.4,1) both}.me .fc{background:linear-gradient(#FFE27A,#E79A0E)}.th .fc{background:linear-gradient(#A03BE0,#6418B0);animation-delay:.2s}
  .fc>span{display:flex;align-items:center;justify-content:center;width:100%;height:100%;border-radius:50%;overflow:hidden;background:linear-gradient(#2C5FD6,#122A86);color:#fff;font:900 46px/1 Fraunces,Georgia,serif}.th .fc>span{background:#fff;border:4px solid #fff}.fc img{display:block;width:100%;height:100%;object-fit:cover;border-radius:50%}
  .cr{position:absolute;left:-16px;top:-27px;width:58px;height:46px;transform:rotate(-19deg);filter:drop-shadow(0 2px 2px rgba(60,40,0,.4));animation:dr .4s .4s cubic-bezier(.2,1.5,.4,1) both}
  .p b{display:block;margin-top:7px;font:900 25px/1.1 Fraunces,Georgia,serif;color:#fff;-webkit-text-stroke:5px #101B52;paint-order:stroke fill;white-space:nowrap}.open .p b{color:#0E1550;-webkit-text-stroke:0 transparent;transition:color .3s}
  .ar{position:absolute;left:132px;top:446px;width:104px;height:66px;overflow:visible;opacity:0;clip-path:inset(-20px -10px -20px 100%)}.open .ar{opacity:1;clip-path:inset(-20px -10px -20px -10px);transition:clip-path .5s .55s ease-out,opacity .1s .55s}
  button{font-family:Fraunces,Georgia,serif;cursor:pointer;border:0}
  .go{position:absolute;left:26px;right:26px;bottom:26px;height:68px;border-radius:34px;font-weight:900;font-size:30px;color:#0E1550;background:linear-gradient(rgba(255,255,255,.62),rgba(255,255,255,.18)) 50% 6px/88% 17px no-repeat,linear-gradient(#FFE16A,#FFC21C 60%,#F8AE0A);box-shadow:inset 0 0 0 2.5px #D28A0C,0 6px 0 #C67F0A,0 11px 16px rgba(80,50,0,.3);opacity:0;transform:translateY(16px) scale(.94);pointer-events:none}.done .go{opacity:1;transform:none;pointer-events:auto;transition:.35s cubic-bezier(.2,1.4,.4,1)}.done .go:active{transform:translateY(4px)}
  .x{position:absolute;right:-1px;top:-7px;width:44px;height:44px;border-radius:50%;background:#fff;color:#14213D;font:900 19px/1 "Nunito Sans",sans-serif;box-shadow:0 4px 10px rgba(10,16,48,.4);opacity:0;pointer-events:none}.done .x{opacity:1;pointer-events:auto;transition:opacity .3s}
  .go:focus-visible,.x:focus-visible{outline:3px solid #1E55D8;outline-offset:3px}
  .sp{position:absolute;opacity:0;filter:drop-shadow(0 0 7px #FFB800)}.open .sp{animation:sk 1.7s infinite}
  .cf{position:absolute;left:184px;top:270px;width:12px;height:6px;border-radius:1px}
  @keyframes fd{from{opacity:0}}@keyframes tw{to{opacity:.2;transform:scale(.5)}}@keyframes sp{to{transform:rotate(360deg)}}@keyframes pp{from{opacity:0;transform:scale(.3)}}@keyframes dr{from{opacity:0;transform:translateY(-26px) rotate(-40deg)}}@keyframes sk{0%,100%{opacity:0;transform:scale(.3) rotate(0)}45%{opacity:1;transform:scale(1) rotate(20deg)}}
  @media (prefers-reduced-motion:reduce){*,.cd:before,.open .sp{animation:none!important;transition:none!important}.open .sp{opacity:1}}`;
  const esc = x => String(x).replace(/[&<>"]/g, c => `&#${c.charCodeAt(0)};`);
  window.__wonBack = (t, who, vote) => { const sh = document.getElementById('shell'); if (!sh || document.getElementById('wbk')) return;
    const q = x => document.querySelector('#studio .gv-p.' + x), me = q('me .gv-me'), mi = me && me.querySelector('img'), ti = q('them .gv-fc img'), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const nm = String(t.nm || 'Your photo'), short = nm.length > 20 ? 'Your photo' : nm, fs = short.length <= 7 ? 36 : short.length <= 10 ? 31 : short.length <= 14 ? 24 : 18;
    const h = document.createElement('div'); h.id = 'wbk'; const R = h.attachShadow({ mode: 'open' });
    R.innerHTML = `<style>${CSS}</style><div class="w" role="dialog" aria-modal="true" aria-label="Back in your gallery"><div class="bg"></div><div class="bg2"></div><div class="st" aria-hidden="true">${[...Array(26)].map((_, i) => `<i style="left:${(i * 37 + 9) % 100}%;top:${(i * 61 + 5) % 100}%;animation-delay:${-(i % 9) * .3}s"></i>`).join('')}</div>
      <div class="sg"><div class="cd"></div><h2>Back in your gallery!</h2>
      <div class="p me"><span class="fc"><span>${mi ? `<img src="${mi.src}" alt="">` : esc(me ? me.textContent.trim().slice(0, 1) : 'Y')}</span>${CROWN}</span><b>You</b></div><div class="p th"><span class="fc"><span>${ti ? `<img src="${ti.src}" alt="">` : esc(who.slice(0, 1))}</span></span><b>${esc(who)}</b></div>
      <svg class="ar" viewBox="0 0 104 66" aria-hidden="true"><defs>${G}</defs><path d="M2 30 34 4v14c30-3 54 8 68 36C84 42 60 38 34 42v14z" fill="url(#g)" stroke="#B97A10" stroke-width="2.5" stroke-linejoin="round"/><path d="M12 29 30 14v9c24-2 42 4 56 17" fill="none" stroke="#FFF8D0" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity=".85"/></svg></div>
      <canvas aria-hidden="true"></canvas><div class="sg fg"><div class="ph"><span class="fr"><img src="${t.src}" alt="${esc(nm)}"></span><svg class="rb" viewBox="0 0 288 84" aria-hidden="true"><defs><linearGradient id="b" x1="0" x2="1"><stop offset="0" stop-color="#0A1F86"/><stop offset=".5" stop-color="#1D46D2"/><stop offset="1" stop-color="#0A1F86"/></linearGradient><path id="a" d="M40 55Q144 35 248 55"/></defs><g stroke="#E3A21A" stroke-width="3.5" stroke-linejoin="round"><path d="M44 34 4 30l14 21L4 74q32-6 56 6z" fill="#0A1C78"/><path d="m244 34 40-4-14 21 14 23q-32-6-56 6z" fill="#0A1C78"/><path d="M36 22q108-22 216 0v44q-108-20-216 0z" fill="url(#b)"/><path d="M36 66q2 14 24 14V62M252 66q-2 14-24 14V62" fill="#07155C"/></g><text font-size="${fs}" text-anchor="middle"><textPath href="#a" startOffset="50%">${esc(short)}</textPath></text></svg></div>
      ${spk(62, 132, 44, 0)}${spk(286, 234, 40, .5)}${spk(48, 330, 30, .9)}${spk(206, 434, 26, .3)}${spk(158, 500, 24, .8)}
      <button class="go" type="button">Back to voting</button><button class="x" type="button" aria-label="Close">✕</button></div></div>`;
    sh.appendChild(h); const w = R.querySelector('.w'), ph = R.querySelector('.ph'), fg = R.querySelector('.fg'), cv = R.querySelector('canvas'), T = []; let raf = 0, opened = 0;
    const size = () => { const b = sh.getBoundingClientRect(), k = Math.min(1.12, (b.width - 14) / 370, (b.height - 26) / 690); w.style.setProperty('--k', k); const d = Math.min(2, devicePixelRatio || 1); cv.width = b.width * d; cv.height = b.height * d; cv._d = d; }; size(); addEventListener('resize', size);
    const end = f => { cancelAnimationFrame(raf); T.concat(SN).forEach(clearTimeout); removeEventListener('resize', size); h.remove(); if (f) f(); };
    const snd = (...a) => { try { window.__snd(...a); } catch (e) {} }, SN = [], cue = (ms, ...a) => SN.push(setTimeout(() => snd(...a), ms));
    const done = () => w.classList.add('done');
    const open = () => { if (opened) return; opened = 1; SN.forEach(clearTimeout); w.classList.add('open'); snd('fan'); snd('rustle');
      if (!calm) for (let i = 0; i < 34; i++) { const c = document.createElement('i'), a = Math.random() * 6.283, r = 120 + Math.random() * 120; c.className = 'cf'; c.style.background = ['#2F6BE6', '#FFC93C', '#fff', '#8FB4FF', '#FFE58A'][i % 5]; fg.insertBefore(c, ph); c.animate([{ transform: 'rotate(0)', opacity: 1 }, { transform: `translate(${Math.cos(a) * r}px,${Math.sin(a) * r}px) rotate(${a * 200}deg)`, opacity: 1, offset: .5, easing: 'ease-in' }, { transform: `translate(${Math.cos(a) * r * 1.1}px,${Math.sin(a) * r + 150}px) rotate(${a * 400}deg)`, opacity: 0 }], { duration: 1700 + Math.random() * 900, easing: 'cubic-bezier(.1,.8,.3,1)', fill: 'forwards' }).onfinish = () => c.remove(); }
      T.push(setTimeout(done, calm ? 0 : 750)); };
    R.querySelector('.go').onclick = e => { e.stopPropagation(); snd('pop'); end(() => { const b = document.querySelector('#studio .rv-res [data-vote]'); if (b) b.click(); else vote(); }); };
    R.querySelector('.x').onclick = e => { e.stopPropagation(); end(); };
    if (calm) { open(); return; }
    // the flight: out of the rival, across, over you, then onto the card
    const F = (x, y, z, r, o, e) => ({ transform: `translate(${x}px,${y}px) rotate(${r}deg) scale(${z})`, offset: o, easing: e || 'ease-in-out' }), D = 2700, an = ph.animate([F(100, 206, .06, 14, 0, 'cubic-bezier(.2,.8,.3,1)'), F(92, 40, .64, 3, .28), F(88, 32, .66, 1, .34, 'cubic-bezier(.45,0,.35,1)'), F(-74, 26, .68, -11, .62, 'cubic-bezier(.3,0,.3,1)'), F(-78, 44, .66, -10, .72), F(0, 0, 1, -7, 1)], { duration: D, delay: 420, fill: 'both' });
    // sound: two pops for the faces, a whoosh out, a whoosh across, a soft landing over you, then the fanfare with the card
    cue(130, 'pop'); cue(240, 'pop'); cue(420, 'fly'); cue(420 + D * .37, 'fly'); cue(420 + D * .61, 'land', 1); T.push(setTimeout(open, 420 + D * .76));
    w.onclick = () => { if (!opened) { an.finish(); open(); } };
    // the gold trail
    const c = cv.getContext('2d'), P = []; let L = null, t0 = performance.now(); const TR = [];
    const tick = n => { const d = cv._d, b = sh.getBoundingClientRect(), z = b.width / (sh.offsetWidth || b.width), r = ph.getBoundingClientRect(), x = (r.left + r.width / 2 - b.left) / z, y = (r.top + r.height * .55 - b.top) / z; c.setTransform(d, 0, 0, d, 0, 0); c.clearRect(0, 0, cv.width, cv.height);
      const age = n - t0; if (age > 430 && age < 420 + D * .74) { if (!L || Math.hypot(x - L[0], y - L[1]) > 1.5) { TR.push([x, y, n]); L = [x, y]; for (let i = 0; i < 2; i++) P.push({ x: x + (Math.random() - .5) * 46, y: y + (Math.random() - .5) * 46, vx: (Math.random() - .5) * .5, vy: .25 + Math.random() * .6, r: 1 + Math.random() * 2.6, t: n, l: 600 + Math.random() * 700 }); } }
      while (TR.length && n - TR[0][2] > 900) TR.shift(); c.lineCap = 'round'; c.globalCompositeOperation = 'lighter';
      for (let i = 1; i < TR.length; i++) { const a = 1 - (n - TR[i][2]) / 900; c.strokeStyle = `rgba(255,196,60,${a * .5})`; c.lineWidth = 2 + 30 * a; c.beginPath(); c.moveTo(TR[i - 1][0], TR[i - 1][1]); c.lineTo(TR[i][0], TR[i][1]); c.stroke(); c.strokeStyle = `rgba(255,244,190,${a * .8})`; c.lineWidth = 1 + 5 * a; c.stroke(); }
      for (let i = P.length - 1; i >= 0; i--) { const p = P[i], a = 1 - (n - p.t) / p.l; if (a <= 0) { P.splice(i, 1); continue; } p.x += p.vx; p.y += p.vy; c.fillStyle = `rgba(255,222,120,${a})`; c.beginPath(); c.arc(p.x, p.y, p.r, 0, 6.3); c.fill(); }
      if (age < 420 + D || P.length) raf = requestAnimationFrame(tick); else c.clearRect(0, 0, cv.width, cv.height); };
    raf = requestAnimationFrame(tick); };
})();</script>'''
i = s.rfind('</body>'); s = s[:i] + js + '\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('wonback ok')
