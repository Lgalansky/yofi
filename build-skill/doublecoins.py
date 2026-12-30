"""Double Coins pop-up after collecting the jar, built to Larry's picture (Dec 30, 10:29). Runs last, after jarnudge.py.
usage: python3 doublecoins.py in.html out.html
- Replaces "2x coins is on!": gold-edged ribbon "Double Coins!", his artwork (doublecoins-art/), "Next 20 votes", one line, "Start voting" with an arrow, a close button, and a "+310 coins from your Photo Bank" pill at the top."""
import sys, os, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* doublecoins */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'doublecoins-art')
B = lambda n: 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(D, n), 'rb').read()).decode()
a = "const b = document.querySelector('#coach .crbox'); b.classList.add('jc-pop'); const cw = b.querySelector('.cr-crown'); if (cw) cw.remove();"
i = s.index(a); assert s.count(a) == 1; j = s.index("coins from your Photo Bank</span>`;", i) + len("coins from your Photo Bank</span>`;"); assert j - i < 600
s = s[:i] + r"""/* doublecoins */ const co = $('#coach'), go = $('#crGo').onclick;
        co.innerHTML = `<div class="dbc" role="dialog" aria-modal="true" aria-labelledby="crT"><div class="dbc-got"><img src="${window.__dbcA.s}" alt=""><b>+${got.toLocaleString()} coins from your Photo Bank</b><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#3FA9FF"/><path d="M6.500 12.500l3.700 3.700 7.300-7.700" fill="none" stroke="#fff" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
          <div class="dbc-card"><img class="dbc-art" src="${window.__dbcA.a}" alt="Two photos and a 2× coin">
          <svg class="dbc-rib" viewBox="0 0 900 250" aria-hidden="true"><defs><linearGradient id="dbcG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1D62FF"/><stop offset=".5" stop-color="#0B49E6"/><stop offset="1" stop-color="#0A35BE"/></linearGradient><linearGradient id="dbcE" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE68A"/><stop offset="1" stop-color="#F0A81A"/></linearGradient><path id="dbcP" d="M120 157Q450 62 780 157"/></defs>
            <g stroke="url(#dbcE)" stroke-width="6" stroke-linejoin="round"><path d="M96 84L12 118 50 164 28 238 184 200V150Z" fill="#0A3CCB"/><path d="M804 84l84 34-38 46 22 74-156-38v-50Z" fill="#0A3CCB"/><path d="M118 186l66 14v-40Z" fill="#06238A"/><path d="M782 186l-66 14v-40Z" fill="#06238A"/><path d="M90 66Q450-54 810 66L782 188Q450 82 118 188Z" fill="url(#dbcG)"/></g><path d="M100 72Q450-42 800 72l-3 13Q450-26 103 85Z" fill="#fff" opacity=".2"/>
            <g font-family="Fraunces,Georgia,serif" font-weight="900" font-size="85" text-anchor="middle" style="font-variation-settings:'opsz' 9"><text fill="#04206F" opacity=".6" dy="6"><textPath href="#dbcP" startOffset="50%">Double Coins!</textPath></text><text fill="#fff"><textPath href="#dbcP" startOffset="50%">Double Coins!</textPath></text></g></svg>
          <button class="dbc-x" aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/></svg></button>
          <h2 id="crT">Next ${S.boostN} votes</h2><p>Earn double coins for every correct pick.</p>
          <button class="dbc-go" id="crGo">Start voting<svg viewBox="0 0 30 24" aria-hidden="true"><path d="M3 12h23M17 3.500l9 8.500-9 8.500" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div></div>`;
        $('#crGo').onclick = go; co.querySelector('.dbc-x').onclick = go;""" + s[j:]
