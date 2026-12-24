# Skill preview (Dec 24, user: "How can I change the photo need a icon to flick through all photos of same categories"): the Daily Free Roll photo
#  always has ‹ › arrows (they only showed with 2+ photos). They go through every photo in today's category that hasn't had its go yet, then an
#  "Add another pet photo" card; dots show where you are. The one-screen layout now also covers his phone (430 x 820, it stopped at 799px), and the two foot links sit side by side.
# Usage: python3 build-skill/frflick.py in.html out.html   (preview: after coinhigher.py)
import sys, re
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* frflick */' in s: sys.exit('frflick already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
R("fit.includes(p.cat) && !tnUsed('fr', p)).slice(0, 4);", "fit.includes(p.cat) && !tnUsed('fr', p)).slice(0, 24);")
R("const ad = sb.querySelector('[data-fradd]'); if (ad) ad.onclick = () => {", "const ad = sb.querySelector('[data-fradd]'), adf = window.__frAddGo = () => {")
R("else { try { go('studio'); } catch (e2) {} } }, 280); };" if "else { try { go('studio'); } catch (e2) {} } }, 280); };" in s else "try { pickPhoto(false); } catch (e) { try { go('studio'); } catch (e2) {} } }, 280); };\n    setTimeout(() => window.__sfDeco", "try { pickPhoto(false); } catch (e) { try { go('studio'); } catch (e2) {} } }, 280); }; if (ad) ad.onclick = adf;\n    setTimeout(() => window.__sfDeco")
a = s.index("      const show = d => { const at = Math.max(0, B.findIndex(b => b.classList.contains('on')))"); b = s.index("      let x0 = null; w.addEventListener('touchstart'", a)
s = s[:a] + """      /* frflick */ let at = Math.max(0, B.findIndex(b => b.classList.contains('on'))); const T = B.length + 1, dots = document.createElement('span'); dots.className = 'fc-dots'; dots.setAttribute('aria-hidden', 'true');
      const show = d => { at = (at + d + T) % T; const add = at === B.length; B.forEach((b, k) => b.classList.toggle('on', k === at)); w.classList.toggle('fc-add', add);
        pic.innerHTML = add ? '<button type="button" class="fc-plus" aria-label="Add another photo"><span>+</span></button>' : `<img src="${B[at].querySelector('img').src}" alt="">${MED(sc[at])}<i class="fc-ok">✓</i>`; if (add) pic.firstChild.onclick = () => window.__frAddGo();
        nm.innerHTML = add ? `Add another ${one1} photo` : signed ? bi(FI.nm(B[at].dataset.frpick)) : 'Your photo'; dots.innerHTML = Array.from({ length: T }, (_, k) => `<i class="${k === at ? 'on' : ''}">${k === B.length ? '+' : ''}</i>`).join(''); dots.hidden = T > 9; if (w.sync) w.sync(add); };
      [['l', -1, 'M15 5l-7 7 7 7', 'Previous photo'], ['r', 1, 'M9 5l7 7-7 7', 'Next photo']].forEach(([c1, d, t, l]) => { const a = document.createElement('button'); a.type = 'button'; a.className = 'fc-ar ' + c1; a.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${t}" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>`; a.setAttribute('aria-label', l); a.onclick = () => show(d); w.appendChild(a); });
      w.appendChild(dots);
""" + s[b:]
R("if (x0 === null || B.length < 2) return; const d = e.changedTouches", "if (x0 === null) return; const d = e.changedTouches")
R("'Enter free' : 'Vote to qualify'; main.appendChild(btn); }", "'Enter free' : 'Vote to qualify'; main.appendChild(btn); const w = main.querySelector('.fc-ph'), t0 = btn.textContent, go0 = btn.onclick; if (th && !inP) w.sync = add => { btn.textContent = add ? 'Choose a photo' : t0; btn.onclick = add ? () => window.__frAddGo() : go0; }; }")
a1, a2 = '@media (max-height:799px){html body #sheet .frp.sf', '@media (min-height:800px){html body #sheet .frp.sf'
R(a1, a1.replace('799', '859')); R(a2, a2.replace('800', '860'))
F = 'html body #sheet .frp.sf.fc '
i = s.index('</head>')
s = s[:i] + '<style>/* frflick css */\n' + F + '.fc-ar{display:grid;place-items:center;padding:0;background:linear-gradient(#4A8BFF,#2457E6 60%,#1C45B5);color:#fff;box-shadow:0 0 0 3px #fff,0 4px 8px rgba(20,30,70,.35)}' + F + '.fc-ar svg{width:24px;height:24px;display:block}' + F + '.fc-ar:active{transform:scale(.92)}' + F + '.fc-ft{flex-direction:row;justify-content:space-between;gap:6px}' + F + '.fc-how{flex:none;padding:0 6px}' + F + '.fc-top{flex:1;width:auto;min-width:0;padding:0 8px;white-space:nowrap}' + \
 F + '.fc-dots{position:absolute;left:0;right:0;bottom:11px;display:flex;justify-content:center;align-items:center;gap:6px;pointer-events:none}' + F + '.fc-dots[hidden]{display:none}' + \
 F + '.fc-dots i{width:9px;height:9px;border-radius:50%;background:rgba(255,255,255,.7);box-shadow:0 0 0 1px rgba(20,33,61,.35);font:900 13px/9px "Nunito Sans",sans-serif;font-style:normal;color:#14213D;text-align:center}' + F + '.fc-dots i.on{background:#FFDD17;transform:scale(1.25)}' + F + '.fc-dots i:last-child{background:none;box-shadow:none;color:#fff;text-shadow:0 0 3px #14213D,0 0 3px #14213D}' + F + '.fc-add .fc-dots i:not(:last-child){background:#A9BDE8;box-shadow:none}' + F + '.fc-add .fc-dots i:last-child{color:#1C45B5;text-shadow:none}' + \
 F + '.fc-plus{display:grid;place-items:center;width:100%;height:100%;padding:0 0 10px;border:3px dashed #2A5FDC;border-radius:16px;background:#EAF1FE;cursor:pointer}' + F + '.fc-plus span{font:900 54px/1 "Nunito Sans",sans-serif;color:#1C45B5}' + F + '.fc-ft{margin-top:8px!important}\n@media (min-height:800px) and (max-height:859px){' + F + '.fc-ph{width:236px;height:142px}' + F + '.fc-ar.l{left:-54px}' + F + '.fc-ar.r{right:-54px}}\n</style>\n' + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('frflick ok')
