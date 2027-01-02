# jackhow (Jan 2 2027, 16:29, Larry: "how it works is not well formatted in jackpot duel"). Runs after jackname.py.
#  One "How to play" card for Jackpot Duel, the same from its page (was "How stars work", a block of text pushed into the page), the entry card and the old rules sheet:
#  three numbered steps (bold line + short line), then who wins what with today's amount, then "Got it".
#  usage: python3 jackhow.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("<button data-rules>How stars work</button>", "<button data-rules>How to play</button>")
i = s.index('<p class="gx-rt" hidden>Your photo goes up against the best one'); j = s.index('</p>', i) + 4; s = s[:i] + s[j:]
R("on('[data-rules]', () => { const t = b.querySelector('.gx-rt'); t.hidden = !t.hidden; });", "on('[data-rules]', () => window.__jackHow());")
# the entry card opens the same one
i = s.index('<div class="du2-ov du2-how" hidden><h4>How to play</h4><ol><li>${iHold ?'); j = s.index('</ol><button type="button" class="du2-ok" data-d2how>Got it</button></div>', i); j = s.index('</div>', j) + 6
s = s[:i] + s[j:]; k = s.rindex('data-d2how>${D.q}How to play', 0, i); s = s[:k] + 'onclick="window.__jackHow()"' + s[k + len('data-d2how'):]
a = s.index("const LG_RULES = () =>")
s = s[:a] + r"""/* jackhow */ window.__jackHow = () => { const sh = document.getElementById('shell'), old = document.getElementById('jhw'); if (old) old.remove();
  let pot = 0; try { pot = +Object.values(lgS().jp)[0] || 0; } catch (e) {} const d = document.createElement('div'); d.id = 'jhw'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-label', 'How to play Jackpot Duel');
  const st = [['Challenge the best photo', 'Pick a category. Each go is $1.'], ['Win the vote, get 1 ⭐', 'You take the trophy too.'], ['Get the most stars', 'Stars from every category count.']];
  d.innerHTML = `<div class="jh-c"><h3>How to play</h3><ol>${st.map((x, i) => `<li><i>${i + 1}</i><span><b>${x[0]}</b><small>${x[1]}</small></span></li>`).join('')}</ol><div class="jh-p"><h4>The top 10 win at midnight</h4><div><span><small>1st place</small><b>$${Math.round(pot * LG_KING).toLocaleString('en-US')}</b></span><span><small>2nd to 10th share</small><b>$${(Math.round(pot) - Math.round(pot * LG_KING)).toLocaleString('en-US')}</b></span></div></div><button type="button">Got it</button></div>`;
  sh.appendChild(d); const x = () => { d.classList.add('out'); setTimeout(() => d.remove(), 200); }; d.onclick = e => { e.stopPropagation(); if (e.target === d || e.target.closest('button')) x(); }; try { window.__snd('pop'); d.querySelector('button').focus({ preventScroll: true }); } catch (e) {} };
""" + s[a:]
i = s.index('function lgRulesSheet() {'); j = s.index('\n', i); s = s[:i] + 'function lgRulesSheet() { window.__jackHow(); }' + s[j:]
B = 'html:is(#jhA,#jhB,#jhC,#jhD,#jhE,#jhF,html) body:is(#jhG,#jhH,#jhI,#jhJ,body) '
css = ''.join(B + q + '{' + r + '}' for q, r in [
 ('#jhw', 'position:absolute;inset:0;z-index:9500;display:flex;align-items:center;justify-content:center;padding:16px;box-sizing:border-box;background:rgba(8,20,70,.55);animation:jhF .2s ease-out'), ('#jhw.out', 'opacity:0;transition:opacity .2s'),
 ('#jhw .jh-c', 'width:100%;max-width:361px;max-height:100%;overflow:auto;box-sizing:border-box;padding:24px 20px 22px;border:4px solid #F0B52E;border-radius:28px;background:#FFFDF4;box-shadow:0 18px 40px rgba(5,15,60,.45);animation:jhP .32s cubic-bezier(.3,1.4,.5,1)'),
 ('#jhw h3', 'margin:0 0 18px;text-align:center;font:900 30px/1.1 Fraunces,Georgia,serif;font-variation-settings:"opsz" 9;color:#0F1B4D'),
 ('#jhw ol', 'list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:16px'), ('#jhw li', 'display:flex;align-items:center;gap:14px;margin:0;padding:0;text-align:left'), ('#jhw li::before', 'display:none'),
 ('#jhw li>i', 'flex:none;width:38px;height:38px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:#1F4FD8;color:#fff;font:900 20px/1 Fraunces,Georgia,serif;font-style:normal'), ('#jhw li>span', 'flex:1;min-width:0'),
 ('#jhw li b', 'display:block;font:900 18px/1.2 "Nunito Sans",sans-serif;color:#0F1B4D'), ('#jhw li small', 'display:block;margin-top:2px;font:700 15px/1.3 "Nunito Sans",sans-serif;color:#2D4E86'),
 ('#jhw .jh-p', 'margin:20px 0 0;padding:14px 12px 13px;border-radius:18px;background:#E6EDFB'), ('#jhw h4', 'margin:0 0 9px;text-align:center;font:900 16px/1.2 "Nunito Sans",sans-serif;color:#0F1B4D'), ('#jhw .jh-p>div', 'display:flex'), ('#jhw .jh-p>div>span', 'flex:1;min-width:0;text-align:center'), ('#jhw .jh-p>div>span+span', 'border-left:2px solid #C5D4F2'),
 ('#jhw .jh-p small', 'display:block;font:800 14px/1.2 "Nunito Sans",sans-serif;color:#2D4E86;white-space:nowrap'), ('#jhw .jh-p b', 'display:block;margin-top:3px;font:900 27px/1 Fraunces,Georgia,serif;font-variation-settings:"opsz" 9;color:#1F4FD8'),
 ('#jhw button', 'display:block;width:100%;height:58px;margin:18px 0 0;border:0;border-radius:99px;outline:none;background:linear-gradient(#5E97FF,#2A5FDC 55%,#1D49BE);color:#fff;font:900 23px/1 Fraunces,Georgia,serif;font-variation-settings:"opsz" 9;text-shadow:0 2px 0 rgba(8,30,110,.45);box-shadow:inset 0 2px 0 rgba(255,255,255,.55),inset 0 -5px 0 #173C9E')])
css += '@keyframes jhF{from{opacity:0}to{opacity:1}}@keyframes jhP{from{transform:scale(.86)}to{transform:none}}@media(prefers-reduced-motion:reduce){' + B + '#jhw,' + B + '#jhw *{animation:none!important}}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* jackhow css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('jackhow ok')
