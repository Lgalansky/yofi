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
  #eaCard .bj{display:flex;flex-direction:column;align-items:center;gap:2px;margin-left:auto;flex:0 0 auto;min-width:80px;cursor:pointer}
  #eaCard .bj svg{width:64px;height:70px;margin-top:-6px;display:block;filter:drop-shadow(0 2px 3px rgba(60,40,10,.25))}
  #eaCard .bj b{font:800 .78rem "Nunito Sans",sans-serif;color:#2D4E86;white-space:nowrap}
  #eaCard .bj small{font:700 .62rem "Nunito Sans",sans-serif;color:#7A6A55;letter-spacing:.02em;text-transform:uppercase;line-height:1}
  #eaCard .bj.bump svg{animation:bjBump .5s ease-out}
  @keyframes bjBump{0%{transform:scale(1)}35%{transform:scale(1.14) rotate(-4deg)}70%{transform:scale(.97)}100%{transform:scale(1)}}
  html body #shell #judge #eaCard.bj-on .ea-tx > :not(.bjx){display:none!important}
  html body #shell #judge #eaCard .bjx{display:flex;flex-direction:column;gap:2px;text-align:left}
  html body #shell #judge #eaCard .bjx b{font:800 1.02rem/1.15 Fraunces,serif;color:#14213D}
  html body #shell #judge #eaCard .bjx b u{text-decoration:none;font-style:italic;font-weight:900;color:#8E2530}
  html body #shell #judge #eaCard .bjx small{font:800 .85rem "Nunito Sans",sans-serif;color:#5A4A2E}
  html body #shell #judge #eaCard.bj-full .ea-go small{display:none!important}
  html body #shell #judge #eaCard .bj .ea-go{min-height:0!important;height:auto!important;margin:0!important;padding:9px 16px!important;font-size:1rem!important;align-self:center!important;flex:0 0 auto!important;width:auto!important}
  html body #shell #judge #eaCard .bj .bj-lb{margin-top:4px;color:#8E2530;font-weight:800}
  `;
  const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  const jarSvg = f => { const top = 14, bot = 47, y = bot - (bot - top) * Math.max(0, Math.min(1, f));
    return `<svg viewBox="0 0 46 52" aria-hidden="true"><defs>
      <clipPath id="bjC"><path d="M9 14 Q6 16 6 21 L6 43 Q6 49 13 49 L33 49 Q40 49 40 43 L40 21 Q40 16 37 14 Z"/></clipPath>
      <linearGradient id="bjG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD54A"/><stop offset="1" stop-color="#D99512"/></linearGradient></defs>
      <path d="M9 14 Q6 16 6 21 L6 43 Q6 49 13 49 L33 49 Q40 49 40 43 L40 21 Q40 16 37 14 Z" fill="#FFFFFF"/>
      <g clip-path="url(#bjC)"><rect x="0" y="${y}" width="46" height="52" fill="url(#bjG)"/>
        ${f > .05 ? `<g fill="#F5C64A" stroke="#B9841C" stroke-width="1"><ellipse cx="15" cy="${y + 1}" rx="5" ry="2.2"/><ellipse cx="25" cy="${y}" rx="5" ry="2.2"/><ellipse cx="33" cy="${y + 1.5}" rx="4.5" ry="2"/></g>` : ''}</g>
      <path d="M9 14 Q6 16 6 21 L6 43 Q6 49 13 49 L33 49 Q40 49 40 43 L40 21 Q40 16 37 14 Z" fill="none" stroke="#2D4E86" stroke-width="2.2"/>
      <rect x="11" y="7" width="24" height="7" rx="2.5" fill="#2D4E86"/><rect x="10" y="12.5" width="26" height="3" rx="1.5" fill="#24406F"/>
      <path d="M11 22 L11 40" stroke="#fff" stroke-opacity=".7" stroke-width="2.5" stroke-linecap="round"/></svg>`; };
  // whose photos are earning, in plain words
  const who = () => { let h = []; try { h = jarHung(); } catch (e) {} const one = h.length === 1 ? h[0] : null;
    return { n: h.length, nm: one ? `<u>${esc(alName(one))}</u>` : 'Your photos', per: one ? GAL.BASE * galMult(one.s.total) : 0 }; };
  // collecting starts the next 3 hours
  const _jc = jarCollect; jarCollect = function () { S.jarFrom = Date.now(); S.jarF = 0; const r = _jc.apply(this, arguments); try { save(); } catch (e) {} return r; };
  let last = null;
  const deco = () => { try {
    const el = document.getElementById('eaCard'); if (!el) return;
    const txt = el.textContent || ''; const earning = /photos? earning|Jar full|earned you|is earning/.test(txt) && !/raided/i.test(txt);
    let bj = el.querySelector('.bj'), tx = el.querySelector('.ea-tx');
    if (!earning || !tx) { if (bj) bj.remove(); el.classList.remove('bj-wait', 'bj-full', 'bj-on'); return; }
    const n = Math.floor(S.vgJar || 0), full = jarFull() && n > 0, w = who();
    el.classList.add('bj-on'); el.classList.toggle('bj-full', full); el.classList.toggle('bj-wait', !full);
    const go = el.querySelector('.ea-go'); if (go) { if (full) go.style.removeProperty('display'); else go.style.setProperty('display', 'none', 'important'); }
    // the words: "Milo earned you 15 coins" / "5 coins a vote", and when full just "Collect"
    const t = n ? `${w.nm} earned you ${n} coin${n === 1 ? '' : 's'}` : `${w.nm} ${w.n === 1 ? 'is' : 'are'} earning`;
    const sub = w.per ? `${w.per} coins per vote` : 'Coins land when voters pick them';
    let x = tx.querySelector('.bjx'); if (!x) { x = document.createElement('span'); x.className = 'bjx'; tx.appendChild(x); }
    const xk = t + '|' + sub; if (x.dataset.k !== xk) { x.innerHTML = `<b>${t}</b><small>${sub}</small>`; x.dataset.k = xk; }
    document.querySelectorAll('nav button, #nav button, .nav button, [class*=nav] button').forEach(b => { if (!/Vote/.test(b.textContent)) return; b.querySelectorAll('*').forEach(y => { if (!y.children.length && /^\+\d+$/.test((y.textContent || '').trim())) y.style.setProperty('visibility', 'hidden', 'important'); }); });
    if (!bj) { bj = document.createElement('span'); bj.className = 'bj'; el.appendChild(bj); }
    // full: Collect sits where the jar was, with "Jar full" under it (same spot as "Full in")
    if (full) { if (go && go.parentNode !== bj) { bj.innerHTML = ''; bj.dataset.k = 'full'; bj.appendChild(go); bj.insertAdjacentHTML('beforeend', '<small class="bj-lb">Jar full</small>'); } return; }
    const left = jarLeft(), f = jarFrac(), key = Math.round(f * 40) + '|' + left;
    if (bj.dataset.k !== key) { bj.innerHTML = jarSvg(f) + `<small>Full in</small><b>${left}</b>`; bj.dataset.k = key; }
    if (last != null && n > last) { bj.classList.remove('bump'); void bj.offsetWidth; bj.classList.add('bump'); }
    last = n;
  } catch (e) { window.__bjErr = e.message; } };
  setInterval(deco, 200);
  // the details drop-down leads with the same jar
  const css2 = `
  html body .pb-dd .pb-hd.bjh{display:flex;align-items:center;gap:12px;background:linear-gradient(180deg,#FFF6D8,#FFEBB0);border:2px solid #E8C25A;border-radius:18px;padding:10px 12px;margin:0 0 4px}
  html body .pb-dd .bjh svg{width:76px;height:84px;flex:0 0 76px;filter:drop-shadow(0 3px 4px rgba(60,40,10,.25))}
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
  window.__bjSet = fr => { S.jarFrom = Date.now() - fr * JAR_MS; S.jarAt = Date.now(); S.vgJar = Math.round(jarRate() * JAR_HRS * Math.min(1, fr)); try { vgPaint(); } catch (e) {} return { jar: S.vgJar, left: jarLeft(), full: jarFull(), rate: jarRate() }; };
})();
'''

# 1) coins per vote on your photo: 5 / 10 / 15 / 20
R("GAL.BASE = 1; GAL.MULT = [[90, 4], [80, 3], [70, 2], [0, 1]];", "GAL.BASE = 5; GAL.MULT = [[90, 4], [80, 3], [70, 2], [0, 1]];")
R("T = [['silver', 'Silver', 60, '60–69', 1], ['gold', 'Gold', 70, '70–79', 2], ['diamond', 'Diamond', 80, '80–89', 3], ['elite', 'Elite', 90, '90+', 4]];",
  "T = [['silver', 'Silver', 60, '60–69', 5], ['gold', 'Gold', 70, '70–79', 10], ['diamond', 'Diamond', 80, '80–89', 15], ['elite', 'Elite', 90, '90+', 20]];")
# 2) the jar is timed
R("const jarCap = () => Math.max(3, Math.round(jarRate() * JAR_HRS));\nconst jarFull = () => (S.vgJar || 0) >= jarCap();\nconst jarLeft = () => { const r = jarRate(); if (!r) return ''; const h = Math.max(0, (jarCap() - (S.vgJar || 0)) / r), hh = Math.floor(h), mm = Math.round((h - hh) * 60); return hh ? `${hh}h ${mm}m` : `${Math.max(1, mm)}m`; };",
  "const JAR_MS = JAR_HRS * 36e5, jarStart = () => S.jarFrom || (S.jarFrom = Date.now());\nconst jarFull = () => Date.now() - jarStart() >= JAR_MS;\nconst jarCap = () => jarFull() ? (S.vgJar || 0) : 1e9;\nconst jarFrac = () => Math.max(0, Math.min(1, (Date.now() - jarStart()) / JAR_MS));\nconst jarLeft = () => { const m = Math.max(1, Math.ceil((jarStart() + JAR_MS - Date.now()) / 6e4)), hh = Math.floor(m / 60), mm = m % 60; return hh ? `${hh}h ${mm}m` : `${mm}m`; };")
R("const f = (S.jarF || 0) + r * Math.max(0, now - last) / 36e5,", "const f = (S.jarF || 0) + r * Math.max(0, Math.min(now, jarStart() + JAR_MS) - last) / 36e5,")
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
open(out, 'w').write(s)
print('photobank applied ->', out)
