"""Glow-up screen from the user's picture + the guard dog moment at 80 + plain "Improve" (Dec 27, 15:13-15:14). Runs last, after lostimprove.py.
usage: python3 glowbig.py in.html out.html
- Every glow-up: big before/after photo in a cream, gold-edged sheet, old score -> rosette in the level's colour, teal +points tag, one heading, coins line, button by cost, one link.
- Crossing 80: a paw shield stamps onto the photo, then drops into the line "Guard dog for life / No one can grab Milo". It shows on every route (it was only in a second pop before, and the lost-duel route skipped that pop).
- The second "is Diamond!" pop after "Use improved photo" is gone: the glow-up already says it.
- Photo Bank: the button always says "Improve" (the improve screen explains being short of coins). Tapping a shield there says what it does."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* glowbig */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
# Improve stays "Improve"
R("SKIP = '.im2, .cn,", "SKIP = '.pn, .pn-imp, .im2, .cn,")
R("'Diamond · can’t be raided' : 'Shield · blocks one raid'; b.innerHTML", "'Diamond · can’t be raided' : (map.sf && map.sf.has(img.getAttribute('src'))) ? 'Guard Dog for life · no one can grab this photo' : 'Shield · blocks one raid'; b.innerHTML")
R("const k = kindOf(p); if (k && p.src) map.set(p.src, k); });", "const k = kindOf(p); if (k && p.src) { map.set(p.src, k); if (p.s.total >= SAFE) (map.sf = map.sf || new Set()).add(p.src); } });")
# the glow-up
R("""<div class="gl im2 im3 im3r${IM3CTX ? ' im3ctx' : ''}" ${bg}>""", """<div class="gl im2 im3 im3r${IM3CTX ? ' im3ctx' : ''}" data-gu="${v0},${v1},${R.fresh ? 1 : 0}" data-gun="${nm}" ${bg}>""")
R("  const box = st.querySelector('#i3Cmp'), b = box.querySelector('img.b')", "  if (up) { window.__lvDone = window.__lvDone || {}; window.__lvDone[p.id] = t1 === 'Platinum' ? 'Elite' : t1; } /* glowbig: no second pop */\n  const box = st.querySelector('#i3Cmp'), b = box.querySelector('img.b')")
R("const HO = window.__phHold; if (HO) { r.classList.add('phh');", "const HO = window.__gu ? null : window.__phHold; if (HO) { r.classList.add('phh');")
R("""/\\d+\\s*$/.test(b.textContent.trim()) ? 'stg-gold' : 'stg-blue'));
  }""", """/\\d+\\s*$/.test(b.textContent.trim()) ? 'stg-gold' : 'stg-blue'));
    if (window.__gu) try { window.__gu(r, sheet, ph, card, foot); } catch (e) { console.error('gu', e); }
  }""")
js = r'''<script>/* glowbig */
(() => {
  const W = () => window.__wReel || {}, snd = (k, ...a) => { try { W()[k](...a); } catch (e) {} };
  const tier = v => v >= 90 ? 'e' : v >= 80 ? 'd' : v >= 70 ? 'g' : 's';
  // the rosette: ribbon tails, gold ring, a cut-stone face in the level's colour
  const FC = { s: ['#F4F6FA', '#D5DAE4', '#B9C0CE', '#E6EAF1'], g: ['#FFF1A8', '#FFD94F', '#F6BB24', '#FFE682'], d: ['#E9FAFF', '#A6E4FB', '#6CC8F2', '#C9F1FE'], e: ['#F4EAFF', '#D0B2FA', '#AB7DEB', '#E3D0FF'] };
  const face = t => { const c = FC[t], P = (r, a) => [60 + r * Math.cos(a), 60 + r * Math.sin(a)].map(x => x.toFixed(1)).join(' '), n = 8, S = Math.PI * 2 / n; let d = `<circle cx="60" cy="60" r="47" fill="${c[1]}"/>`;
    for (let i = 0; i < n; i++) { const a = i * S + .2; d += `<path d="M${P(47, a)}L${P(28, a + S / 2)}L${P(47, a + S)}Z" fill="${c[i % 2 ? 2 : 3]}"/><path d="M${P(28, a - S / 2)}L${P(47, a)}L${P(28, a + S / 2)}Z" fill="${c[i % 3 ? 1 : 0]}"/>`; }
    return d + `<circle cx="60" cy="60" r="29" fill="${c[0]}" opacity=".78"/>`; };
  const med = t => `<svg viewBox="0 0 120 148" aria-hidden="true"><defs><linearGradient id="guG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE27A"/><stop offset=".5" stop-color="#F2B52A"/><stop offset="1" stop-color="#C98410"/></linearGradient></defs><g stroke="#F2B52A" stroke-width="3" stroke-linejoin="round"><path d="M34 96 14 138 34 134 46 147 60 108Z" fill="#1450E6"/><path d="M86 96 106 138 86 134 74 147 60 108Z" fill="#0C3AC4"/></g><circle cx="60" cy="60" r="57" fill="url(#guG)"/><circle cx="60" cy="60" r="50" fill="#FFF3C4"/>${face(t)}</svg>`;
  const sp = c => `<svg class="gu-sp ${c}" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 0 12.4 7.6 20 10 12.4 12.4 10 20 7.6 12.4 0 10 7.6 7.6Z" fill="#FFC82E" stroke="#fff" stroke-width="1.2"/></svg>`;
  window.__gu = (r, sheet, ph, card, foot) => {
    const [a, b, fresh] = (r.dataset.gu || '').split(',').map(Number); if (!(b >= 0)) return; const nm = r.dataset.gun || 'this photo', calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
    r.dataset.ia = 1; r.classList.add('gux'); const dog = a < 80 && b >= 80, live = fresh && !calm;
    const h = card.querySelector('.im3-h'), pay = card.querySelector('.im3-pay'); let line = pay ? pay.textContent.trim() : ''; line = line.replace(/^Now earns (\d+ coins? per vote)$/, '$1');
    const head = h ? [...h.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim() : '';
    const tag = ph.querySelector('.stg-tag'); if (tag) tag.remove();
    const g = document.createElement('div'); g.className = 'gu';
    g.innerHTML = `<div class="gu-row"><span class="gu-old">${a}</span><svg class="gu-ar" viewBox="0 0 44 36" aria-hidden="true"><path d="M3 11h20V3l18 15-18 15v-8H3z" fill="#FFC52B" stroke="#D9920F" stroke-width="2.4" stroke-linejoin="round"/></svg><span class="gu-md t-${tier(b)}">${med(tier(live ? a : b))}<b>${live ? a : b}</b>${sp('a')}${sp('b')}${sp('c')}${sp('d')}</span><span class="gu-tag">+${b - a} point${b - a === 1 ? '' : 's'}</span></div>
      <h3 class="gu-h"><span>${head}</span></h3>
      <div class="gu-ls"><p class="gu-p">${/coin/.test(line) ? `<img src="${(window.__LVA || {}).coins || ''}" alt="">` : ''}<span>${line}</span></p>${dog ? `<p class="gu-p gu-dog"><i>${window.__shSvg('b')}</i><span>No one can grab <em>${nm}</em></span></p>` : ''}</div>`;
    card.classList.add('gu-c'); card.appendChild(g);
    const go = foot.querySelector('.im3-go em'); if (go && /^\s*\d+\s*$/.test(go.textContent)) go.insertAdjacentText('beforeend', ' coins');
    foot.querySelectorAll('.im3-go').forEach(x => window.__li.tone(x, x.querySelector('.im3-coin') ? 'gold' : 'blue')); const dv = ph.querySelector('.im3-dv b'); if (dv) dv.innerHTML = '<svg viewBox="0 0 30 18" aria-hidden="true"><path d="M10 2 3 9l7 7M20 2l7 7-7 7" fill="none" stroke="#0B1550" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    const lk = foot.querySelector('.im3-lk'); if (lk && /^Back to/.test(lk.textContent)) lk.insertAdjacentHTML('afterbegin', '<svg class="gu-ch" viewBox="0 0 12 20" aria-hidden="true"><path d="M10 2 2 10l8 8" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>');
    if (dog) r.classList.add('gu-has');
    const fit = () => { const f = (e, x, z0, z1) => { if (!e) return; let z = z0; e.style.setProperty('font-size', z + 'px', 'important'); while (e.offsetWidth > x && z > z1) { z -= 1; e.style.setProperty('font-size', z + 'px', 'important'); } }; const w = g.clientWidth; if (!w) return; f(g.querySelector('.gu-h span'), w - 8, 37, 24); g.querySelectorAll('.gu-p').forEach(p => f(p.querySelector('span'), w - 66, dog ? 21 : 23, 15)); };
    const M = g.querySelector('.gu-md'), n = M.querySelector('b'), T = g.querySelector('.gu-tag'), O = g.querySelector('.gu-old'), A = g.querySelector('.gu-ar'), D = g.querySelector('.gu-dog');
    if (live) r.classList.add('gu-w');
    const start = () => { if (!r.isConnected) return; fit();
      // the photo grows out of the one on the improve screen
      const HO = window.__phHold, q = ph.getBoundingClientRect(); if (HO && live && q.width) ph.animate([{ transform: `translate(${HO.l + HO.w / 2 - q.left - q.width / 2}px,${HO.t + HO.h / 2 - q.top - q.height / 2}px) scale(${HO.w / q.width},${HO.h / q.height})` }, { transform: 'none' }], { duration: 480, easing: 'cubic-bezier(.25,1.2,.4,1)' });
      if (!live) return;
      const at = (t, f) => setTimeout(() => { if (r.isConnected) f(); }, t);
      at(480, () => { r.classList.add('gu-1'); snd('rise'); });
      at(900, () => { const t0 = performance.now(), L = 1000; let cur = tier(a); const step = x => { const k = Math.min(1, (x - t0) / L), v = Math.round(a + (b - a) * (1 - Math.pow(1 - k, 3))); n.textContent = v; if (tier(v) !== cur) { cur = tier(v); M.querySelector('svg').outerHTML = med(cur); M.classList.add('fl'); } if (k < 1) requestAnimationFrame(step); else { M.classList.add('bp'); r.classList.add('gu-2'); snd(tier(a) !== tier(b) ? 'win' : 'shine'); try { navigator.vibrate && navigator.vibrate(18); } catch (e) {} } }; requestAnimationFrame(step); });
      if (dog) at(2700, () => { // the shield stamps on the photo, then drops into its line
        const p = ph.getBoundingClientRect(), i = D.querySelector('i'), S = document.createElement('i'); S.className = 'gu-sh'; S.innerHTML = window.__shSvg('b'); r.appendChild(S);
        const rr = r.getBoundingClientRect(), sz = Math.min(150, p.height * .56); S.style.cssText = `width:${sz}px;height:${sz * 1.15}px;left:${p.left - rr.left + p.width / 2 - sz / 2}px;top:${p.top - rr.top + r.scrollTop + p.height * .44 - sz * .575}px`;
        S.animate([{ transform: 'scale(2.6) rotate(-14deg)', opacity: 0 }, { transform: 'scale(.9)', opacity: 1, offset: .55 }, { transform: 'scale(1.08)', offset: .78 }, { transform: 'none', opacity: 1 }], { duration: 420, easing: 'cubic-bezier(.4,0,.6,1)', fill: 'both' });
        at(230, () => { snd('land', 1); ph.animate([{ transform: 'none' }, { transform: 'translate(-4px,3px) scale(.985)' }, { transform: 'translate(3px,-2px)' }, { transform: 'none' }], { duration: 260 }); try { navigator.vibrate && navigator.vibrate([20, 30, 20]); } catch (e) {} });
        at(1500, () => { const s0 = S.getBoundingClientRect(), d = i.getBoundingClientRect(); snd('fly'); S.animate([{ transform: 'none' }, { transform: `translate(${d.left + d.width / 2 - s0.left - s0.width / 2}px,${d.top + d.height / 2 - s0.top - s0.height / 2}px) scale(${d.width / s0.width})` }], { duration: 480, easing: 'cubic-bezier(.5,0,.3,1)', fill: 'forwards' }).onfinish = () => { S.remove(); r.classList.add('gu-3'); snd('pop'); }; }); }); };
    // (it is moved into its host right after this, so measure on the next frame)
    requestAnimationFrame(() => requestAnimationFrame(start)); setTimeout(fit, 700); };
  // Photo Bank: tap the shield to see what it does
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('.pn .shb'); if (!b) return; e.preventDefault(); e.stopImmediatePropagation(); const life = /for life/i.test(b.title), old = document.querySelector('.gu-tip'); if (old) old.remove();
    const t = document.createElement('div'); t.className = 'gu-tip'; t.innerHTML = `<i>${window.__shSvg('b')}</i><p><b>${life ? 'Guard Dog for life' : 'Guard Dog'}</b>${life ? 'This photo reached 80, so no one can grab it.' : 'Blocks the next grab.'}</p>`; document.body.appendChild(t);
    const q = b.getBoundingClientRect(), w = Math.min(280, innerWidth - 24); t.style.width = w + 'px'; const l = Math.max(12, Math.min(innerWidth - w - 12, q.left + q.width / 2 - w / 2)); t.style.left = l + 'px'; const up = q.top - t.offsetHeight - 10; t.style.top = (up > 60 ? up : q.bottom + 10) + 'px';
    const off = () => { t.remove(); removeEventListener('pointerdown', off, true); }; setTimeout(() => addEventListener('pointerdown', off, true), 50); setTimeout(off, 4500); snd('pop'); }, true);
})();
</script>'''
css = r'''
@ .im3r.gux{padding:58px 8px 12px!important;justify-content:flex-start!important;overflow:hidden!important;height:100%!important;min-height:0!important}
@ .gux .stg-sheet{flex:1 1 auto!important;min-height:0!important;max-height:690px!important;max-width:430px!important;display:flex!important;flex-direction:column!important;padding:42px 14px 12px!important;margin:0 auto!important;border:2.5px solid #F2B52A!important;border-radius:26px!important;background:radial-gradient(circle at 50% 20%,#FFF9E6,#FCEFD6 70%)!important;box-shadow:0 8px 22px rgba(5,20,90,.4)!important}
@ .gux .im3-dv b svg{width:23px;height:14px;display:block}
@ .gux .stg-ph{order:0;flex:1 1 0!important;min-height:120px!important;width:100%!important;max-width:none!important;height:auto!important;margin:0!important;padding:0!important;position:relative!important;transform:none;animation:none!important;z-index:1}
@ .gux .stg-ph>.stg-bu,@ .gux .stg-ph>.stg-glow,@ .gux .im3-hold,@ .gux .stg-rib .stg-bu{display:none!important}
@ .gux .im3-cmp.im3-cmp.im3-cmp{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;max-width:none!important;max-height:none!important;aspect-ratio:auto!important;margin:0!important;border:4px solid #fff!important;border-radius:26px!important;box-sizing:border-box!important;box-shadow:0 5px 14px rgba(90,60,10,.28)!important;animation:none!important;transform:none!important}
@ .gux .im3-cmp.im3-cmp.im3-cmp>img{width:100%!important;height:100%!important;object-fit:cover!important;object-position:50% 42%!important}
@ .gux .im3-cmp .im3-lb{top:14px!important;font:900 17px/1 "Nunito Sans",sans-serif!important;padding:8px 14px!important;border-radius:99px!important;height:auto!important} @ .gux .im3-cmp .im3-lb.l{left:14px!important;background:#fff!important;color:#0B1550!important} @ .gux .im3-cmp .im3-lb.r{right:14px!important;background:#0C2FA0!important;color:#fff!important}
@ .gux .im3-card.gu-c{zoom:1!important;flex:0 0 auto!important;background:none!important;border:0!important;box-shadow:none!important;padding:0!important;margin:-46px 0 0!important;position:relative!important;z-index:2;width:100%!important;overflow:visible!important} @ .gux .gu-c>*:not(.gu):not(.rv-cf){display:none!important}
@ .gu-row{display:flex;align-items:flex-start;justify-content:center;position:relative;height:112px;pointer-events:none}
@ .gu-md{position:relative;width:92px;height:113px;flex:none;display:block} @ .gu-md>svg:first-child{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 3px 4px rgba(60,40,0,.28))} @ .gu-md b{position:absolute;left:0;right:0;top:0;height:92px;display:grid;place-items:center;font:900 39px/1 Fraunces,Georgia,serif;color:#0B1550;letter-spacing:-.02em}
@ .gu-old{position:absolute;right:calc(50% + 86px);top:27px;width:66px;height:44px;border-radius:50%;display:grid;place-items:center;font:900 26px/1 Fraunces,Georgia,serif;color:#0B1550;background:linear-gradient(#F3F5F9,#C6CCD8);border:3px solid #E9AE2B;box-shadow:0 3px 5px rgba(60,40,0,.25);box-sizing:border-box}
@ .gu-ar{position:absolute;right:calc(50% + 47px);top:33px;width:37px;height:32px}
@ .gu-tag{position:absolute;left:calc(50% + 53px);top:26px;white-space:nowrap;padding:9px 11px;border-radius:11px;background:linear-gradient(#22B0A2,#0B8478);border:2.5px solid #fff;box-shadow:0 4px 7px rgba(20,60,60,.3);color:#fff;font:900 19px/1 Fraunces,Georgia,serif;transform:rotate(-7deg)}
@ .gu-sp{position:absolute;width:19px;height:19px} @ .gu-sp.a{left:-15px;top:-6px} @ .gu-sp.b{right:-14px;top:-8px;width:22px;height:22px} @ .gu-sp.c{left:-17px;bottom:12px;width:22px;height:22px} @ .gu-sp.d{right:-15px;bottom:14px}
@ .gu-h{margin:2px 0 0!important;text-align:center;line-height:1!important;white-space:nowrap;height:42px;display:flex;align-items:center;justify-content:center} @ .gu-h span{font:900 37px/1.05 Fraunces,Georgia,serif;color:#0B1550;letter-spacing:-.015em;display:inline-block}
@ .gu-ls{display:flex;flex-direction:column;align-items:center} @ .gu-ls:has(.gu-dog){align-items:flex-start;width:max-content;max-width:100%;margin:0 auto}
@ .gu-p{margin:3px 0 0!important;display:flex;align-items:center;justify-content:center;gap:11px;min-height:44px} @ .gu-p img{width:54px;height:auto;flex:none} @ .gu-p span{font:900 23px/1.15 "Nunito Sans",sans-serif;color:#123AC8;white-space:nowrap}
@ .gu-dog{margin-top:0!important;min-height:42px} @ .gu-dog i{width:54px;display:grid;place-items:center;flex:none} @ .gu-dog i svg{width:35px;height:40px;display:block} @ .gu-dog em{font:italic 900 1.06em/1 Fraunces,Georgia,serif;color:#8E2530}
@ .gux .im3-foot{flex:0 0 auto!important;margin:9px 0 0!important;padding:0!important;display:flex!important;flex-direction:column!important;align-items:stretch!important;gap:0!important} @ .gux .im3-foot .im3-lk{margin:13px auto 0!important;padding:4px 10px!important;height:auto!important;font-size:18px!important} @ .gu-ch{width:9px;height:15px;margin-right:9px;vertical-align:-1px;display:inline-block}
@ .gu-w .gu-tag,@ .gu-w .gu-old,@ .gu-w .gu-ar,@ .gu-w .gu-sp,@ .gu-w .gu-h,@ .gu-w .gu-p{opacity:0} @ .gu-w .gu-md{transform:scale(0)}
@ .gu-w.gu-1 .gu-md{transform:none;transition:transform .45s cubic-bezier(.3,1.7,.5,1)} @ .gu-w.gu-1 .gu-old,@ .gu-w.gu-1 .gu-ar{opacity:1;transition:opacity .3s .1s}
@ .gu-w.gu-2 .gu-tag{opacity:1;animation:guTag .45s cubic-bezier(.3,1.6,.5,1)} @ .gu-w.gu-2 .gu-sp{opacity:1;animation:guTw 1.6s ease-in-out infinite} @ .gu-sp.b,@ .gu-sp.c{animation-delay:.5s!important}
@ .gu-w.gu-2 .gu-h{opacity:1;animation:guUp .4s .1s both} @ .gu-w.gu-2 .gu-p:not(.gu-dog){opacity:1;animation:guUp .4s .3s both} @ .gu-w.gu-3 .gu-dog{opacity:1;animation:guPop .4s cubic-bezier(.3,1.6,.5,1)}
@ .gu-md.bp{animation:guBp .5s cubic-bezier(.3,1.7,.5,1)} @ .gu-md.fl::after{content:'';position:absolute;left:-14px;right:-14px;top:-14px;height:120px;border-radius:50%;background:radial-gradient(circle,#fff,rgba(190,235,255,.8) 45%,transparent 70%);animation:guFl .8s ease-out forwards}
@ .gu-sh{position:absolute;z-index:6;pointer-events:none;display:block} @ .gu-sh svg{width:100%;height:100%;display:block}
@ .gu-tip{position:fixed;z-index:2147483000;box-sizing:border-box;display:flex;gap:11px;align-items:center;padding:11px 14px;border-radius:16px;background:#FFF8E8;border:2.5px solid #F2B52A;box-shadow:0 8px 24px rgba(10,25,80,.35);animation:guPop .3s cubic-bezier(.3,1.5,.5,1)} @ .gu-tip i{width:36px;flex:none} @ .gu-tip svg{width:36px;height:41px;display:block} @ .gu-tip p{margin:0;font:700 15.5px/1.25 "Nunito Sans",sans-serif;color:#0B1550} @ .gu-tip b{display:block;font:900 18px/1.2 Fraunces,Georgia,serif}
@ .pn .shb{pointer-events:auto!important;cursor:pointer} @ .pn .shb::after{content:'';position:absolute;inset:-9px}
@ .pn .pn-imp{white-space:nowrap!important}
%k guTag{0%{transform:rotate(-7deg) scale(.2);opacity:0}100%{transform:rotate(-7deg)}} %k guTw{50%{transform:scale(.55) rotate(20deg);opacity:.55}} %k guUp{0%{transform:translateY(9px);opacity:0}} %k guPop{0%{transform:scale(.7);opacity:0}} %k guBp{40%{transform:scale(1.22)}} %k guFl{0%{opacity:0;transform:scale(.4)}30%{opacity:1}100%{opacity:0;transform:scale(1.5)}}
%m (max-height:740px){@ .gu-row{height:104px} @ .gu-p{min-height:38px} @ .gu-dog{min-height:37px} @ .gu-h{height:38px} @ .gux .im3-foot .im3-lk{margin-top:9px!important}}
'''
P = 'html:is(#guA1,#guB1,#guC1,#guD1,#guI1,#guJ1,#guM1,#guO1,#guQ1,#guS1,#guU1,html) body:is(#guE1,#guF1,#guG1,#guH1,#guK1,#guL1,#guN1,#guR1,#guT1,#guV1,body) '
css = css.replace('@ .', P + '.').replace('@ #', P + '#').replace('%k', '@keyframes').replace('%m', '@media')
i = s.rfind('</body>'); s = s[:i] + '<style>/* glowbig css */' + css + '</style>\n' + js + '\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('glowbig ok')
