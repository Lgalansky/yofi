"""\"My Duel Cards\" pop from Larry's picture (Dec 26, 22:29). Runs last, after weaponicon.py.
usage: python3 mycards.py in.html out.html
- Name: Duel Cards, not weapons. His new gold-framed art (assets/duelcard_*.webp) replaces the earlier cut everywhere: this pop, the Vote icon, packs and the duel, so a card always looks the same.
- With no cards left, or before Paris is done, the line and the button change to match."""
import sys, os, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* mycards */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
im = lambda f: 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(A, f), 'rb').read()).decode()
for k in ('psn', 'rev'): R(im(f'duel_{k}.webp'), im(f'duelcard_{k}.webp'))
i = s.index("window.__wpn = () => {"); j = s.index("window.__DC = (() => {", i)
s = s[:i] + r"""/* mycards */ window.__wpn = () => { const old = document.getElementById('wpn'); if (old) old.remove(); const D = window.__DC, b = D.bag(), open = (window.__mrOpen ? window.__mrOpen() : 0) >= 1, has = (b.psn || 0) + (b.rev || 0) > 0, go = open && has, d = document.createElement('div'); d.id = 'wpn'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-label', 'My Duel Cards');
  const st = '<svg class="ms" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 0Q22 18 40 20Q22 22 20 40Q18 22 0 20Q18 18 20 0z" fill="#FFB81C"/><path d="M20 7Q21 19 33 20Q21 21 20 33" fill="#FFE58A"/></svg>';
  const c = (k, t) => `<div class="mc ${k}${b[k] ? '' : ' no'}"><span>${D.card(k)}<u>×${b[k] || 0}</u></span><p>${t}</p></div>`;
  d.innerHTML = `<div class="mi"><button type="button" class="mx" aria-label="Close">✕</button><h3>${st}<span>My Duel Cards</span>${st}</h3><p class="mt"><img src="${D.IM.co}" alt="">${go ? 'Use these in coin Photo Duels.' : has ? 'Finish Paris to use these.' : 'Win more in card packs.'}</p><div class="mg">${c('psn', 'Your rival loses<b class="v3">3 votes.</b>')}${c('rev', 'Send <b>Poison</b> back to your rival.')}</div><button type="button" class="mb"><span>${go ? 'Play Photo Duel' : 'Keep voting'}</span>${go ? '<svg viewBox="0 0 20 32" aria-hidden="true"><path d="M4 4l12 12L4 28" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>' : ''}</button>${go ? '<button type="button" class="ml">Keep voting</button>' : ''}</div>`;
  const x = () => d.remove(); d.onclick = e => { if (e.target === d) x(); }; d.querySelector('.mx').onclick = x; const l = d.querySelector('.ml'); if (l) l.onclick = x; d.querySelector('.mb').onclick = () => { x(); if (go) { window.__dxCur = 'gems'; window.__h2hMe = null; window.__toDuel('h2h'); } }; document.getElementById('shell').appendChild(d); };
""" + s[j:]
R("`My weapons, ${n} card${n === '1' ? '' : 's'}`", "`My Duel Cards, ${n}`")
css = r'''
@ #wpn{background:rgba(20,38,112,.72);backdrop-filter:blur(3px);-webkit-backdrop-filter:blur(3px);padding:12px}
@ #wpn .mi{position:relative;width:100%;max-width:408px;box-sizing:border-box;padding:30px 20px 22px;border-radius:34px;background:linear-gradient(#FFF8EA,#FDEEDA);border:3px solid #E9A92A;box-shadow:inset 0 0 0 2px #FFE7A6,0 16px 44px rgba(0,10,60,.5);text-align:center;color:#0B1550;animation:wpI .3s cubic-bezier(.2,1.3,.4,1)}
@ #wpn .mi h3{display:flex;align-items:center;justify-content:center;gap:9px;margin:0;font:900 37px/1 Fraunces,Georgia,serif;letter-spacing:-.01em;color:#0B1550;white-space:nowrap} @ #wpn .ms{width:21px;height:21px;flex:none}
@ #wpn .mt{display:flex;align-items:center;justify-content:center;gap:9px;margin:12px 0 0;font:800 18.5px/1.2 Nunito Sans,sans-serif;color:#0B1550} @ #wpn .mt img{width:30px;height:auto}
@ #wpn .mg,@ #wpn .mc{background:none!important;border:0!important;box-shadow:none!important;padding:0!important} @ #wpn .mg{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:24px -4px 0} @ #wpn .mc>span{position:relative;display:block;width:94%;margin:0 auto} @ #wpn .mc.psn>span{transform:rotate(-5.5deg)} @ #wpn .mc.rev>span{transform:rotate(5.5deg) translateY(2px)}
@ #wpn .mc .dcc{display:block!important;width:100%!important;height:auto!important;aspect-ratio:378/484;transform:none!important} @ #wpn .mc .dcc img{filter:drop-shadow(0 6px 8px rgba(70,40,0,.35))!important} @ #wpn .mc.no .dcc{filter:grayscale(.8);opacity:.55}
@ #wpn .mc u{position:absolute;right:-9px;top:-13px;display:grid;place-items:center;width:47px;height:47px;border-radius:50%;background:linear-gradient(#FFE24A,#FFC41F);box-shadow:inset 0 -3px 0 #F09A10,0 3px 6px rgba(60,30,0,.35);text-decoration:none;font:900 22px/1 Fraunces,Georgia,serif;color:#0B1550} @ #wpn .mc.psn u{transform:rotate(3deg)} @ #wpn .mc.rev u{transform:rotate(2deg)}
@ #wpn .mc p{margin:22px 0 0;font:800 18.5px/1.32 Nunito Sans,sans-serif;color:#0B1550;text-align:center;text-wrap:balance} @ #wpn .mc p b{font-weight:900;color:#4A0C9C} @ #wpn .mc p .v3{display:block;font-size:28px;line-height:1.1;color:#0B5A17}
@ #wpn .mb{position:relative;display:grid;place-items:center;width:100%;height:64px;margin:24px 0 0;padding:0;border:0;border-radius:32px;background:linear-gradient(#3F86FF,#0D49EE 45%,#0A3FE0);box-shadow:0 5px 0 #0A2A9C,inset 0 3px 0 rgba(255,255,255,.4),0 9px 14px rgba(10,40,140,.3);color:#fff;font:900 29px/1 Fraunces,Georgia,serif;text-shadow:0 2px 2px rgba(0,10,70,.45)} @ #wpn .mb:active{transform:translateY(3px)} @ #wpn .mb svg{position:absolute;right:28px;top:50%;width:13px;height:auto;transform:translateY(-50%)}
@ #wpn .ml{display:block;margin:18px auto 0;padding:4px 14px;border:0;background:none;color:#0D49E0;font:900 20px/1.2 Nunito Sans,sans-serif} @ #wpn .mx{position:absolute;right:-3px;top:-13px;z-index:2;width:44px;height:44px;padding:0;border:0;border-radius:50%;background:linear-gradient(#fff,#F6EBDA);color:#0B1550;font:900 22px/1 Nunito Sans,sans-serif;box-shadow:0 4px 10px rgba(0,10,60,.45)}
%m (max-width:400px){ @ #wpn .mi h3{font-size:33px} @ #wpn .mt,@ #wpn .mc p{font-size:17px} @ #wpn .mb{height:58px;font-size:26px} @ #wpn .mi{padding:26px 16px 18px} @ #wpn .mg{margin-top:20px} @ #wpn .mc p{margin-top:18px} @ #wpn .mb{margin-top:18px} }
'''
P = 'html:is(#mcA,#mcB,#mcC,#mcD,#mcI,#mcJ,#mcM,html) body:is(#mcE,#mcF,#mcG,#mcH,#mcK,#mcL,#mcN,body) '
css = css.replace('%m', '@media').replace('@ #', P + '#')
i = s.rfind('</body>'); s = s[:i] + '<style>/* mycards css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('mycards ok')
