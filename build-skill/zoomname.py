"""A slower zoom that keeps the city's name in view (Dec 30, 23:33, Larry: "Do the zoom a little slower, make sure I see the city name I am zooming into"). Runs last, after globemoment.py.
usage: python3 zoomname.py in.html out.html
- The zoom takes 2.8 seconds (was 1.15). The other pins fade at once; today's pin and its name grow, stay sharp and move to the middle while the globe comes closer, then the city's painting fades in behind it and hands over to the road.
- A tap during the zoom skips to the road."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* zoomname */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("let gone = 0; const zoom = () => { if (gone) return; gone = 1;", "/* zoomname */ let gone = 0; const zoom = () => { if (gone) { if (Date.now() - gone > 350) o.remove(); return; } gone = Date.now();")
a = s.index("snd('fly'); G.style.transformOrigin ="); b = s.index("}, 1150); };", a) + len("}, 1150); };")
s = s[:a] + """snd('fly'); const R0 = G.getBoundingClientRect(), OR = o.getBoundingClientRect(), px = R0.left - OR.left + Q[0] / 852 * R0.width, py = R0.top - OR.top + Q[1] / 877 * R0.height, tx = OR.width / 2, ty = OR.height * .56, C = PL[((M().lv || 1) - 1) % PL.length];
        G.style.transformOrigin = `${Q[0] / 8.52}% ${Q[1] / 8.77}%`; G.style.setProperty('--dx', (tx - px) + 'px'); G.style.setProperty('--dy', (ty - py) + 'px');
        const n = document.createElement('div'); n.className = 'gb-nm'; n.style.cssText = `left:${tx}px;top:${ty}px;--fx:${px - tx}px;--fy:${py - ty}px`; n.innerHTML = `<span><i style="background-image:url('${A[C.bg]}')"></i></span><b>${C.nm}</b>`; const cy = document.createElement('div'); cy.className = 'gb-cy'; cy.style.backgroundImage = `url('${A[C.bg]}')`; o.append(cy, n);
        o.onclick = zoom; o.classList.add('zoom'); if (r) { r.classList.add('gb-land'); setTimeout(() => r.classList.remove('gb-land'), 3400); } setTimeout(() => { if (o.isConnected) { snd('good'); o.remove(); } }, 2850); };""" + s[b:]
P = 'html:is(#gdA,#gdB,#gdC,#gdD,#gdE,#gdF,#gdG,#gdH,#gdI,#gdJ,#gdK,#gdL,#gdM,html) body:is(#gdN,#gdO,#gdP,#gdQ,#gdR,#gdS,#gdT,#gdU,#gdV,#gdW,#gdX,#gdY,body) '
css = ''.join(P + a + '{' + b + '}' for a, b in [('#gbm .gb-cy', 'position:absolute;inset:0;z-index:4;background-size:cover;background-position:50% 50%;pointer-events:none;animation:znC 1.150s cubic-bezier(.3,0,.3,1) 1.150s both'), ('#gbm.zoom', 'animation:znF 2.850s linear forwards;pointer-events:auto'), ('#gbm.zoom .gb-g', 'animation:znZ 2.700s cubic-bezier(.55,.05,.45,1) forwards'), ('#gbm.zoom .gb-g>svg', 'animation:gbO .35s ease-out forwards'), ('#gbm.zoom .gb-g>img', '-webkit-mask-image:none;mask-image:none'),
 ('.gb-land .mr-sc', 'animation:gbL 1s cubic-bezier(.2,.8,.3,1) 2.250s both;transform-origin:50% 220px'),
 ('#gbm .gb-nm', 'position:absolute;z-index:5;width:0;height:0;pointer-events:none;animation:znN 1.500s cubic-bezier(.4,0,.2,1) both'),
 ('#gbm .gb-nm span', 'position:absolute;left:-46px;bottom:6px;width:92px;height:92px;box-sizing:border-box;border:4px solid #fff;border-radius:50% 50% 50% 6px;transform:rotate(-45deg);background:linear-gradient(-45deg,#F09A08,#FFC92B 50%,#FFF0A0);box-shadow:-4px 4px 12px rgba(10,20,50,.45);margin-bottom:19px'),
 ('#gbm .gb-nm i', 'position:absolute;inset:8px;border-radius:50%;border:3px solid #fff;transform:rotate(45deg);background-size:210% auto;background-position:92% 38%'),
 ('#gbm .gb-nm b', 'position:absolute;top:16px;left:0;transform:translateX(-50%);padding:9px 26px 12px;border-radius:99px;border:3.500px solid #FFC629;background:#0F2A66;color:#fff;font:900 34px/1.1 Fraunces,Georgia,serif;font-variation-settings:"opsz" 9;white-space:nowrap;box-shadow:0 8px 20px rgba(10,20,50,.45)')])
css += '@keyframes znZ{to{transform:translate(var(--dx),var(--dy)) scale(4.6)}}@keyframes znC{from{opacity:0;transform:scale(1.5)}to{opacity:1;transform:scale(1.06)}}@keyframes znF{0%,80%{opacity:1}100%{opacity:0}}@keyframes znN{from{transform:translate(var(--fx),var(--fy)) scale(.46)}to{transform:none}}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* zoomname css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('zoomname ok')
