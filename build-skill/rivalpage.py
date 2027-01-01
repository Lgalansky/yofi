# rivalpage (Jan 1 2027, 17:26): one rival's photos, built from Larry's picture: "‹ Rivals" pill beside the tabs, face beside the title, one line,
#  bigger photos, an "Easiest" ribbon on the easiest photo, and "Guarded" with the guard dog (was "Can't be grabbed" + "Protected").
#  Usage: python3 rivalpage.py in.html out.html (after catpage.py)
import sys, base64, os
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
i = s.index("    return `<button class=\"rv-backlk\" data-rvt=\"rivals\">‹ Rivals</button><h2 class=\"rv-h top\">Raid"); j = s.index("  const mineFor = t =>", i)
s = s[:i] + r"""    const L = list.slice().sort((a, b) => a.sc - b.sc), ez = L.find(t => t.sc < 80 && !taken.includes(t.key)), dog = 'data:image/webp;base64,""" + base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'guard_shield.webp'), 'rb').read()).decode() + r"""'; /* rivalpage */ try { const bg = window.__mrBg && window.__mrBg(); document.documentElement.style.setProperty('--rkbg', bg ? `url("${bg}")` : 'none'); } catch (e) {}
    return `<div class="tv"><div class="tv-h">${av(h)}<span><h2>Grab from ${esc(rvName(h))}</h2><p>Beat a photo’s score to grab it.</p></span></div>
      ${L.map(t => { const safe = t.sc >= 80, mine = taken.includes(t.key); return `<button class="tv-c${safe ? ' safe' : mine ? ' got' : ''}" ${safe || mine ? 'disabled' : `data-tk="${t.key}"`}><img class="tv-p" src="${t.src}" alt="">${t === ez ? '<em>Easiest</em>' : ''}<span class="tv-n"><b>${esc(t.nm)}</b>${safe ? '' : mine ? '<small>You have it</small>' : `<small>${COIN} ${loot(t.sc)} coins</small>`}</span>${safe ? `<span class="tv-g"><img src="${dog}" alt="">Guarded</span>` : mine ? '' : '<i class="tv-b">Grab ›</i>'}</button>`; }).join('')}</div>`; }
""" + s[j:]
R("""<div class="gh-top"><button class="gh-bk" ${RV.tab === 'pick'""", """<div class="gh-top">${RV.tab === 'target' ? '<button class="tv-k" data-rvt="rivals"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>Rivals</button>' : ''}<button class="gh-bk" ${RV.tab === 'pick'""")
css = """
html body #studio#studio#studio:has(.tv){background:var(--rkbg) 50% 0/cover no-repeat #8FC4F5!important}
@ .gm:has(.tv){background:none!important;padding-top:14px!important}@ .gm:has(.tv)::before,@ .gm:has(.tv)::after{display:none!important}
@ .gh-top:has(.tv-k){gap:8px}@ .gh-top:has(.tv-k) .gh-bk{display:none}
@ .tv-k{display:flex;align-items:center;gap:6px;flex:none;height:44px;padding:0 14px 0 12px;border:0;border-radius:99px;background:linear-gradient(#2F55A0,#1D3A78);box-shadow:0 0 0 2px #F0C24B,0 4px 0 #C4932B;color:#fff;font:900 16px/1 "Nunito Sans",sans-serif}
@ .tv-k svg{width:19px;height:19px}
@ .gh-top:has(.tv-k) .gh-t button{font-size:17px;padding-left:6px;padding-right:6px}
@ .tv{margin:16px 0 12px}
@ .tv-h{display:flex;align-items:center;justify-content:center;gap:9px;margin:0 0 15px;text-align:left}
@ .tv-h .rv-av{flex:none;width:72px;height:72px;margin:0}@ .tv-h .rv-av img{width:100%;height:100%}
@ .tv-h h2{margin:0!important;font:900 28px/1.1 Fraunces,Georgia,serif!important;font-variation-settings:'opsz' 9!important;color:#0B1550!important;white-space:nowrap;text-shadow:0 0 7px #fff,0 0 3px #fff,0 0 14px rgba(255,255,255,.8)}
@ .tv-h p{margin:3px 0 0!important;font:900 15.5px/1.2 "Nunito Sans",sans-serif!important;color:#12357A!important;white-space:nowrap;text-shadow:0 0 6px #fff,0 0 3px #fff,0 0 12px #fff}
@ .tv-c{position:relative;display:flex;align-items:center;width:100%;min-height:114px;margin:0 0 10px;padding:8px 11px 8px 9px;border:0;border-radius:20px;background:#FFFBF1;box-shadow:inset 0 0 0 2px #F0CB6E,inset 0 0 0 3.5px #fff,0 4px 0 #E0B04A,0 7px 12px rgba(20,30,70,.16);color:#0B1550;text-align:left;opacity:1}
@ .tv-c:not(:disabled):active{transform:translateY(3px)}
@ .tv-p{flex:none;width:104px;height:98px;object-fit:cover;border-radius:14px;box-shadow:0 0 0 2px #fff,0 2px 5px rgba(20,30,70,.18)}
@ .tv-n{flex:1;min-width:0;padding:0 6px 0 12px}
@ .tv-n b{display:block;font:900 21.5px/1.12 Fraunces,Georgia,serif;font-variation-settings:'opsz' 9;color:#0B1550;text-wrap:balance}
@ .tv-n small{display:flex;align-items:center;gap:6px;margin-top:6px;font:900 17px/1.1 "Nunito Sans",sans-serif;color:#0B1550;white-space:nowrap}
@ .tv-n small .gm-coin{flex:none;width:21px;height:21px;margin:0}
@ .tv-b{flex:none;padding:11px 15px 12px;border-radius:99px;background:linear-gradient(#1F56B4,#0F3A8C);box-shadow:0 3px 0 #0A2A68;color:#fff;font:900 17px/1 "Nunito Sans",sans-serif;white-space:nowrap}
@ .tv-c em{position:absolute;left:3px;top:4px;z-index:2;padding:5px 15px 6px 12px;background:linear-gradient(#FFE27A,#F4B92B);color:#0B1550;font:900 14.5px/1.1 "Nunito Sans",sans-serif;font-style:normal;transform:rotate(-8deg);transform-origin:0 100%;clip-path:polygon(0 0,100% 0,calc(100% - 8px) 50%,100% 100%,0 100%);border-radius:5px 0 0 3px}
@ .tv-c.safe{min-height:98px;background:linear-gradient(#F1F5FF,#DFE9FE);box-shadow:inset 0 0 0 2px #A9C1F3,inset 0 0 0 3.5px #fff,0 4px 0 #8FAAE6,0 7px 12px rgba(20,30,70,.16)}
@ .tv-c.safe .tv-p{height:82px}
@ .tv-g{flex:none;display:flex;flex-direction:column;align-items:center;gap:2px;width:78px;font:900 15px/1.1 "Nunito Sans",sans-serif;color:#0B1550}
@ .tv-g img{width:54px;height:54px;object-fit:contain}
@ .tv-c.got .tv-p{filter:saturate(.5);opacity:.7}
@media (max-width:380px){@ .tv-n b{font-size:19px}@ .tv-p{width:92px}@ .tv-b{padding:10px 12px 11px;font-size:16px}@ .tv-h h2{font-size:25px}}
@media (max-height:740px){@ .tv{margin-top:10px}@ .tv-h{margin-bottom:11px}@ .tv-h .rv-av{width:58px;height:58px}@ .tv-c{min-height:94px;margin-bottom:9px}@ .tv-p{height:78px}@ .tv-c.safe{min-height:80px}@ .tv-c.safe .tv-p{height:64px}@ .tv-g img{width:38px;height:38px}}
""".replace('@ ', 'html body #studio#studio#studio#studio ')
k = s.rindex('</body>'); s = s[:k] + '<style>/* rivalpage css */' + css + '</style>' + s[k:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('rivalpage ok')
