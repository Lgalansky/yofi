"""One pop for the "New photo" mission (Dec 25, 23:54, user: "New photo pop needs Improvment"). Runs last, after slotall.py.
usage: python3 newphoto.py in.html out.html
- The camera lands on the reels, then the user's own "Add your photo" design opens once, with "Next mission!" on the ribbon and what the photo earns. Before: a camera pop, then the same ask again."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* newphoto */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("function gamePop(k) { const P = k.pop;", "function gamePop(k) { const P = k.pop; /* newphoto */ if (k.ph && window.__addPop) { const d = window.__addPop({ mis: k.rw, coin: COIN, keep: vote }); if (d) return; }")
R("pop({ title: 'Add your photo', small: '', big: '', line: '', fan: ['travel', 'pets', 'food'].map(x => MWA[x]), body: `<h3 class=\"ay-h\">Any photo counts.</h3><p class=\"ay-s\">Earn coins every time someone votes for it.</p>${ayWeek()}`",
  "const NC = `<span class=\"npk\">${o.coin || ''}</span>`; pop({ title: o.mis ? 'Next mission!' : 'Add your photo', small: '', big: '', line: '', fan: ['travel', 'pets', 'food'].map(x => MWA[x]), body: o.mis ? `<h3 class=\"ay-h\">Add a new photo</h3><p class=\"ay-s\">Any photo counts.</p><div class=\"npm\"><span><b>${NC}+${o.mis}</b><small>when you add it</small></span><span><b>${NC}+${GAL.BASE}</b><small>every vote it gets</small></span></div>` : `<h3 class=\"ay-h\">Any photo counts.</h3><p class=\"ay-s\">Earn coins every time someone votes for it.</p>${ayWeek()}`")
R("band.innerHTML = ''; band.appendChild(d.querySelector('.tp-f'));", "band.innerHTML = ''; band.appendChild(d.querySelector('.tp-f')); if (o.mis) { d.classList.add('npx'); d.setAttribute('aria-label', 'Next mission: add a new photo'); const f = d.querySelector('.tp-f'), m = f.querySelector('img.m'); d.classList.add('npf'); if (m) { m.src = (window.__MRA || {}).tcam || m.src; m.outerHTML = `<button type=\"button\" class=\"npc\" aria-label=\"Choose my photo\"><img src=\"${m.src}\" alt=\"\"></button>`; } f.querySelectorAll('img.a,img.c').forEach(e => e.remove()); f.querySelector('.npc').onclick = () => d.querySelector('.tp-b').click(); }")
css = r'''
@ #dp.ay.npx .npm{display:grid;grid-template-columns:1fr 1fr;background:#D3E8FD;border:2px solid #1673EA;border-radius:20px;margin:4px 0 18px;padding:15px 0 14px}
@ #dp.ay.npx .npm span{display:flex;flex-direction:column;align-items:center;gap:4px}
@ #dp.ay.npx .npm span+span{border-left:1.5px solid #5FB0F5}
@ #dp.ay.npx .npm b{display:flex;align-items:center;gap:7px;font:900 34px/1 Fraunces,Georgia,serif;color:#0B1550}
@ #dp.ay.npx .npm .gm-coin{width:32px;height:32px;flex:none}
@ #dp.ay.npx .npk{display:inline-block!important;width:38px;height:38px;border:0!important;flex:none}
@ #dp.ay.npx .npk>*{display:grid!important;place-items:center!important;width:100%!important;height:100%!important;font-size:22px!important;line-height:1!important;padding:0!important}
@ #dp.ay.npx .npm small{font:800 15.5px/1.2 Nunito Sans,sans-serif;color:#0B1550}
@ #dp.ay.npx .ay-h .gm-coin{width:26px;height:26px;vertical-align:-4px}
@ #dp.ay.npf{background:rgba(8,16,48,.92)!important}
@ #dp.ay.npf .dp-in,@ #dp.ay.npf .dpc-in,@ #dp.ay.npf .tp,@ #dp.ay.npf .dpc-band,@ #dp.ay.npf .dpc-c{background:none!important;border-color:transparent!important;box-shadow:none!important}
@ #dp.ay.npf .dpc-band{height:auto!important;overflow:visible!important}
@ #dp.ay.npf .tp-f{height:210px!important;margin-top:8px!important}
@ #dp.ay.npf .npc{position:absolute;left:50%;top:14px;width:176px;height:176px;margin-left:-88px;padding:0;border:7px solid #fff;border-radius:38px;overflow:hidden;background:#8FC6FF;box-shadow:0 0 26px 12px rgba(255,226,122,.95),0 0 80px 36px rgba(255,214,74,.45);animation:npP 1.6s ease-in-out infinite}
@ #dp.ay.npf .npc img{position:static!important;width:100%!important;height:100%!important;margin:0!important;border:0!important;border-radius:0!important;transform:none!important;box-shadow:none!important;object-fit:cover}
@ #dp.ay.npf .ay-h{color:#fff!important;font-size:34px!important;text-shadow:0 3px 0 rgba(5,12,45,.6)}
@ #dp.ay.npf .ay-s{color:#fff!important;font-size:18px!important}
@ #dp.ay.npf .npm{background:none;border:0;margin:2px 0 20px;padding:4px 0}
@ #dp.ay.npf .npm b{color:#FFD84A;font-size:40px;text-shadow:0 3px 0 rgba(5,12,45,.6)}
@ #dp.ay.npf .npm small{color:#fff;font-size:16px}
@ #dp.ay.npf .npm span+span{border-left:1.5px solid rgba(255,255,255,.35)}
%k npP{50%{transform:scale(1.05)}}
'''
P = 'html:is(#npA,#npB,#npC,#npD,#npI,#npJ,html) body:is(#npE,#npF,#npG,#npH,#npK,#npL,body) '
css = css.replace('%k', '@keyframes').replace('%m', '@media').replace('@ #', P + '#')
i = s.rfind('</body>'); s = s[:i] + '<style>/* newphoto css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('newphoto ok')
