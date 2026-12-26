"""The Photo Bank jar looks full when it is full, and moves (Dec 26, 22:51, user: "When jar is full it needs to look full and animate"). Runs last, after twospot.py.
usage: python3 jarfull.py in.html out.html
- Before: a full jar was swapped for a Collect button and the words "Jar full", so the jar vanished at the best moment.
- Now the jar stays, packed to the rim with a heap on top. The lid bounces, coins hop out, the jar shakes and glows. A gold Collect pill sits where "Full in" was."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* jarfull */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("bj.innerHTML = ''; bj.dataset.k = 'full'; bj.appendChild(go); bj.insertAdjacentHTML('beforeend', '<small class=\"bj-lb\">Jar full</small>'); } return; }",
  "bj.innerHTML = `<span class=\"jf\">${window.__jarFull()}</span>`; bj.dataset.k = 'full'; bj.appendChild(go); bj.setAttribute('aria-label', 'Jar full'); } return; }")
# short title on small phones: never the same number twice
R("const alts = n ? [`${w.nm} ·", "const alts = full ? ['You earned'] : n ? [`${w.nm} ·")
JS = r'''<script>/* jarfull */
window.__jarFull = () => { const C = (x, y, r, a) => `<g transform="translate(${x} ${y}) rotate(${a || 0})"><circle r="${r}" fill="#B9760A"/><circle r="${r * .87}" fill="url(#jfc)"/><circle r="${r * .64}" fill="none" stroke="#E39E12" stroke-width="1.1"/><path transform="scale(${r / 11.5})" d="M0-6L1.6-2.2L5.7-1.9L2.6.8L3.5 4.8L0 2.7L-3.5 4.8L-2.6.8L-5.7-1.9L-1.6-2.2Z" fill="#D08708"/></g>`;
  let c = ''; [[82, [24, 41, 59, 76]], [70, [18, 34, 51, 67, 82]], [58, [25, 42, 59, 75]], [46, [19, 35, 51, 67, 81]], [36, [27, 43, 59, 73]]].forEach(([y, L], k) => L.forEach((x, i) => { c += C(x, y + (i % 2 ? 1.5 : 0), 10.6, (x * 7 + k * 31) % 40 - 20); }));
  const top = [[31, 26], [47, 25], [63, 25], [71, 28], [39, 15], [55, 14], [47, 5]].map(([x, y], i) => C(x, y, 9.8, i * 17 % 36 - 18)).join('');
  const P = 'M24 30Q14 32 13 44L13 80Q13 92 26 92L74 92Q87 92 87 80L87 44Q86 32 76 30Z';
  return `<i class="jfg"></i><svg viewBox="0 0 100 96" aria-hidden="true"><defs><linearGradient id="jfg1" x1="0" x2="1"><stop offset="0" stop-color="#BFE6FF"/><stop offset=".5" stop-color="#E9F7FF"/><stop offset="1" stop-color="#9FD3F7"/></linearGradient><linearGradient id="jfl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5B8FE0"/><stop offset="1" stop-color="#2A56B0"/></linearGradient><radialGradient id="jfc" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FFF0A6"/><stop offset=".55" stop-color="#FFC92E"/><stop offset="1" stop-color="#EBA012"/></radialGradient><clipPath id="jfk"><path d="${P}"/></clipPath></defs>
    <ellipse cx="50" cy="94" rx="38" ry="4" fill="#C98A12" opacity=".4"/><g class="jfj"><path d="${P}" fill="url(#jfg1)"/><g clip-path="url(#jfk)">${c}</g><path d="${P}" fill="none" stroke="#1F3A6E" stroke-width="3.2"/><path d="M20 44Q19 58 20 74" stroke="#fff" stroke-width="4.5" stroke-linecap="round" fill="none" opacity=".85"/><g class="jft">${top}</g><path d="M22 30Q50 37 78 30" fill="none" stroke="#1F3A6E" stroke-width="4.6" stroke-linecap="round"/><g class="jfd"><rect x="22" y="-14" width="56" height="13" rx="6" fill="url(#jfl)" stroke="#1F3A6E" stroke-width="3"/><rect x="29" y="-11" width="28" height="3.4" rx="1.7" fill="#fff" opacity=".5"/></g></g></svg><b class="h1"></b><b class="h2"></b><b class="h3"></b>`; };
</script>
'''
css = r'''
@ #eaCard .bj .jf{position:relative;display:block;width:66px;height:63px;margin:-9px auto -3px!important} @ #eaCard .bj .jf>svg{position:relative;z-index:1;display:block!important;width:66px!important;height:63px!important;overflow:visible!important}
@ #eaCard .bj .jfg{position:absolute;left:50%;top:50%;width:112px;height:112px;margin:-58px 0 0 -56px;border-radius:50%;background:radial-gradient(circle,rgba(255,200,40,.75),rgba(255,214,80,.28) 45%,transparent 68%);animation:jfG 1.2s ease-in-out infinite alternate}
@ .jfj{transform-box:fill-box;transform-origin:50% 100%;animation:jfS 1.9s ease-in-out infinite} @ .jfd{transform-box:fill-box;transform-origin:15% 100%;animation:jfL .95s ease-in-out infinite} @ .jft{transform-box:fill-box;transform-origin:50% 100%;animation:jfT .95s ease-in-out infinite}
@ #eaCard .bj .jf>b{position:absolute;z-index:2;left:50%;top:2px;width:15px;height:15px;margin-left:-7px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFF0A6,#FFC92E 55%,#EBA012);box-shadow:inset 0 0 0 1.6px #C98A12;opacity:0} @ #eaCard .bj .jf>.h1{animation:jf1 1.9s .1s ease-in infinite} @ #eaCard .bj .jf>.h2{animation:jf2 1.9s .75s ease-in infinite} @ #eaCard .bj .jf>.h3{animation:jf3 1.9s 1.35s ease-in infinite}
@ #shell #judge #eaCard.bj-full .bj .ea-go{position:relative;z-index:3;display:grid!important;place-items:center;height:32px!important;min-width:98px!important;padding:0 16px!important;border-radius:16px!important;font-size:1.02rem!important;line-height:1!important;animation:jfP .95s ease-in-out infinite alternate!important}
%k jfG{from{transform:scale(.82);opacity:.65}to{transform:scale(1.12);opacity:1}} %k jfS{0%,46%,100%{transform:rotate(0) scale(1)}52%{transform:rotate(-7deg) scale(1.03)}60%{transform:rotate(7deg) scale(1.03)}68%{transform:rotate(-5deg)}76%{transform:rotate(4deg)}84%{transform:rotate(-2deg)}}
%k jfL{0%,100%{transform:translate(-3px,1px) rotate(-5deg)}50%{transform:translate(-5px,-8px) rotate(-17deg)}} %k jfT{50%{transform:scaleY(1.07)}}
%k jf1{0%{transform:translate(0,4px) scale(.6);opacity:0}10%{opacity:1}42%{transform:translate(-22px,-26px) scale(1) rotate(160deg)}80%{opacity:1}100%{transform:translate(-37px,44px) rotate(320deg);opacity:0}} %k jf2{0%{transform:translate(0,4px) scale(.6);opacity:0}10%{opacity:1}42%{transform:translate(20px,-24px) scale(1) rotate(160deg)}80%{opacity:1}100%{transform:translate(35px,44px) rotate(320deg);opacity:0}} %k jf3{0%{transform:translate(0,4px) scale(.6);opacity:0}10%{opacity:1}45%{transform:translate(-9px,-33px) scale(1.05) rotate(180deg)}80%{opacity:1}100%{transform:translate(-20px,30px) rotate(360deg);opacity:0}}
%k jfP{to{transform:scale(1.06)}}
%m (prefers-reduced-motion:reduce){ @ #eaCard .bj .jf *,@ #shell #judge #eaCard.bj-full .bj .ea-go{animation:none!important} }
'''
P = 'html:is(#jfA,#jfB,#jfC,#jfD,#jfI,#jfJ,html) body:is(#jfE,#jfF,#jfG,#jfH,#jfK,#jfL,body) '
css = css.replace('%k', '@keyframes').replace('%m', '@media').replace('@ #', P + '#').replace('@ .', P + '.')
i = s.rfind('</body>'); s = s[:i] + '<style>/* jarfull css */' + css + '</style>\n' + JS + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('jarfull ok')