P = "html:is(#dbA,#dbB,#dbC,#dbD,#dbE,#dbF,#dbG,#dbH,#dbQ,#dbR,html) body:is(#dbI,#dbJ,#dbK,#dbL,#dbM,#dbN,#dbO,#dbP,#dbS,body) #coach"
CSS = """@:has(.dbc){background:rgba(12,24,84,.86)!important;padding:0!important}
@ .dbc{top:-14px;--u:calc(min(100vw,430px,(100dvh - 70px)*.66)/941);position:relative;display:flex;flex-direction:column;align-items:center;gap:calc(var(--u)*232);width:calc(var(--u)*941);margin:auto;animation:none}
@ .dbc-got{display:flex;align-items:center;gap:calc(var(--u)*20);height:calc(var(--u)*80);box-sizing:border-box;padding:0 calc(var(--u)*22) 0 calc(var(--u)*24);border-radius:99px;background:linear-gradient(#101F66,#060F3E);box-shadow:inset 0 0 0 calc(var(--u)*4) #4A6BD6,0 6px 14px rgba(0,0,0,.35);animation:dbcD .4s .15s cubic-bezier(.3,1.5,.5,1) both}
@ .dbc-got b{font:900 calc(var(--u)*35)/1 "Nunito Sans",sans-serif;color:#fff;white-space:nowrap}
@ .dbc-got img{width:calc(var(--u)*64);height:auto}
@ .dbc-got svg{width:calc(var(--u)*48);height:calc(var(--u)*48)}
@ .dbc-card{position:relative;box-sizing:border-box;width:calc(var(--u)*902);padding:calc(var(--u)*34) calc(var(--u)*46) calc(var(--u)*46);border:calc(var(--u)*14) solid #FFC62B;border-radius:calc(var(--u)*78);background:radial-gradient(circle at 50% 40%,#FFF6E2,#FEF2D9 55%,#FDEFD3);box-shadow:inset 0 0 0 calc(var(--u)*3) #D98F12,0 0 0 calc(var(--u)*3) #C97F0C,0 14px 30px rgba(0,0,0,.4);text-align:center;animation:dbcC .45s cubic-bezier(.3,1.4,.5,1) both}
@ .dbc-art{display:block;width:calc(var(--u)*861);max-width:none;height:auto;margin:0 calc(var(--u)*-39.500);animation:dbcA .55s .12s cubic-bezier(.3,1.6,.5,1) both}
@ .dbc-rib{position:absolute;left:50%;top:calc(var(--u)*-126);width:calc(var(--u)*900);height:auto;margin-left:calc(var(--u)*-450);overflow:visible;filter:none}
@ .dbc-x{position:absolute;right:calc(var(--u)*4);top:calc(var(--u)*-4);display:grid;place-items:center;width:calc(var(--u)*80);height:calc(var(--u)*80);min-height:0;margin:0;padding:0;border:calc(var(--u)*6) solid #FFC62B;border-radius:50%;background:linear-gradient(#2A63E8,#0B2E9E);box-shadow:0 3px 6px rgba(0,0,0,.35);cursor:pointer}
@ .dbc-x::after{content:"";position:absolute;inset:-8px}
@ .dbc-x svg{width:calc(var(--u)*46);height:calc(var(--u)*46)}
@ .dbc h2{margin:calc(var(--u)*2) 0 0!important;font:900 calc(var(--u)*86)/1.05 Fraunces,Georgia,serif!important;color:#0E1C54!important;text-shadow:none!important;font-variation-settings:'opsz' 9!important}
@ .dbc p{max-width:calc(var(--u)*700);margin:calc(var(--u)*12) auto calc(var(--u)*36)!important;font:800 calc(var(--u)*48)/1.12 "Nunito Sans",sans-serif!important;color:#0E1C54!important}
@ .dbc-go{display:flex!important;align-items:center!important;justify-content:center!important;gap:calc(var(--u)*24)!important;width:100%!important;height:calc(var(--u)*138)!important;margin:0!important;padding:0 0 calc(var(--u)*6)!important;border:0!important;border-radius:99px!important;background:linear-gradient(#2F7BFF,#0F4FE8 50%,#0838BE)!important;box-shadow:inset 0 2px 0 rgba(255,255,255,.45),inset 0 -4px 0 #062A94,0 4px 0 #062A94,0 9px 14px rgba(8,30,110,.3)!important;font:900 calc(var(--u)*64)/1 Fraunces,Georgia,serif!important;color:#fff!important;text-shadow:0 2px 0 rgba(4,20,90,.55)!important;cursor:pointer!important;font-variation-settings:'opsz' 9!important}
@ .dbc-go:active{transform:translateY(2px)}
@ .dbc-go svg{width:calc(var(--u)*62);height:calc(var(--u)*50)}
@keyframes dbcC{0%{transform:scale(.8);opacity:0}}
@keyframes dbcA{0%{transform:scale(.6);opacity:0}}
@keyframes dbcD{0%{transform:translateY(-18px);opacity:0}}
@media (prefers-reduced-motion:reduce){@ .dbc *{animation:none!important}}
"""
out = []
for l in CSS.split('\n'):
    l = l.replace('{@ ', '{' + P + ' ') if l.startswith('@media') else (P + l[1:] if l[:2] in ('@ ', '@:') else l)
    out.append(l)
i = s.rfind('</body>'); s = s[:i] + '<style>/* doublecoins */\n' + '\n'.join(out) + '</style>\n<script>window.__dbcA = {a: "' + B('art.webp') + '", s: "' + B('stack.webp') + '"};</script>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('doublecoins ok')
