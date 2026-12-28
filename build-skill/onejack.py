"""Start page: one Best of Category card in place of seven (Dec 28, 12:17, Larry: "The start page has all the jackpot duels. Needs fixing"). Runs last, after cardmeter.py.
usage: python3 onejack.py in.html out.html
- Same blue card as the Games page: tilted photo, trophy, the one jackpot, one button. It opens Add your photo with no category chosen, and the player picks one on the photo step.
- The questions further down no longer say $2 a challenge or a prize per category."""
import re, sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* onejack */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
i = s.index("<p>Pick your category · Top 10 share <b class=\"bc-lp\">$' + pot"); j = s.index("w.querySelectorAll('[data-ljp]').forEach(b => { b.onclick", i); k = s.index("}); } catch (e) {} })();</script>", j) + len("});")
cup = '<svg class="oj-cup" viewBox="0 0 100 100" aria-hidden="true"><g stroke="#B96C04" stroke-width="2.5" stroke-linejoin="round"><path d="M26 18H10c0 22 8 32 24 34M74 18h16c0 22-8 32-24 34" fill="none" stroke-width="11"/><path d="M26 18H10c0 22 8 32 24 34M74 18h16c0 22-8 32-24 34" fill="none" stroke="#FFC21F" stroke-width="6.5"/><path d="M24 8h52c0 32-6 50-20 56v12h-12V64C30 58 24 40 24 8z" fill="url(#hhJ)"/><path d="M32 76h36l5 16H27z" fill="url(#hhJ)"/></g></svg>'
s = s[:i] + "<p>Pets, food, travel and more. You pick.</p>' + /* onejack */ (() => { const k = 'pets', P = TH[k], tl = [...document.querySelectorAll('#landing .ca-t')].find(e => /^\\s*Pets/.test(e.textContent)), im = (tl && (tl.querySelector('img') || {}).src) || P[(hsh(hold(k)) + C8.indexOf(k)) % P.length]; return `<button type=\"button\" class=\"oj\"><i class=\"oj-tag\">⏱ Pays at midnight</i><span class=\"oj-p\"><img src=\"${im}\" alt=\"\">" + cup + "</span><span class=\"oj-t\"><b>One big jackpot</b><strong>$${pot.toLocaleString()}</strong><small>Beat the best photo in your category. The top 10 share it.</small><em>Add your photo ›</em></span></button>`; })();\n  w.querySelector('.oj').onclick = () => { window.__preCat = null; const go = () => (window.__fvPick || window.yWL)(); try { window.__fvPick || !window.__ldWait ? go() : window.__ldWait(go); } catch (e) {} };" + s[k:]
css = """html body #landing .oj{position:relative;display:grid;grid-template-columns:146px minmax(0,1fr);gap:10px;align-items:center;width:100%;margin:20px 0 6px;padding:24px 13px 18px;border:3px solid #F2C14E;border-radius:24px;background:radial-gradient(120% 90% at 30% 20%,#4E86E8,#1E3F8A 75%);box-shadow:0 8px 16px rgba(20,40,100,.28);color:#fff;text-align:center;cursor:pointer}
html body #landing .oj-tag{position:absolute;left:12px;top:-15px;padding:6px 12px;border-radius:99px;background:#E0263B;box-shadow:0 0 0 2.5px #fff;font:900 15px/1.1 "Nunito Sans",sans-serif;font-style:normal;color:#fff;white-space:nowrap}
html body #landing .oj-p{position:relative;display:block;height:170px}html body #landing .oj-p img{position:absolute;left:2px;top:4px;width:124px;height:156px;box-sizing:border-box;border:5px solid #fff;border-radius:4px;object-fit:cover;transform:rotate(-4deg);box-shadow:0 5px 12px rgba(8,20,60,.4)}
html body #landing .oj-cup{position:absolute;right:-2px;bottom:-4px;width:72px;height:72px;filter:drop-shadow(0 3px 4px rgba(8,20,60,.4))}
html body #landing .oj-t{display:grid;justify-items:center;gap:5px;min-width:0}html body #landing .oj-t b{font:900 21px/1.1 Fraunces,Georgia,serif;font-variation-settings:'opsz' 9;color:#fff}
html body #landing .oj-t strong{font:900 44px/1 Fraunces,Georgia,serif;font-variation-settings:'opsz' 9;color:#FFD23C;text-shadow:0 2px 0 #B9770C,0 4px 7px rgba(5,16,70,.45)}html body #landing .oj-t small{font:700 15px/1.3 "Nunito Sans",sans-serif;color:#fff}
html body #landing .oj-t em{margin-top:5px;padding:12px 18px;border-radius:99px;background:linear-gradient(#4C86F5,#1C45B5);box-shadow:inset 0 1px 0 rgba(255,255,255,.4),0 3px 0 #123080;font:900 17px/1 "Nunito Sans",sans-serif;font-style:normal;color:#fff;white-space:nowrap}"""
i = s.rfind('</body>'); s = s[:i] + '<style>/* onejack css */' + css + '</style>' + s[i:]
R("Each photo challenge is $2, and $1.60 of it goes into that category’s prize pot. Every star you win by midnight gets a share of the pot. Cash prizes are paid straight to your account.", "Each Best of Category entry is $1, and 80 cents of it goes into the jackpot. Every win is a star. At midnight the 10 players with the most stars share the jackpot. Cash prizes go straight to your balance.")
R("Gold photos unlock cash duels and jackpots.", "Gold photos unlock cash duels and the jackpot.")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('onejack ok')
