"""No glimpse of voting before the globe (Dec 31, 23:54, Larry: "I got a glimpse of voting before the globe after sign up"). Runs after mustsign.py.
usage: python3 noglimpse.py in.html out.html
- While the globe is still to come, its cream page (#jwVeil) covers the vote screen: between sign-up and the Free Roll page, after that page closes, after "1 day done!", on the first open of the day and on login. Pops sit on top of it.
- It fades once the globe is up. If nothing happens for 4 seconds it goes away by itself, so nobody can get stuck behind it.
- Coins collected on "While you were away" are seen flying into the wallet (the cover starts under the top bar), then the globe follows.
- The globe also starts sooner after the Free Roll page closes (0.2 s, was 0.7 s)."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* noglimpse */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert 'jwVeil' not in s
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("(window.__jwNow ? 0 : jwHad ? 300 : 700)", "(window.__jwNow ? 0 : document.getElementById('jwVeil') && (vD || !(S.photos || []).length) ? 150 : jwHad ? 300 : 700)")
R("S.jw = DK(); save(); window.__rvOpen('photos'); d.gi = 0; world('in'); return;", "S.jw = DK(); save(); veil(1); window.__rvOpen('photos'); d.gi = 0; world('in'); return;")
R("const jwNews = () => { if (!jwHad ||", "const jwNews = () => { if (vD || !jwHad ||")  # the morning news has been seen: go straight on
R("!document.querySelector('#fv, #d10, #raid, #dp, .dlv-o, .gemfx, .bn-ov')", "!document.querySelector('#fv, #d10, #raid, #dp, .dlv-o, .bn-ov') && !(document.querySelector('.gemfx') && !(vF && Date.now() - vF > 1900))")  # coins have landed
R("    window.__jwKick = () => {", r"""    /* noglimpse */ let vQ = 0, vG = 0, vOff = 0, vD = 0, vF = 0; const veil = on => { let v = document.getElementById('jwVeil'); if (on && !v) { v = document.createElement('div'); v.id = 'jwVeil'; v.setAttribute('aria-hidden', 'true'); document.getElementById('shell').appendChild(v); vQ = Date.now(); vG = vD = vF = 0; } else if (!on && v) v.remove(); };
    const vShown = q => [...document.querySelectorAll(q)].some(e => e.getClientRects().length);
    const vTick = () => { const v = document.getElementById('jwVeil'), a = document.getElementById('app'), pn = document.getElementById('panes'); if (vOff || !a || !pn) return; const g = document.getElementById('gbm'), t = Date.now();
      if (v) { if (vShown('#dp')) vD = 1; v.style.display = vShown('#flow.on') ? 'none' : ''; { const f = !!document.querySelector('.gemfx'), hd = f && !g && document.querySelector('#shell>.top'); if (f && !vF) vF = t; v.style.top = hd ? Math.round(hd.getBoundingClientRect().bottom - document.getElementById('shell').getBoundingClientRect().top - 3) + 'px' : ''; } if (vShown('#fv, #dp, #coach.on, #sheet.on, #flow.on, #d10, #raid, .dlv-o, .im3')) vQ = t; if (g) { vG = vG || t; if (t - vG > 700) veil(0); return; } if (vG || t - vQ > 4000) { veil(0); if (!vG) vOff = 1; return; } if (S.jw === DK() && t - vQ > 1500) veil(0); return; }
      if (!S.user || S.user.guest || window.__qDemo || S.jw === DK() || pn.dataset.at !== 'judge' || !a.classList.contains('on') || vShown('#landing') || dy().fin) return; veil(1); };
    setInterval(() => { try { vTick(); } catch (e) {} }, 40); new MutationObserver(() => { try { vTick(); } catch (e) {} }).observe(document.body, { childList: true });
    window.__jwKick = () => {""")
i = s.rindex('</body>'); s = s[:i] + '<style>/* noglimpse */#shell>#jwVeil{position:absolute;inset:0;z-index:39;background:#FDF1E4}</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('noglimpse ok')
