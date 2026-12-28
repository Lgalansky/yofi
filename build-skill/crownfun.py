"""Start page: a livelier Best of Category card without "One big jackpot" (Dec 28, 13:18, Larry: "Removal 1 big jackpot wording form start screen and make more fun"). Runs last, after duelsound.py.
usage: python3 crownfun.py in.html out.html
- A stack of category photos deals itself every 2.6 seconds and a crown drops on each new top photo. The heading dares you in that category: "Got a better pet photo?"
- $320 stays, with coins hopping beside it. The $1 entry is now said on the card. Button "Take the crown".
- Stops when off screen, in a hidden tab, and for people who turn motion off."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* crownfun */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
i = s.index('<svg class="oj-cup"'); j = s.index('</svg>', i) + 6; assert s.count('<svg class="oj-cup"') == 1
CROWN = '<svg class="ojf-cr" viewBox="0 0 100 78" aria-hidden="true"><path d="M10 66 4 22l24 17L50 6l22 33 24-17-6 44z" fill="url(#hhJ)" stroke="#B96C04" stroke-width="3" stroke-linejoin="round"/><path d="M12 62h76v11H12z" fill="#FFC21F" stroke="#B96C04" stroke-width="3" stroke-linejoin="round"/><g stroke="#B96C04" stroke-width="2"><circle cx="4.500" cy="21" r="4" fill="#FFE27A"/><circle cx="50" cy="7" r="5" fill="#FFE27A"/><circle cx="95.500" cy="21" r="4" fill="#FFE27A"/></g><circle cx="50" cy="52" r="6" fill="#E0263B"/><circle cx="29" cy="54" r="4" fill="#2F6BF0"/><circle cx="71" cy="54" r="4" fill="#2F6BF0"/></svg>'
s = s[:i] + CROWN + s[j:]
R("<b>One big jackpot</b><strong>$${pot.toLocaleString()}</strong><small>Beat the best photo in your category. The top 10 share it.</small><em>Add your photo ›</em>", "<b class=\"ojf-h\">Got a better<br><u>pet</u> photo?</b><strong><i class=\"ojf-c\"></i>$${pot.toLocaleString()}<i class=\"ojf-c\"></i></strong><small>The top 10 share it<br>$1 to enter</small><em>Take the crown ›</em>")
js = r'''<script>/* crownfun */
(() => { const W = { Pets: 'pet', Food: 'food', Travel: 'travel', Nature: 'nature', Scenery: 'scenery', Love: 'love', Festive: 'festive' }, ORD = ['Pets', 'Food', 'Travel', 'Love', 'Nature', 'Scenery', 'Festive'];
  const setup = o => { const box = o.querySelector('.oj-p'), first = box.querySelector('img'), L = []; [...document.querySelectorAll('#landing .ca-t')].forEach(t => { const k = t.textContent.trim().replace(/[^A-Za-z]/g, ''), im = t.querySelector('img'); if (W[k] && im && im.src && !L.some(x => x.k === k)) L.push({ k, src: im.src }); });
    if (L.length < 3) return false; L.sort((a, b) => ORD.indexOf(a.k) - ORD.indexOf(b.k)); first.remove(); const cr = box.querySelector('.ojf-cr'), P = L.map(x => { const i = document.createElement('img'); i.src = x.src; i.alt = ''; box.insertBefore(i, cr); return i; });
    let at = 0; const word = o.querySelector('.ojf-h u'), n = L.length, lay = () => P.forEach((p, i) => { const d = (i - at + n) % n; p.dataset.d = d < 3 ? d : 3; }); lay(); word.textContent = W[L[0].k]; o.classList.add('ojf');
    if (matchMedia('(prefers-reduced-motion:reduce)').matches) return true;
    let seen = false; new IntersectionObserver(e => { seen = e[0].isIntersecting; }, { threshold: .35 }).observe(o);
    const iv = setInterval(() => { if (!o.isConnected) { clearInterval(iv); return; } if (!seen || document.hidden) return; const p = P[at]; p.classList.add('out'); cr.classList.remove('drop'); cr.classList.add('up'); word.classList.add('fl');
      setTimeout(() => { at = (at + 1) % n; lay(); word.textContent = W[L[at].k]; word.classList.remove('fl'); }, 260); setTimeout(() => { p.classList.remove('out'); cr.classList.remove('up'); cr.classList.add('drop'); o.classList.remove('hop'); void o.offsetWidth; o.classList.add('hop'); }, 560); }, 2600); return true; };
  const t = setInterval(() => { const o = document.querySelector('#landing .oj:not([data-ojf])'); if (o && setup(o)) o.dataset.ojf = 1; }, 400); setTimeout(() => clearInterval(t), 60000);
})();
</script>'''
css = r'''
@ .oj{grid-template-columns:152px minmax(0,1fr);overflow:visible}
@ .oj::before{content:"";position:absolute;inset:0;border-radius:21px;pointer-events:none;background:repeating-conic-gradient(from 0deg at 21% 52%,rgba(255,255,255,.13) 0 9deg,transparent 9deg 20deg);-webkit-mask-image:radial-gradient(circle at 21% 52%,#000 20%,transparent 78%);mask-image:radial-gradient(circle at 21% 52%,#000 20%,transparent 78%)}
@ .oj-p{z-index:1;height:176px} @ .oj-t{position:relative;z-index:1}
@ .ojf .oj-p img{left:12px;top:22px;width:116px;height:146px;transition:transform .42s cubic-bezier(.3,1.35,.5,1),opacity .25s}
@ .ojf .oj-p img[data-d="0"]{z-index:4;transform:rotate(-4deg)} @ .ojf .oj-p img[data-d="1"]{z-index:3;transform:translate(9px,-3px) rotate(5deg)} @ .ojf .oj-p img[data-d="2"]{z-index:2;transform:translate(-8px,-2px) rotate(-11deg)} @ .ojf .oj-p img[data-d="3"]{z-index:1;opacity:0;transform:scale(.9)}
@ .ojf .oj-p img.out{z-index:5;transform:translate(-125px,-16px) rotate(-26deg)!important;opacity:0;transition:transform .3s ease-in,opacity .3s ease-in}
@ .ojf-cr{position:absolute;z-index:6;left:27px;top:-15px;width:74px;height:58px;transform:rotate(-7deg);filter:drop-shadow(0 3px 3px rgba(8,20,60,.45))}
@ .ojf-cr.up{transform:translateY(-34px) rotate(8deg);opacity:0;transition:transform .22s ease-in,opacity .22s} @ .ojf-cr.drop{animation:ojfD .5s cubic-bezier(.3,.6,.4,1)}
@ .oj-t .ojf-h{font-size:22px;line-height:1.12} @ .ojf-h u{display:inline-block;text-decoration:none;color:#FFD23C;transition:transform .2s,opacity .2s} @ .ojf-h u.fl{transform:translateY(-9px) scale(.8);opacity:0}
@ .oj-t strong{display:flex;align-items:center;gap:7px} @ .ojf-c{width:23px;height:23px;flex:none;border-radius:50%;background:radial-gradient(circle at 36% 30%,#FFF3B0 0 14%,#FFD23C 38%,#EFA21A 72%,#C77B06);box-shadow:inset 0 0 0 2px #F9C634,inset 0 0 0 3.5px #C98A12,0 2px 4px rgba(5,16,70,.4)}
@ .oj.hop .ojf-c{animation:ojfH .55s cubic-bezier(.3,.7,.4,1)} @ .oj.hop .ojf-c:last-child{animation-delay:.1s}
@ .oj-t em{position:relative;overflow:hidden;font:900 18px/1 Fraunces,Georgia,serif} @ .oj-t em::after{content:"";position:absolute;top:0;bottom:0;left:-40%;width:28%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.55),transparent);animation:ojfS 2.6s ease-in-out infinite}
@ .oj:active{transform:scale(.985)}
%k ojfD{0%{transform:translateY(-46px) rotate(16deg);opacity:0}45%{transform:translateY(3px) rotate(-10deg) scale(1.08,.9);opacity:1}70%{transform:translateY(-6px) rotate(-4deg)}100%{transform:rotate(-7deg)}} %k ojfH{45%{transform:translateY(-13px) rotateY(180deg)}100%{transform:rotateY(360deg)}} %k ojfS{0%,35%{left:-40%}75%,100%{left:120%}}
%m (prefers-reduced-motion:reduce){@ .oj-t em::after{animation:none;display:none}}
%m (max-width:380px){@ .oj{grid-template-columns:132px minmax(0,1fr);gap:8px;padding-left:9px;padding-right:9px} @ .ojf .oj-p img{left:6px;width:108px} @ .ojf-cr{left:18px} @ .oj-t .ojf-h{font-size:20px} @ .ojf-c{width:18px;height:18px} @ .oj-t em{padding:12px 13px}}
'''
P = 'html:is(#ojA,html) body:is(#ojB,body) #landing '
css = css.replace('@ .ojf .oj-p', P + '.oj.ojf .oj-p').replace('@ .', P + '.').replace('%k', '@keyframes').replace('%m', '@media')
i = s.rfind('</body>'); s = s[:i] + '<style>/* crownfun css */' + css + '</style>\n' + js + '\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('crownfun ok')
