"""Not enough coins: "1,140 coins to go!" pop-up, built to Larry's picture (Dec 30, 10:43). Runs last, after improveall.py.
usage: python3 coinstogo.py in.html out.html
- Replaces the "Keep voting!" pop-up everywhere coins are short: puppy and coins (togo-art/), coins to go, a bar with have / price, two photos, "Pick the winner to earn 10+ coins", "Keep voting" with an arrow, close button."""
import sys, os, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* coinstogo */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'togo-art')
B = lambda n: 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(D, n), 'rb').read()).decode()
i = s.index('c.innerHTML = `<div class="cpx" role="dialog"'); e = 'Coins can only be earned by voting.</p></div></div>`;'; j = s.index(e, i) + len(e); assert j - i < 2500 and s.count(e) == 1
s = s[:i] + r"""/* coinstogo */ const have = Math.floor(S.gems || 0), tot = have + n, F = v => v.toLocaleString('en-US'), A = window.__ctgA;
    c.innerHTML = `<div class="ctg" role="dialog" aria-modal="true" aria-labelledby="cpxT"><div class="ctg-card">
      <img class="ctg-pup" src="${A.pup}" alt=""><button class="ctg-x" id="cpxX" aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/></svg></button>
      <h2 id="cpxT">${n ? `<b class="${n > 9999 ? 'xl' : ''}">${F(n)}</b> coin${n === 1 ? '' : 's'} to go!` : 'Need more coins?'}</h2>
      ${n ? `<div class="ctg-bar"><i style="width:${Math.max(7, Math.min(96, have / tot * 100))}%"></i><img src="${A.big}" alt=""></div><p class="ctg-n">${F(have)} / ${F(tot)} coins</p>` : ''}
      <img class="ctg-pics" src="${A.pics}" alt="Two photos, one picked">
      <p class="ctg-t">Pick the winner to earn</p><p class="ctg-e">${bonus}+ coins<img src="${A.few}" alt=""></p>
      <button class="ctg-go" id="cpxGo">Keep voting<svg viewBox="0 0 30 24" aria-hidden="true"><path d="M3 12h23M17 3.500l9 8.500-9 8.500" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div></div>`;""" + s[j:]
