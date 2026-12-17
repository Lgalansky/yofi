# Skill preview (Dec 17, user mock-up): Lucky Box / Mystery drop pop restyled.
#  - Purple ribbon with stars carries the reason ("3 right picks in a row!"), big chunky "LUCKY BOX!" (Lilita One,
#    yellow-to-gold fill, deep purple outline), "Tap a gift to win up to" + gold coin + "<top> coins" in plum.
#  - Three glossy gifts (teal, red, purple) with gold ribbons and a "?" tag, gently bobbing on a soft sunburst;
#    sparkles and confetti curls around the card; cream card with a gold frame.
#  - "Odds per gift" divider, then one column per prize: coin + "45 coins" over "60%".
#  - After a tap: the picked gift shakes, then shows coin + "+N"; the others show what they held (near miss),
#    then "Nice pick!" / "So close!" and a navy Collect button (collecting coins is free), as before.
# Same prizes and odds as before (amounts follow the vote multiplier). Mystery drop uses the same look.
# Usage: python3 build-skill/luckybox.py in.html out.html   (preview: after boxwait.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* luckybox */' in s: sys.exit('luckybox already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)

R('''c.innerHTML = `<div class="crbox lucky md" role="dialog" aria-modal="true" aria-labelledby="crT"><div class="cr-rays" aria-hidden="true"></div>
    <h2 id="crT">${kind === 3 ? 'Lucky box!' : 'Mystery drop!'}</h2><p class="lk-sub">${kind === 3 ? '3 right picks in a row!' : 'A bonus fell out of your vote'}</p>
    <p class="md-pk">Pick a box. One could hold <b>${top} coins</b>.</p>
    <div class="lk-boxes md3">${[0, 1, 2].map(k => `<button class="lk-box" data-b="${k}" aria-label="Box ${k + 1}">🎁</button>`).join('')}</div>
    <div id="mdArea"></div>
    <p class="md-odds">Each box: ${P.map(x => `${Math.round(x.w * 100)}% ${x.n} ${x.k === 'g' ? 'coins' : 'energy'}`).join(' · ')}</p></div>`;''',
'''const GIFT = (f, d) => `<svg class="lb-gift" viewBox="0 0 120 112" aria-hidden="true"><ellipse cx="60" cy="104" rx="40" ry="6" fill="#B07A10" opacity=".22"/><path d="M18 46l42-10 42 10v50l-42 12-42-12z" fill="${f}"/><path d="M60 108V56l42-10v50z" fill="${d}"/><path d="M14 40l46-11 46 11-46 13z" fill="${f}"/><path d="M14 40v10l46 13V53z" fill="${d}" opacity=".55"/><path d="M106 40v10L60 63V53z" fill="${d}"/><path d="M40 34.5l46 11v58l-12 3.5V56.5L28 45z" fill="#F5C232"/><path d="M74 56.5V107l12-3.5V45.5z" fill="#D99A14"/><path d="M55 30c-14-16-34-12-30 0 3 9 20 7 30 3zM65 30c14-16 34-12 30 0-3 9-20 7-30 3z" fill="#F7C93A" stroke="#C98A12" stroke-width="2"/><circle cx="60" cy="31" r="7" fill="#F2B52A" stroke="#C98A12" stroke-width="2"/><path d="M62 38q8 14 18 22" stroke="#C98A12" stroke-width="2" fill="none"/><g transform="rotate(-14 86 70)"><rect x="73" y="58" width="26" height="30" rx="5" fill="#FBE29A" stroke="#C98A12" stroke-width="2"/><text x="86" y="81" text-anchor="middle" font-family="Lilita One,Nunito Sans,sans-serif" font-size="20" fill="#6A1E4E">?</text></g><path d="M24 50q2-4 8-6" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".55" fill="none"/></svg>`;
  const GC = [['#1FC3B8', '#14928B'], ['#F0405E', '#B8263F'], ['#A05CF0', '#7537C2']];
  c.innerHTML = `<div class="crbox lucky md lb2" role="dialog" aria-modal="true" aria-labelledby="crT"><i class="lb-sp s1">✦</i><i class="lb-sp s2">✦</i><i class="lb-sp s3">✦</i><i class="lb-sp s4">✦</i><i class="lb-cf c1"></i><i class="lb-cf c2"></i><i class="lb-cf c3"></i>
    <div class="lb-rib"><span>★ ${kind === 3 ? '3 right picks in a row!' : 'A bonus fell out of your vote'} ★</span></div>
    <h2 id="crT" class="lb-t"><span class="lb-tx${kind === 3 ? '' : ' long'}" data-t="${kind === 3 ? 'LUCKY BOX!' : 'MYSTERY DROP!'}">${kind === 3 ? 'LUCKY BOX!' : 'MYSTERY DROP!'}</span></h2>
    <p class="lb-up">Tap a gift to win up to</p><p class="lb-top">${gemIcon('lb-gi')}<b>${top} coins</b></p>
    <div class="lk-boxes md3 lb-row">${[0, 1, 2].map(k => `<button class="lk-box lb-b g${k}" data-b="${k}" aria-label="Gift ${k + 1}">${GIFT(GC[k][0], GC[k][1])}</button>`).join('')}</div>
    <div id="mdArea"></div>
    <div class="lb-oh"><span>Odds per gift</span></div>
    <div class="lb-odds${P.length > 3 ? ' n4' : ''}">${P.map(x => `<div>${x.k === 'g' ? gemIcon('lb-oi') : '⚡'}<b>${x.n} ${x.k === 'g' ? 'coins' : 'energy'}</b><small>${Math.round(x.w * 100)}%</small></div>`).join('')}</div></div>`;''')
