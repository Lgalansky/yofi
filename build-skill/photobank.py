# Skill preview: Photo Bank as a 3-hour jar (Dec 17, user request).
#  - Votes on your photo pay 5 coins per level: Silver 5, Gold 10, Diamond 15, Elite 20 (was 1/2/3/4).
#  - The jar is timed: it fills for 3 hours after you collect, then stops. No coin cap or coin prediction;
#    "Full in" is just the clock.
#  - Vote bar: "<Milo> earned you N coins" / "N coins per vote"; while filling a jar fills on the right with
#    "Full in 1h 20m" (no Collect, no +N on the Vote tab). When full, Collect takes the jar's place with
#    "Jar full" under it.
#  - Tapping the bar opens the Photo Bank drop-down; its top is now the same jar ("Full in 45m", "17 coins so far").
#  - Jar-full pop: Collect is the main button, Improve the link (never relabelled to 'Vote to earn'); "At 70, Milo earns 10 coins per vote"
#    replaces the guessed "A full jar becomes N coins".
#  - Jar art from the user's mock (Dec 17): glass jar, blue lid, star coins that pile up as it fills, a coin
#    spinning above it, sparkles, and a glimmer across the glass every 4 seconds; navy "Full in 3h 0m" pill.
#  - Coins land a whole vote at a time (Dec 17, user: "you can't have 4 coins when you earn 5 per vote"): each
#    photo collects votes at its own pace and every vote pays its per-vote coins, so the jar is always a multiple
#    (5, 10, 15 …). The first seed coin is one vote's worth; older saves are rounded to whole votes.
#  - Test hook: __bjSet(0.5) pretends half of the 3 hours has passed.
# Usage: python3 build-skill/photobank.py in.html out.html   (preview: after the Dec 17 levels.py build)
import sys
src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '__bjSet' in s: sys.exit('photobank already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)
JS = r'''/* the Photo Bank is a jar that fills for 3 hours after you collect.
   Collect lights up only when it's full. The bar says whose photo earned what, in plain words. */
(() => {
  const css = `
  #eaCard .bj{display:flex;flex-direction:column;align-items:center;gap:0;margin-left:auto;flex:0 0 auto;min-width:104px;cursor:pointer}
  #eaCard .bj .bj-art{display:block;width:84px;height:80px;margin:-22px 0 -2px}
  .bj-art svg{width:100%;height:100%;display:block;overflow:visible}
  .bj-pill{display:inline-block;background:#1F3A6E;color:#fff;border-radius:999px;padding:4px 11px;font:800 .78rem/1.2 "Nunito Sans",sans-serif;white-space:nowrap;box-shadow:0 2px 0 rgba(20,33,61,.25)}
  .bj-pill b{color:#FFC93C;font-weight:900}
  .bj-glint{animation:bjGlint 4s ease-in-out infinite}
  @keyframes bjGlint{0%,62%{transform:translateX(-70px) skewX(-20deg)}82%,100%{transform:translateX(90px) skewX(-20deg)}}
  .bj-tw{transform-box:fill-box;transform-origin:center;animation:bjTw 4s ease-in-out infinite;opacity:0}
  .bj-tw.t2{animation-delay:.5s}
  @keyframes bjTw{0%,58%{opacity:0;transform:scale(.3) rotate(0)}70%{opacity:1;transform:scale(1.1) rotate(20deg)}86%,100%{opacity:0;transform:scale(.3) rotate(40deg)}}
  .bj-top{transform-box:fill-box;transform-origin:center;animation:bjSpin 1.6s linear infinite}
  @keyframes bjSpin{0%{transform:scaleX(1)}25%{transform:scaleX(.12)}50%{transform:scaleX(1)}75%{transform:scaleX(.12)}100%{transform:scaleX(1)}}
  .bj-bob{animation:bjBob 1.6s ease-in-out infinite}
  @keyframes bjBob{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}
  .bj-jar{transform-box:fill-box;transform-origin:50% 100%;animation:bjWob 4s ease-in-out infinite}
  @keyframes bjWob{0%,60%,100%{transform:none}66%{transform:rotate(-3deg)}72%{transform:rotate(2.5deg)}78%{transform:rotate(-1deg)}84%{transform:none}}
  #eaCard .bj.bump .bj-art{animation:bjBump .5s ease-out}
  @keyframes bjBump{0%{transform:scale(1)}35%{transform:scale(1.12)}70%{transform:scale(.97)}100%{transform:scale(1)}}
  @media (prefers-reduced-motion:reduce){.bj-glint,.bj-tw,.bj-top,.bj-bob,.bj-jar,#eaCard .bj.bump .bj-art{animation:none!important}.bj-tw{opacity:1}}
  html body #shell #judge #eaCard.bj-on .ea-tx > :not(.bjx){display:none!important}
  html body #shell #judge #eaCard .bjx small u{text-decoration:none;font-style:italic;font-weight:900;color:#8E2530}
  html body #shell #judge #eaCard .bjx{display:flex;flex-direction:column;gap:2px;text-align:left}
  html body #shell #judge #eaCard .bjx b{font:800 1.02rem/1.15 Fraunces,serif;color:#14213D;white-space:nowrap!important}
  html body #shell #judge #eaCard .bjx small{white-space:nowrap!important}
  html body #shell #judge #eaCard .ea-tx{min-width:0;flex:1 1 auto}
  html body #shell #judge #eaCard .bjx b u{text-decoration:none;font-style:italic;font-weight:900;color:#8E2530}
  html body #shell #judge #eaCard .bjx small{font:800 .85rem "Nunito Sans",sans-serif;color:#5A4A2E}
  html body #shell #judge #eaCard.bj-full .ea-go small{display:none!important}
  html body #shell #judge #eaCard .bj .ea-go{min-height:0!important;height:auto!important;margin:0!important;padding:9px 16px!important;font-size:1rem!important;align-self:center!important;flex:0 0 auto!important;width:auto!important}
  html body #shell #judge #eaCard .bj .bj-lb{margin-top:4px;color:#8E2530;font-weight:800}
  `;
  const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  // the jar from the user's mock: glass jar, blue lid, star coins (more as it fills), a coin spinning in,
  // sparkles, and a glimmer across the glass every 4 seconds
  let JID = 0;
  const COINS = [[30,79],[50,81],[70,79],[40,69],[60,69],[24,64],[76,64],[30,57],[50,58],[70,57],[40,47],[60,47],[50,38]];
  const coin = (x, y, r, id) => `<g transform="translate(${x} ${y})"><circle r="${r}" fill="#C98A12"/><circle r="${r * .86}" fill="url(#${id}c)"/><path d="${star(r * .52)}" fill="#D9930F"/></g>`;
  const star = r => { let d = ''; for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, q = k % 2 ? r * .45 : r; d += (k ? 'L' : 'M') + (q * Math.cos(a)).toFixed(2) + ' ' + (q * Math.sin(a)).toFixed(2); } return d + 'Z'; };
  const jarSvg = f => { const id = 'bj' + (++JID), n = Math.min(COINS.length, 3 + Math.round(Math.max(0, Math.min(1, f)) * (COINS.length - 3)));
    const body = 'M24 30 Q14 32 13 44 L13 80 Q13 92 26 92 L74 92 Q87 92 87 80 L87 44 Q86 32 76 30 Z';
    return `<svg viewBox="0 0 100 100" aria-hidden="true"><defs>
      <linearGradient id="${id}g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#BFE6FF"/><stop offset=".5" stop-color="#E9F7FF"/><stop offset="1" stop-color="#9FD3F7"/></linearGradient>
      <linearGradient id="${id}l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5B8FE0"/><stop offset="1" stop-color="#2A56B0"/></linearGradient>
      <radialGradient id="${id}c" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FFE68A"/><stop offset=".6" stop-color="#F6BE2C"/><stop offset="1" stop-color="#E39E12"/></radialGradient>
      <clipPath id="${id}k"><path d="${body}"/></clipPath></defs>
      <ellipse cx="50" cy="95" rx="36" ry="4" fill="#C9A45A" opacity=".35"/>
      <g class="bj-jar">
        <path d="${body}" fill="url(#${id}g)"/>
        <g clip-path="url(#${id}k)">${COINS.slice(0, n).map(([x, y]) => coin(x, y, 11.5, id)).join('')}
          <rect class="bj-glint" x="20" y="20" width="16" height="80" fill="#fff" opacity=".55"/></g>
        <path d="${body}" fill="none" stroke="#1F3A6E" stroke-width="3.2"/>
        <path d="M21 42 Q20 52 21 60" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none" opacity=".85"/>
        <rect x="20" y="18" width="60" height="14" rx="6" fill="url(#${id}l)" stroke="#1F3A6E" stroke-width="3"/>
        <rect x="27" y="21" width="30" height="3.5" rx="1.75" fill="#fff" opacity=".45"/></g>
      <g class="bj-bob"><g class="bj-top">${coin(50, 6, 8, id)}</g></g>
      <path class="bj-tw" d="M6 50 L8.5 44 L11 50 L17 52.5 L11 55 L8.5 61 L6 55 L0 52.5 Z" fill="#FFD84A" stroke="#E0A82E" stroke-width="1"/>
      <path class="bj-tw t2" d="M92 22 L94 17.5 L96 22 L100.5 24 L96 26 L94 30.5 L92 26 L87.5 24 Z" fill="#FFD84A" stroke="#E0A82E" stroke-width="1"/></svg>`; };
  // whose photos are earning, in plain words
  const who = () => { let h = []; try { h = jarHung(); } catch (e) {} const one = h.length === 1 ? h[0] : null;
    return { n: h.length, nm: one ? `<u>${esc(alName(one))}</u>` : 'Your photos', per: h.reduce((a, p) => a + GAL.BASE * galMult(p.s.total), 0) }; };
  // collecting starts the next 3 hours
  const _jc = jarCollect; jarCollect = function () { S.jarFrom = Date.now(); S.jarF = 0; const r = _jc.apply(this, arguments); try { save(); } catch (e) {} return r; };
  // saves from before whole-vote coins: round the jar to whole votes (e.g. 4 -> 5)
  try { const j = S.vgJar || 0; if (j % GAL.BASE) { S.vgJar = Math.max(GAL.BASE, Math.round(j / GAL.BASE) * GAL.BASE); save(); } } catch (e) {}
  let last = null;
  const deco = () => { try {
    const el = document.getElementById('eaCard'); if (!el) return;
    const txt = el.textContent || ''; const earning = /photos? earning|Jar full|earned you|is earning/.test(txt) && !/raided/i.test(txt);
    let bj = el.querySelector('.bj'), tx = el.querySelector('.ea-tx');
    // a photo won in a raid: same neat bar as the jar ("You won Sun through cloud" / "from @james"), See it in the jar's spot
    if (tx && /You won/.test(txt) && !/raided/i.test(txt)) { const go = el.querySelector('.ea-go');
      el.classList.add('bj-on', 'bj-won'); el.classList.remove('bj-wait', 'bj-full');
      const u = tx.querySelector(':scope > b u'), from = (txt.match(/from @([A-Za-z0-9._]+)/) || [])[1];
      const t = `🎉 You won ${u ? u.outerHTML : 'a photo'}`, sub = from ? `from @${from}` : 'It joins your gallery';
      let x = tx.querySelector('.bjx'); if (!x) { x = document.createElement('span'); x.className = 'bjx'; tx.appendChild(x); }
      const xk = t + '|' + sub; if (x.dataset.k !== xk) { x.innerHTML = `<b style="white-space:nowrap">${t}</b><small style="white-space:nowrap">${sub}</small>`; x.dataset.k = xk; }
      x.querySelectorAll('b, small').forEach(y => { if (y.style.getPropertyPriority('white-space') !== 'important') y.style.setProperty('white-space', 'nowrap', 'important'); });
      if (!bj) { bj = document.createElement('span'); bj.className = 'bj'; el.appendChild(bj); }
      if (go && go.parentNode !== bj) { bj.innerHTML = ''; bj.dataset.k = 'won'; bj.appendChild(go); }
      const xb = x.querySelector('b'); if (xb && x.dataset.ck !== xk && (x.dataset.ck = xk)) { const lim = bj.getBoundingClientRect().left - 6;
        if (xb.getBoundingClientRect().right > lim) { for (const a of ['🎉 You won a photo', 'You won a photo']) { xb.innerHTML = a; if (xb.getBoundingClientRect().right <= lim) break; }
          // the name moves to the second line when it doesn't fit beside "You won"
          const xs = x.querySelector('small'); if (u && xs && from) { xs.innerHTML = `${u.outerHTML} · @${from}`; if (xs.getBoundingClientRect().right > lim) { xs.innerHTML = u.outerHTML; if (xs.getBoundingClientRect().right > lim) xs.innerHTML = `from @${from}`; } } } }
      return; }
    el.classList.remove('bj-won');
    if (!earning || !tx) { if (bj) bj.remove(); el.classList.remove('bj-wait', 'bj-full', 'bj-on'); return; }
    const n = Math.floor(S.vgJar || 0), full = jarFull() && n > 0, w = who();
    el.classList.add('bj-on'); el.classList.toggle('bj-full', full); el.classList.toggle('bj-wait', !full);
    const go = el.querySelector('.ea-go'); if (go) { if (full) { if (go.style.display) go.style.removeProperty('display'); } else if (go.style.display !== 'none') go.style.setProperty('display', 'none', 'important'); }
    // the words: "Milo earned you 15 coins" / "5 coins a vote", and when full just "Collect"
    const t = n ? `${w.nm} earned ${n} coin${n === 1 ? '' : 's'}` : `${w.nm} ${w.n === 1 ? 'is' : 'are'} earning`;
    const sub = w.per ? `${w.per} coins per vote` : 'Coins land when voters pick them';
    let x = tx.querySelector('.bjx'); if (!x) { x = document.createElement('span'); x.className = 'bjx'; tx.appendChild(x); }
    const xk = t + '|' + sub; if (x.dataset.k !== xk) { x.innerHTML = `<b style="white-space:nowrap">${t}</b><small style="white-space:nowrap">${sub}</small>`; x.dataset.k = xk; }
    // one line only: if the full title doesn't fit beside the jar, use a shorter one (never shrink the font)
    x.querySelectorAll('b, small').forEach(y => { if (y.style.getPropertyPriority('white-space') !== 'important') y.style.setProperty('white-space', 'nowrap', 'important'); });
    const xb = x.querySelector('b'), jb = el.querySelector('.bj'); let lim = 0; // measured once per title, not on every tick
    if (xb && jb && jb.querySelector('.bj-art, .ea-go') && x.dataset.ck !== xk && (x.dataset.ck = xk) && xb.getBoundingClientRect().right > (lim = jb.getBoundingClientRect().left - 6)) {
      const alts = n ? [`${w.nm} · ${n} coin${n === 1 ? '' : 's'}`, `Earned ${n} coin${n === 1 ? '' : 's'}`] : [w.n === 1 ? 'Your photo is earning' : 'Your photos are earning', 'Earning coins'];
      for (const a of alts) { xb.innerHTML = a; if (xb.getBoundingClientRect().right <= lim) break; } }
    document.querySelectorAll('nav button, #nav button, .nav button, [class*=nav] button').forEach(b => { if (!/Vote/.test(b.textContent)) return; b.querySelectorAll('*').forEach(y => { if (!y.children.length && /^\+\d+$/.test((y.textContent || '').trim())) { if (y.style.visibility !== 'hidden') y.style.setProperty('visibility', 'hidden', 'important'); } }); });
    if (!bj) { bj = document.createElement('span'); bj.className = 'bj'; el.appendChild(bj); }
    // full: Collect sits where the jar was, with "Jar full" under it (same spot as "Full in")
    if (full) { if (go && go.parentNode !== bj) { bj.innerHTML = ''; bj.dataset.k = 'full'; bj.appendChild(go); bj.insertAdjacentHTML('beforeend', '<small class="bj-lb">Jar full</small>'); } return; }
    const left = jarLeft(), f = jarFrac(), key = 'c' + Math.round(f * 11);
    if (bj.dataset.k !== key) { bj.innerHTML = `<span class="bj-art">${jarSvg(f)}</span><span class="bj-pill">Full in <b></b></span>`; bj.dataset.k = key; }
    const pb = bj.querySelector('.bj-pill b'); if (pb && pb.textContent !== left) pb.textContent = left;
    if (last != null && n > last) { bj.classList.remove('bump'); void bj.offsetWidth; bj.classList.add('bump'); }
    last = n;
  } catch (e) { window.__bjErr = e.message; } };
  setInterval(deco, 200);
  // the details drop-down leads with the same jar
  const css2 = `
  html body .pb-dd .pb-hd.bjh{display:flex;align-items:center;gap:12px;background:linear-gradient(180deg,#FFF6D8,#FFEBB0);border:2px solid #E8C25A;border-radius:18px;padding:10px 12px;margin:0 0 4px}
  html body .pb-dd .bjh svg{width:84px;height:84px;flex:0 0 84px;overflow:visible}
  html body .pb-dd .bjh .bjt{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px}
  html body .pb-dd .bjh .bjt b{font:900 1.35rem Fraunces,serif;color:#14213D;line-height:1.1}
  html body .pb-dd .bjh .bjt span{font:800 .92rem "Nunito Sans",sans-serif;color:#2D4E86}
  html body .pb-dd .bjh .bjt small{font:700 .8rem "Nunito Sans",sans-serif;color:#7A5B12;line-height:1.25}
  `;
  const st2 = document.createElement('style'); st2.textContent = css2; document.head.appendChild(st2);
  const head = () => { try {
    const dd = document.querySelector('.pb-dd'); if (!dd) return; const hd = dd.querySelector('.pb-hd'); if (!hd) return;
    const n = Math.floor(S.vgJar || 0), full = jarFull() && n > 0, left = jarLeft(), f = jarFrac();
    const key = n + '|' + full + '|' + left; if (hd.dataset.bj === key) return; hd.dataset.bj = key; hd.classList.add('bjh');
    hd.innerHTML = jarSvg(full ? 1 : f) + `<div class="bjt">${full
      ? `<b>Jar full!</b><span>${n} coins waiting</span><small>Collect them to start the next 3 hours.</small>`
      : `<b>Full in ${left}</b><span>${n} coin${n === 1 ? '' : 's'} so far</span><small>Your photos fill this jar for 3 hours. Every vote they get adds coins.</small>`}</div>`;
    dd.querySelectorAll('.pb-r small').forEach(x => { x.innerHTML = x.innerHTML.replace(/ coins\/vote/, ' coins per vote'); });
  } catch (e) { window.__bjErr2 = e.message; } };
  setInterval(head, 150);
  // preview hook: pretend `fr` of the 3 hours has passed since the last collect
  window.__bjSet = fr => { S.jarFrom = Date.now() - fr * JAR_MS; S.jarAt = Date.now(); S.vgJar = Math.round(jarRate() * JAR_HRS * Math.min(1, fr) / GAL.BASE) * GAL.BASE; try { vgPaint(); } catch (e) {} return { jar: S.vgJar, left: jarLeft(), full: jarFull(), rate: jarRate() }; };
})();
'''

# 1) coins per vote on your photo: 5 / 10 / 15 / 20
R("GAL.BASE = 1; GAL.MULT = [[90, 4], [80, 3], [70, 2], [0, 1]];", "GAL.BASE = 5; GAL.MULT = [[90, 4], [80, 3], [70, 2], [0, 1]];")
R("T = [['silver', 'Silver', 60, '60–69', 1], ['gold', 'Gold', 70, '70–79', 2], ['diamond', 'Diamond', 80, '80–89', 3], ['elite', 'Elite', 90, '90+', 4]];",
  "T = [['silver', 'Silver', 60, '60–69', 5], ['gold', 'Gold', 70, '70–79', 10], ['diamond', 'Diamond', 80, '80–89', 15], ['elite', 'Elite', 90, '90+', 20]];")
# 2) the jar is timed
R("const jarCap = () => Math.max(3, Math.round(jarRate() * JAR_HRS));\nconst jarFull = () => (S.vgJar || 0) >= jarCap();\nconst jarLeft = () => { const r = jarRate(); if (!r) return ''; const h = Math.max(0, (jarCap() - (S.vgJar || 0)) / r), hh = Math.floor(h), mm = Math.round((h - hh) * 60); return hh ? `${hh}h ${mm}m` : `${Math.max(1, mm)}m`; };",
  "const JAR_MS = JAR_HRS * 36e5, jarStart = () => S.jarFrom || (S.jarFrom = Date.now());\nconst jarFull = () => Date.now() - jarStart() >= JAR_MS;\nconst jarCap = () => jarFull() ? (S.vgJar || 0) : 1e9;\nconst jarFrac = () => Math.max(0, Math.min(1, (Date.now() - jarStart()) / JAR_MS));\nconst jarLeft = () => { const m = Math.max(1, Math.ceil((jarStart() + JAR_MS - Date.now()) / 6e4)), hh = Math.floor(m / 60), mm = m % 60; return hh ? `${hh}h ${mm}m` : `${mm}m`; };")
# coins land a whole vote at a time: each photo gets votes at its own pace and every vote pays that photo's
# per-vote coins (5 at Silver, 10 at Gold, ...), so the jar only ever holds whole votes' worth (never "4 coins")
R("const f = (S.jarF || 0) + r * Math.max(0, now - last) / 36e5, add = Math.min(room, Math.floor(f)); S.jarF = add < Math.floor(f) ? 0 : f - add;",
  "const dt = Math.max(0, Math.min(now, jarStart() + JAR_MS) - last) / 36e5, x2 = (S.x2p || 0) > now ? 2 : 1; S.jarVF = S.jarVF || {}; let got = 0;\n"
  "  jarHung().forEach(p => { const u = GAL.BASE * galMult(p.s.total) * x2, vph = Math.max(.5, 1 + (p.s.total - 55) / 15), f = (S.jarVF[p.id] || 0) + vph * dt, k = Math.floor(f); S.jarVF[p.id] = f - k; got += k * u; });\n"
  "  const add = Math.min(room, got); S.jarF = 0;")
R("S.vgJar = (S.vgJar || 0) + 2; S.vgSeed2 = 1;", "S.vgJar = (S.vgJar || 0) + GAL.BASE; S.vgSeed2 = 1;")
# 3) jar-full pop: Collect first, Improve as the link, no guessed jar size
R("<p>At ${Q}, <i class=\"jb-pn\">${ln}</i> earns <b>${x}× more</b>. A full jar becomes <b>${newCap} coins</b>.</p></div>\n        <button class=\"jb-go\">Improve ${ln} to ${Q}</button><button class=\"jb-lk\">Just collect ${n} coins</button></div>`;",
  "<p>At ${Q}, <i class=\"jb-pn\">${ln}</i> earns <b>${GAL.BASE * galMult(Q)} coins per vote</b>.</p></div>\n        <button class=\"jb-go\">Collect ${n} coins</button><button class=\"jb-lk\">Improve ${ln} to ${Q}</button></div>`;")
R("d.querySelector('.jb-lk').onclick = () => { d.remove(); collect(); };\n      d.querySelector('.jb-go').onclick = () => { d.remove(); try { jarCollect(); } catch (e) {} setTimeout(",
  "d.querySelector('.jb-go').onclick = () => { d.remove(); collect(); };\n      d.querySelector('.jb-lk').onclick = () => { d.remove(); try { jarCollect(); } catch (e) {} setTimeout(")
# the pop's Improve link keeps its words (it collects first, then the Improve screen handles the price)
R("SKIP = '.im2, .cn, .fixbtn, #doFix, #i2Go, [data-fix], [role=tablist], [role=tab]';", "SKIP = '.im2, .cn, .fixbtn, #doFix, #i2Go, [data-fix], [role=tablist], [role=tab], .jb-pop';")
# 4) bar, jar and drop-down
MK = '// ---- the earnings jar brings players back ----'
R(MK, JS + '\n' + MK)
# Dec 17 (user): after tapping See it on "You won ...", the message goes and the bar is the jar again
R("go: 'See it', gc: 'navy', act: () => { try { window.__gmOpenWon(fr.id); } catch (e) {} } };",
  "go: 'See it', gc: 'navy', act: () => { try { (S.capAt = S.capAt || {})[fr.id] = -1e9; save(); } catch (e) {} try { window.__gmOpenWon(fr.id); } catch (e) {} } };")
open(out, 'w').write(s)
print('photobank applied ->', out)