P = "html:is(#cgA,#cgB,#cgC,#cgD,#cgE,#cgF,#cgG,#cgH,#cgQ,#cgR,html) body:is(#cgI,#cgJ,#cgK,#cgL,#cgM,#cgN,#cgO,#cgP,#cgS,body) #coach"
CSS = """@:has(.ctg){background:rgba(12,24,84,.86)!important;padding:0!important}
@ .ctg{--u:calc(min(100vw,430px,(100dvh - 40px)*.69)/941);position:relative;width:calc(var(--u)*941);margin:auto;padding-top:calc(var(--u)*200)}
@ .ctg-card{position:relative;box-sizing:border-box;width:calc(var(--u)*868);margin:0 auto;padding:calc(var(--u)*62) calc(var(--u)*44) calc(var(--u)*30);border:calc(var(--u)*13) solid #FFC02B;border-radius:calc(var(--u)*82);background:radial-gradient(circle at 50% 45%,#FFF7E8,#FEF4E2 60%,#FEF1D9);box-shadow:inset 0 0 0 calc(var(--u)*3) #DE9614,0 0 0 calc(var(--u)*3) #C97F0C,0 14px 30px rgba(0,0,0,.4);text-align:center;animation:ctgC .4s cubic-bezier(.3,1.4,.5,1) both}
@ .ctg-pup{position:absolute;left:calc(var(--u)*60);top:calc(var(--u)*-251);width:calc(var(--u)*680);max-width:none;height:auto;pointer-events:none;transform-origin:50% 100%;animation:ctgP .5s .15s cubic-bezier(.3,1.5,.5,1) both}
@ .ctg-x{position:absolute;right:calc(var(--u)*3);top:calc(var(--u)*-50);display:grid;place-items:center;width:calc(var(--u)*98);height:calc(var(--u)*98);min-height:0;margin:0;padding:0;border:calc(var(--u)*7) solid #FFC02B;border-radius:50%;background:linear-gradient(#1C4FC4,#0A2480);box-shadow:0 3px 6px rgba(0,0,0,.35);cursor:pointer}
@ .ctg-x svg{width:calc(var(--u)*54);height:calc(var(--u)*54)}
@ .ctg h2{margin:0 calc(var(--u)*-30)!important;padding:0!important;text-indent:0!important;max-width:none!important;text-align:center!important;font:900 calc(var(--u)*71)/1.1 Fraunces,Georgia,serif!important;color:#121C4E!important;white-space:nowrap;text-shadow:none!important;font-variation-settings:'opsz' 9!important}
@ .ctg h2 b{font-size:calc(var(--u)*101);color:#0B35C9;font-weight:900}
@ .ctg h2 b.xl{font-size:calc(var(--u)*84)}
@ .ctg-bar{position:relative;box-sizing:border-box;width:calc(var(--u)*690);height:calc(var(--u)*80);margin:calc(var(--u)*14) auto 0;padding:calc(var(--u)*10);border-radius:99px;background:linear-gradient(#A5D6FB,#BFE4FE);box-shadow:inset 0 0 0 calc(var(--u)*5) #D8EEFF,inset 0 4px 5px rgba(30,90,170,.25)}
@ .ctg-bar i{display:block;height:100%;border-radius:99px;background:linear-gradient(#2C82FF,#0A55F2 60%,#0846D2);box-shadow:inset 0 2px 1px rgba(255,255,255,.5);transform-origin:0 50%;animation:ctgB .7s .35s ease-out both}
@ .ctg-bar img{position:absolute;right:calc(var(--u)*-24);top:50%;width:calc(var(--u)*112);max-width:none;height:auto;transform:translateY(-50%)}
@ .ctg-n{margin:calc(var(--u)*12) 0 0!important;font:900 calc(var(--u)*43)/1.2 Fraunces,Georgia,serif!important;color:#121C4E!important;font-variation-settings:'opsz' 9!important}
@ .ctg-pics{display:block;width:calc(var(--u)*685);max-width:none;height:auto;margin:calc(var(--u)*8) auto calc(var(--u)*-2)}
@ .ctg-t{margin:0!important;font:900 calc(var(--u)*52)/1.1 "Nunito Sans",sans-serif!important;color:#121C4E!important}
@ .ctg-e{display:flex;align-items:center;justify-content:center;gap:calc(var(--u)*8);margin:0 0 calc(var(--u)*18)!important;font:900 calc(var(--u)*88)/1.1 Fraunces,Georgia,serif!important;color:#0B35C9!important;font-variation-settings:'opsz' 9!important}
@ .ctg-e img{width:calc(var(--u)*148);height:auto}
@ .ctg-go{display:flex!important;align-items:center;justify-content:center;gap:calc(var(--u)*24);width:calc(var(--u)*748)!important;height:calc(var(--u)*138)!important;margin:0 auto calc(var(--u)*8)!important;padding:0 0 calc(var(--u)*6)!important;border:0!important;border-radius:99px!important;background:linear-gradient(#2F7BFF,#0F4FE8 50%,#0838BE)!important;box-shadow:inset 0 2px 0 rgba(255,255,255,.45),inset 0 -4px 0 #062A94,0 4px 0 #062A94,0 9px 14px rgba(8,30,110,.3)!important;font:900 calc(var(--u)*64)/1 Fraunces,Georgia,serif!important;font-variation-settings:'opsz' 9!important;color:#fff!important;text-shadow:0 2px 0 rgba(4,20,90,.55)!important;cursor:pointer}
@ .ctg-go:active{transform:translateY(2px)}
@ .ctg-go svg{width:calc(var(--u)*62);height:calc(var(--u)*50)}
@keyframes ctgC{0%{transform:scale(.85);opacity:0}}
@keyframes ctgP{0%{transform:translateY(calc(var(--u)*60)) scale(.9);opacity:0}}
@keyframes ctgB{0%{transform:scaleX(0)}}
@media (prefers-reduced-motion:reduce){@ .ctg *{animation:none!important}}
"""
out = [l.replace('{@ ', '{' + P + ' ') if l.startswith('@media') else (P + l[1:] if l[:2] in ('@ ', '@:') else l) for l in CSS.split('\n')]
i = s.rfind('</body>'); s = s[:i] + '<style>/* coinstogo */\n' + '\n'.join(out) + '</style>\n<script>window.__ctgA = {' + ', '.join(f'{n}: "{B(n + ".webp")}"' for n in ('pup', 'pics', 'few', 'big')) + '};</script>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('coinstogo ok')