# revealed gift: coin + "+N"
R("const lab = x => x.k === 'g' ? `<b>+${x.n}</b><small>🟡 coins</small>` : `<b>+${x.n}</b><small>⚡ energy</small>`;",
  "const lab = x => x.k === 'g' ? `<span class=\"lb-rv\">${gemIcon('lb-rc')}<b>+${x.n}</b><small>coins</small></span>` : `<span class=\"lb-rv\"><b>+${x.n}</b><small>⚡ energy</small></span>`;")

CSS = """<style>/* luckybox */
html body #coach .crbox.lb2{position:relative;overflow:visible!important;max-width:380px;margin:0 auto;padding:54px 16px 18px!important;border-radius:30px!important;background:radial-gradient(120% 70% at 50% 52%,#FFF6DC 0,#FCEBCB 55%,#F7DDB6 100%)!important;border:5px solid #F2C14E!important;box-shadow:inset 0 0 0 2px #FFF3C4,0 0 0 2px #C98A12,0 12px 40px rgba(60,30,0,.45),0 0 60px rgba(255,200,60,.35)!important;text-align:center;color:#5A1A4A}
html body #coach .crbox.lb2::before{content:"";position:absolute;inset:0;border-radius:26px;background:repeating-conic-gradient(from 0deg at 50% 62%,rgba(255,255,255,.55) 0 6deg,transparent 6deg 18deg);-webkit-mask-image:radial-gradient(circle at 50% 62%,#000 0,transparent 62%);mask-image:radial-gradient(circle at 50% 62%,#000 0,transparent 62%);pointer-events:none}
html body #coach .crbox.lb2 .cr-rays{display:none}
html body #coach .crbox.lb2 > *{position:relative}
html body #coach .lb2 .lb-rib{position:absolute!important;left:50%;top:-26px;transform:translateX(-50%);width:max-content;max-width:108%;padding:10px 30px 12px;background:linear-gradient(#9B4DE0,#6B23B8);color:#fff;font:400 1.15rem/1 'Lilita One','Nunito Sans',sans-serif;letter-spacing:.01em;text-shadow:0 2px 0 #4A1180;border-radius:10px;box-shadow:0 4px 0 #4A1180,0 8px 16px rgba(60,10,100,.35);z-index:2;white-space:nowrap}
html body #coach .lb2 .lb-rib::before,html body #coach .lb2 .lb-rib::after{content:"";position:absolute;top:10px;width:26px;height:100%;background:#6B23B8;z-index:-1;clip-path:polygon(0 0,100% 0,100% 100%,0 100%,30% 50%)}
html body #coach .lb2 .lb-rib::before{left:-18px}html body #coach .lb2 .lb-rib::after{right:-18px;transform:scaleX(-1)}
html body #coach .lb2 .lb-rib span{color:#fff}
html body #coach .lb2 h2.lb-t{position:relative;margin:4px 0 2px!important;isolation:isolate;transform:rotate(-2deg);background:none!important;-webkit-text-fill-color:initial!important;color:#5A1450!important;text-shadow:none!important;-webkit-text-stroke:0!important;font:400 3.2rem/1 'Lilita One','Nunito Sans',sans-serif!important;text-transform:none!important}
html body #coach .lb2 .lb-tx{position:relative;display:inline-block;white-space:nowrap;font:400 3rem/1 'Lilita One','Nunito Sans',sans-serif;letter-spacing:.01em;background:linear-gradient(180deg,#FFF6A8 0%,#FFE14A 40%,#FFC21A 65%,#F29A00 100%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:transparent}
html body #coach .lb2 .lb-tx.long{font-size:2.3rem}
html body #coach .lb2 .lb-tx::before{white-space:nowrap;content:attr(data-t);position:absolute;left:0;top:0;z-index:-1;-webkit-text-fill-color:#5A1450;-webkit-text-stroke:10px #5A1450;text-shadow:0 6px 0 #3A0A34,0 10px 16px rgba(60,10,50,.35)}
html body #coach .lb2 .lb-up{margin:8px 0 0!important;font:900 1.15rem 'Nunito Sans',sans-serif!important;color:#6A1E4E!important}
html body #coach .lb2 .lb-top{display:flex;align-items:center;justify-content:center;gap:8px;margin:2px 0 6px!important}
html body #coach .lb2 .lb-top b{font:900 2.4rem/1 'Nunito Sans',sans-serif;color:#5A1450;letter-spacing:-.02em}
html body #coach .lb2 svg.lb-gi{width:46px!important;height:46px!important;filter:drop-shadow(0 3px 4px rgba(150,90,0,.35))}
html body #coach .lb2 .lb-row{display:flex!important;justify-content:center;gap:4px!important;margin:8px -6px 6px!important}
html body #coach .lb2 .lk-box.lb-b{flex:1;max-width:120px;aspect-ratio:auto!important;height:auto!important;padding:0!important;border:0!important;background:none!important;box-shadow:none!important;cursor:pointer;animation:lbBob 2.4s ease-in-out infinite}
html body #coach .lb2 .lk-box.g1{animation-delay:-.8s}html body #coach .lb2 .lk-box.g2{animation-delay:-1.6s}
@keyframes lbBob{0%,100%{transform:translateY(0) rotate(-2deg)}50%{transform:translateY(-6px) rotate(2deg)}}
html body #coach .lb2 .lk-box.lb-b:disabled{animation:none}
html body #coach .lb2 .lb-gift{display:block;width:100%;height:auto;filter:drop-shadow(0 6px 8px rgba(120,70,0,.25))}
html body #coach .lb2 .lk-box.mine,html body #coach .lb2 .lk-box.other{min-height:96px;display:grid;place-items:center;border-radius:20px!important;animation:none}
html body #coach .lb2 .lk-box.mine{background:linear-gradient(#FFF3C4,#FFE08A)!important;box-shadow:0 0 0 3px #F2C14E,0 6px 16px rgba(200,140,0,.35)!important}
html body #coach .lb2 .lk-box.other{background:rgba(255,255,255,.6)!important;box-shadow:inset 0 0 0 2px #E6CFA0!important;opacity:.85}
html body #coach .lb2 .lb-rv{display:flex;flex-direction:column;align-items:center;gap:2px;color:#5A1450!important}
html body #coach .lb2 .lb-rv b{font:900 1.7rem/1 'Nunito Sans',sans-serif!important;color:#5A1450!important;-webkit-text-fill-color:#5A1450!important;opacity:1!important}
html body #coach .lb2 .lb-rv small{font:800 .8rem 'Nunito Sans',sans-serif!important;color:#7A4A6A!important;opacity:1!important}
html body #coach .lb2 svg.lb-rc{width:30px!important;height:30px!important}
html body #coach .lb2 #mdArea .lk-res{margin:6px 0 8px;font:900 1.1rem 'Nunito Sans',sans-serif;color:#5A1450}
html body #coach .lb2 #mdArea .bt-cta{display:block;width:100%;min-height:54px;border:0;border-radius:99px;background:linear-gradient(180deg,#3E66B0,#2D4E86)!important;box-shadow:0 4px 0 #1C3563!important;color:#fff!important;font:900 1.2rem 'Nunito Sans',sans-serif!important}
html body #coach .lb2 .lb-oh{display:flex;align-items:center;gap:12px;margin:12px 4px 6px}
html body #coach .lb2 .lb-oh::before,html body #coach .lb2 .lb-oh::after{content:"";flex:1;height:2px;background:#7A2A62;opacity:.7}
html body #coach .lb2 .lb-oh span{font:900 1.05rem 'Nunito Sans',sans-serif;color:#6A1E4E}
html body #coach .lb2 .lb-odds{display:flex}
html body #coach .lb2 .lb-odds > div{flex:1;display:grid;grid-template-columns:auto auto;justify-content:center;align-items:center;column-gap:5px;padding:2px 2px;border-left:2px solid rgba(122,42,98,.25)}
html body #coach .lb2 .lb-odds > div:first-child{border-left:0}
html body #coach .lb2 .lb-odds b{font:900 1.02rem/1.15 'Nunito Sans',sans-serif;color:#3A0A34;white-space:nowrap}
html body #coach .lb2 .lb-odds small{grid-column:1/-1;font:700 1.05rem 'Nunito Sans',sans-serif;color:#3A0A34}
html body #coach .lb2 .lb-odds.n4{flex-wrap:wrap;row-gap:8px}
html body #coach .lb2 .lb-odds.n4 > div{flex:0 0 50%;border-left:0}
html body #coach .lb2 .lb-odds.n4 > div:nth-child(even){border-left:2px solid rgba(122,42,98,.25)}
html body #coach .lb2 svg.lb-oi{width:24px!important;height:24px!important}
html body #coach .lb2 .lb-sp{position:absolute!important;font-style:normal;color:#F5C232;text-shadow:0 0 8px rgba(255,220,90,.8);pointer-events:none;animation:lbTw 1.8s ease-in-out infinite}
html body #coach .lb2 .lb-sp.s1{left:-8px;top:40px;font-size:1.6rem}html body #coach .lb2 .lb-sp.s2{right:-6px;top:70px;font-size:1.3rem;animation-delay:-.6s}
html body #coach .lb2 .lb-sp.s3{left:14px;top:150px;font-size:1.1rem;animation-delay:-1.1s}html body #coach .lb2 .lb-sp.s4{right:20px;top:-34px;font-size:1rem;animation-delay:-.3s}
@keyframes lbTw{0%,100%{opacity:.4;transform:scale(.8)}50%{opacity:1;transform:scale(1.15)}}
html body #coach .lb2 .lb-cf{position:absolute!important;width:22px;height:10px;border-radius:10px;border:4px solid;border-color:#F0405E transparent transparent;pointer-events:none}
html body #coach .lb2 .lb-cf.c1{left:-12px;top:120px;transform:rotate(40deg)}html body #coach .lb2 .lb-cf.c2{right:-10px;top:130px;border-top-color:#1FC3B8;transform:rotate(-30deg)}html body #coach .lb2 .lb-cf.c3{right:4px;top:190px;transform:rotate(20deg)}
@media (prefers-reduced-motion:reduce){html body #coach .lb2 .lk-box.lb-b,html body #coach .lb2 .lb-sp{animation:none}}
</style>
"""
i = s.rfind('</body>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('luckybox ok')
