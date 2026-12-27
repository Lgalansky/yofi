"""Daily Free Roll page from the user's picture, with his category tile for each day, and no minimum votes (Dec 28, 00:07-00:17). Runs last, after stakes100.py.
usage: python3 rollwide.py in.html out.html
- One wide photo with a camera on it, "Today's category" as a heading, one button, "Free entry • No minimum votes", Today's top photos, How to play. The vote bar is gone.
- Pictures are home-assets/roll/<theme>.webp, cut from his "Choose a category" tiles: Pets, Food, Travel, People (Love day), Anything (Scenery day). Nature is from his first picture; Festive from the festive card.
- RULE: a photo is in as soon as it is entered (was 20 votes on day one, 50 after). One switch: window.__frN. The page still opens by itself once a day on the Vote screen, after 20 votes."""
import sys, os, json, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* rollwide */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'home-assets/roll/')
pics = {k.capitalize(): 'data:image/webp;base64,' + base64.b64encode(open(D + k + '.webp', 'rb').read()).decode() for k in ('nature', 'pets', 'food', 'travel', 'love', 'scenery', 'festive')}
# ---- the rule
R("window.__frN = () => S.fr20 === window.__frD() ? 20 : 50;", "window.__frN = () => 0; /* rollwide: no minimum votes */")
R("inP = !!(S.mr && S.mr.lv === 1), ok = dv >= N && !inP,", "inP = !!(S.mr && S.mr.lv === 1), ok = dv >= Math.max(N, 20) && !inP,")
R("ok = (e.v || 0) >= (e.n || 50), rk = p ?", "ok = true, rk = p ?")
R("<br>🗳️ &nbsp;Vote ' + (window.__frN ? window.__frN() : 50) + ' times</span>'", "<br>🏆 &nbsp;Winners at 8 PM</span>'")
R("T = (window.__frN ? window.__frN() : 50), n = Math.min(T, window.__frDV()), ok = n >= T;", "inFr = !!(window.__frIn && window.__frIn()), T = 1, n = inFr ? 1 : 0, ok = inFr;")
R("t = (window.__frIn && window.__frIn() ? '📸 1/1 · ' : '📸 0/1 · ') + '🗳️ ' + n + '/' + T;", "t = inFr ? '📸 You’re in' : '📸 Enter free';")
R("Enter one photo in today’s category and cast 50 votes, free.", "Enter one photo in today’s category, free.")
R("Enter a photo and cast <b>50 votes</b> today, free.", "Enter a photo today, free.")
R(" Vote 50 times today to qualify.`", "`", 2)
# ---- the page
CAM = '<span class="rwd-cam"><svg viewBox="0 0 64 64" aria-hidden="true"><path d="M23 14h18l4 7h7a6 6 0 0 1 6 6v20a6 6 0 0 1-6 6H12a6 6 0 0 1-6-6V27a6 6 0 0 1 6-6h7z" fill="#fff"/><circle cx="32" cy="36" r="12.5" fill="#1B2B4A"/><path d="M32 29.5v13M25.5 36h13" stroke="#fff" stroke-width="4.2" stroke-linecap="round"/></svg></span>'
R("const main = document.createElement('div'); main.className = 'fc-main';", "f.classList.add('rwd'); const rwPic = w => `<img class=\"rwd-bg\" src=\"${(window.__rollPic || {})[c] || (window.__rollPic || {}).Nature}\" alt=\"\">" + CAM + "<b class=\"rwd-lb\">${w}</b>`, rwC = c === 'Nature' ? 'rwd-mid' : 'rwd-cor';\n    const main = document.createElement('div'); main.className = 'fc-main';")
R("""'<button type="button" class="fc-plus" aria-label="Add another photo"><span>+</span></button>'""", """`<button type="button" class="fc-plus ${rwC}">${rwPic(`Add another ${one1} photo`)}</button>`""")
R("nm.innerHTML = add ? `Add another ${one1} photo` :", "nm.style.visibility = add ? 'hidden' : ''; nm.innerHTML = add ? '&nbsp;' :")
R("""`<button type="button" class="fc-ph fc-no" aria-label="Add a photo"><span>+</span></button>`); nm.textContent =""", """`<button type="button" class="fc-ph fc-no ${rwC}">${rwPic(`Add your ${window.__frUsedUp && window.__frUsedUp() ? 'new ' : ''}${one1} photo`)}</button>`); nm.hidden = true; nm.textContent =""")
R('<div class="fc-ph"><img src="${inP.src}" alt="">', '<div class="fc-ph"><span class="rwd-f"><img class="rwd-z" src="${inP.src}" alt=""><img class="rwd-o" onload="this.naturalWidth>this.naturalHeight*1.2&&this.classList.add(&quot;ls&quot;)" src="${inP.src}" alt=""></span>')
R('`<img src="${B[at].querySelector(\'img\').src}" alt="">${MED(sc[at])}', '`<span class="rwd-f"><img class="rwd-z" src="${B[at].querySelector(\'img\').src}" alt=""><img class="rwd-o" onload="this.naturalWidth>this.naturalHeight*1.2&&this.classList.add(&quot;ls&quot;)" src="${B[at].querySelector(\'img\').src}" alt=""></span>${MED(sc[at])}')
a = s.index("    main.insertAdjacentHTML('beforeend', `<div class=\"sf-panel\"><h4>${qual"); b = s.index("\n", a); s = s[:a] + s[b + 1:]
R("(qual ? 'Keep voting' : 'Vote to qualify') : !th ?", "'Keep voting' : !th ?"); R("photo` : qual ? 'Enter free' : 'Vote to qualify'; main.appendChild(btn)", "photo` : 'Enter free'; main.appendChild(btn)")
R("btn.textContent = add ? 'Choose a photo' : t0;", "btn.textContent = add ? `Add a ${one1} photo` : t0;")
R("inP && qual ? 'You’re in tonight’s Free Roll' : qual ? 'Your votes are done' : 'Free entry once qualified';", "inP ? 'You’re in tonight’s Free Roll' : 'Free entry • No minimum votes';")
R("foot.innerHTML = '<button type=\"button\" class=\"fc-how\">How to play</button><button type=\"button\" class=\"fc-top\">Today’s top photos <em>›</em></button>';", "foot.innerHTML = '<button type=\"button\" class=\"fc-top\">Today’s top photos <em>›</em></button><button type=\"button\" class=\"fc-how\">How to play</button>';")
R("<li><i>🗳️</i>Cast ${FN} votes today to qualify</li><li><i>📷</i>Your ${one1} photo is then in, free. Each photo gets one go</li>", "<li><i>📷</i>Add a ${one1} photo, free. Each photo gets one go</li><li><i>❤️</i>Players vote on it until 8 PM</li>")
css = r'''
@ .sf-cat{display:flex!important;align-items:center;justify-content:center;gap:8px;margin:2px 0 11px!important;padding:0!important;background:none!important;box-shadow:none!important;font:900 22px/1.15 Fraunces,Georgia,serif!important;color:#0B1550!important;white-space:nowrap}
@ .sf-card{padding:8px 16px 0!important}
@ .fc-ph{width:100%!important;max-width:none!important;height:178px!important;margin:0!important;overflow:visible!important}
@ .fc-ph img,@ .fc-no,@ .fc-plus{border:4px solid #fff!important;border-radius:24px!important;box-sizing:border-box!important;box-shadow:0 0 0 1px rgba(180,140,60,.28),0 4px 10px rgba(90,60,10,.24)!important}
@ .fc-no,@ .fc-plus{position:relative!important;display:block!important;width:100%!important;height:100%!important;padding:0!important;background:#10224A!important;overflow:hidden!important;cursor:pointer} @ .fc-no{height:178px!important}
@ .rwd-bg.rwd-bg{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;object-fit:cover!important;object-position:50% 0!important;border:0!important;border-radius:0!important;box-shadow:none!important} @ .rwd-mid .rwd-bg.rwd-bg{object-position:50% 50%!important}
@ .rwd-f{position:absolute;inset:0;display:block;overflow:hidden;border:4px solid #fff;border-radius:24px;box-sizing:border-box;background:#10224A;box-shadow:0 0 0 1px rgba(180,140,60,.28),0 4px 10px rgba(90,60,10,.24)}
@ .rwd-f img.rwd-z.rwd-z,@ .rwd-f img.rwd-o.rwd-o{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;border:0!important;border-radius:0!important;box-shadow:none!important} @ .rwd-f img.rwd-z.rwd-z{object-fit:cover!important;filter:blur(12px) brightness(.82);transform:scale(1.15)} @ .rwd-f img.rwd-o.rwd-o{left:23%!important;width:54%!important;object-fit:cover!important;object-position:50% 45%!important} @ .rwd-f img.rwd-o.rwd-o.ls{left:0!important;width:100%!important}
@ .rwd-cor::after{content:"";position:absolute;left:0;right:0;bottom:0;height:46%;background:linear-gradient(transparent,rgba(8,16,40,.78))}
@ .fc-ph .rwd-cam{position:absolute!important;z-index:2;display:grid!important;place-items:center;width:62px;height:62px;border-radius:50%;background:#14233F;border:3px solid #fff;box-sizing:border-box;box-shadow:0 2px 6px rgba(0,0,20,.35);top:9px;right:12px} @ .rwd-cam svg{width:42px;height:42px;display:block;margin-top:-1px}
@ .rwd-mid .rwd-cam{width:80px;height:80px;top:49.5%;left:50%;right:auto;transform:translate(-50%,-50%)} @ .rwd-mid .rwd-cam svg{width:54px;height:54px}
@ .fc-ph .rwd-lb{position:absolute!important;z-index:2;left:8px;right:8px;bottom:14px;text-align:center;font:900 20px/1.1 "Nunito Sans",sans-serif!important;color:#fff!important;text-shadow:0 1px 2px rgba(0,0,30,.8),0 2px 8px rgba(0,0,30,.6);white-space:nowrap}
@ .rwd-mid .rwd-lb{bottom:9.5%}
@ .fc-ph .fc-ar{z-index:5;width:40px!important;height:40px!important;margin-top:-20px!important} @ .fc-ph .fc-ar.l{left:-9px!important} @ .fc-ph .fc-ar.r{right:-9px!important}
@ .fc-ph .sf-md{right:10px!important;bottom:-15px!important;z-index:4} @ .fc-ph .fc-ok{right:-5px!important;top:-7px!important;z-index:4} @ .fc-add .fc-dots{display:none!important}
@ .fc-main>.sf-h{margin:9px 0 9px!important;font-size:25px!important;min-height:28px} @ .fc-main>.sf-h[hidden]{display:none!important}
@ .fc-main>.sf-h[hidden]+.frp-eb{margin-top:17px!important}
@ .fc-main>.frp-eb{min-height:62px!important;font-size:27px!important;white-space:nowrap}
@ .fc-nt{margin:14px 0 0!important;font-size:16.5px!important}
@ .fc-ft{flex-direction:column!important;align-items:stretch!important;gap:0!important;margin-top:11px!important} @ .fc-top{flex:none!important;width:100%!important;min-height:48px!important;font-size:19px!important} @ .fc-how{align-self:center;min-height:42px!important;font-size:18px!important}
@ .frp-eb:active{transform:translateY(2px)}
%m (max-height:750px){@ .fc-ph{height:160px!important} @ .fc-no{height:182px!important} @ .sf-cat{margin-bottom:8px!important;font-size:21px!important} @ .fc-main>.sf-h[hidden]+.frp-eb{margin-top:13px!important} @ .fc-main>.sf-h{margin:6px 0!important;font-size:22px!important;min-height:24px} @ .fc-main>.frp-eb{min-height:56px!important;font-size:24px!important} @ .fc-nt{margin-top:11px!important;font-size:15.5px!important} @ .fc-ft{margin-top:8px!important} @ .fc-top{min-height:42px!important;font-size:17px!important} @ .fc-how{min-height:36px!important;font-size:16.5px!important}}
'''
P = 'html:is(#rwA1,#rwB1,#rwC1,#rwD1,#rwI1,#rwJ1,#rwM1,#rwO1,#rwQ1,#rwS1,#rwU1,html) body:is(#rwE1,#rwF1,#rwG1,#rwH1,#rwK1,#rwL1,#rwN1,#rwR1,#rwT1,#rwV1,body) #sheet .frp.sf.fc.rwd '
css = css.replace('@ .', P + '.').replace('%m', '@media')
i = s.rfind('</body>'); s = s[:i] + '<style>/* rollwide css */' + css + '</style>\n<script>window.__rollPic = ' + json.dumps(pics) + ';</script>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('rollwide ok')
