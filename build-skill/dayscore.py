"""The Daily 10 score screen from Larry's finished picture (Dec 30, 15:29). Runs last, after daily10.py.
usage: python3 dayscore.py in.html out.html
- Big "7/10" that counts up as the ticks turn over, one line under it by score, the closest call with both percentages and a green tick on the winner, coins earned, then the yellow button and the share link. "You beat 84%" is gone, as in his picture.
- The coin stack is the app's own star coins (assets/coinstack.webp), so coins look the same everywhere; his picture had paw coins.
- No coins won: the coin row is left out and the button says "Keep voting"."""
import sys, os, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* dayscore */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert '/* daily10 */' in s
STACK = 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'coinstack.webp'), 'rb').read()).decode()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
i = s.index("  function score() { const g = D(), m = marks(), c = m.n * COIN, d = page('sc wait',"); j = s.index("\n    const T = [...d.querySelectorAll('.dt-g i')]", i)
s = s[:i] + r"""  /* dayscore */ const STACK = '@@S@@', SAY = n => n === 10 ? 'Perfect!' : n >= 8 ? 'Brilliant!' : n >= 6 ? 'Great guessing!' : n === 5 ? 'Half right!' : n >= 3 ? 'Tough crowd!' : 'Tricky one!', RAY = '<svg viewBox="0 0 48 64" aria-hidden="true"><g stroke="#FFD94A" stroke-width="8" stroke-linecap="round"><path d="M43 14 26 4"/><path d="M36 33H6"/><path d="M43 51 27 60"/></g></svg>', TW = c => `<svg class="dt-tw ${c}" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 0c1.500 13 5 18 20 20-15 2-18.500 7-20 20-1.500-13-5-18-20-20C15 18 18.500 13 20 0z" fill="#FFF0A0"/></svg>`;
  function score() { const g = D(), m = marks(), c = m.n * COIN, pc = k => m.cw === k ? m.cp : 100 - m.cp, side = k => `<span class="${m.cw === k ? 'w' : ''}"><span class="dt-ci"><img src="${m.close[k].src}" alt="${esc(m.close[k].title)}"></span><b>${pc(k)}%</b></span>`;
    const d = page('sc wait', `${RB('Your score is in!')}<div class="dt-n" aria-label="${m.n} out of 10">${TW('l')}<b><span>0</span>/10</b>${TW('r')}</div><div class="dt-say">${RAY}<b>${SAY(m.n)}</b>${RAY}</div>${grid(m)}<div class="dt-c cl"><h3>Closest call</h3><div>${side(0)}<em>VS</em>${side(1)}</div></div>${c ? `<div class="dt-e">${TW('a')}<img src="${STACK}" alt=""><i></i><p><b>${c}</b>coins earned</p>${TW('b')}</div>` : ''}<button type="button" class="dt-b">${c ? `Collect ${c} coins` : 'Keep voting'}</button><button type="button" class="dt-l">Share my score</button>`);
    let up = 0; const NN = d.querySelector('.dt-n span'), bump = () => { NN.textContent = ++up; const e = NN.parentElement; e.classList.remove('hop'); void e.offsetWidth; e.classList.add('hop'); };""".replace('@@S@@', STACK) + s[j:]
R("T.forEach((t, i) => { if (calm) return t.classList.add('up');", "T.forEach((t, i) => { if (calm) { if (m.ok[i]) bump(); return t.classList.add('up'); }")
R("t.classList.add('up'); snd(m.ok[i] ? 'tick' : 'pop', i * 2); }, 500 + i * 230); });", "t.classList.add('up'); if (m.ok[i]) bump(); snd(m.ok[i] ? 'tick' : 'pop', i * 2); }, 500 + i * 230); });")
Q = 'html body:is(#dtA,#dtB,#dtC,body) #d10#d10.sc '; F = "font-variation-settings:'opsz' 9"
css = '\n'.join([
 Q + '.dt-in{padding-top:12px}', Q + '.dt-rb{margin-bottom:-14px}',
 Q + '.dt-n{position:relative;display:flex;align-items:center;justify-content:center;width:100%}', Q + '.dt-n b{font:900 104px/.95 Fraunces,serif;' + F + ';letter-spacing:-2px;color:#fff;text-shadow:0 2px 0 #C9DBFF,0 5px 0 #0B57E8,0 9px 12px rgba(0,20,100,.5)}', Q + '.dt-n b.hop{animation:dtHop .26s ease-out}', '@keyframes dtHop{40%{transform:scale(1.07)}}',
 Q + '.dt-tw{flex:none;width:30px;height:38px;filter:drop-shadow(0 0 6px #FFD94A)}', Q + '.dt-n .l{margin-right:18px}', Q + '.dt-n .r{margin-left:18px}',
 Q + '.dt-say{display:flex;align-items:center;justify-content:center;gap:14px;margin-top:4px}', Q + '.dt-say b{font:900 26px/1.2 "Nunito Sans",sans-serif;color:#fff;text-shadow:0 3px 4px rgba(0,20,90,.45);white-space:nowrap}', Q + '.dt-say svg{width:24px;height:32px}', Q + '.dt-say svg:last-child{transform:scaleX(-1)}',
 Q + '.dt-g{grid-template-columns:repeat(5,58px);gap:9px;margin:14px 0 16px}', Q + '.dt-g i{height:53px;border-radius:14px}',
 Q + '.dt-c.cl{margin:0 0 12px;padding:10px 14px 9px}', Q + '.dt-c.cl h3{display:flex;align-items:center;justify-content:center;gap:13px;margin:0 0 7px;font:900 23px/1.15 Fraunces,serif;' + F + ';color:#0B1238}', Q + ':is(.dt-c.cl h3::before,.dt-c.cl h3::after)', ''][:-2])
css += '\n' + ',\n'.join([Q + '.dt-c.cl h3::before', Q + '.dt-c.cl h3::after']) + '{content:"";width:46px;height:3px;border-radius:9px;background:#F2B938}\n' + '\n'.join([
 Q + '.dt-c.cl>div{display:flex;align-items:center;justify-content:center;gap:16px}', Q + '.dt-c.cl>div>span{display:grid;justify-items:center;gap:3px}', Q + '.dt-c.cl .dt-ci{position:relative;display:block;width:96px;height:96px}', Q + '.dt-c.cl img{display:block;box-sizing:border-box;width:100%;height:100%;object-fit:cover;border-radius:17px}',
 Q + '.dt-c.cl .w img{border:5px solid #1F9A3C}', Q + '.dt-c.cl .w .dt-ci::after{content:"✓";position:absolute;right:-9px;bottom:-7px;box-sizing:border-box;width:32px;height:32px;display:grid;place-items:center;border:3px solid #fff;border-radius:50%;background:#1F9A3C;color:#fff;font:900 17px/1 "Nunito Sans",sans-serif}',
 Q + '.dt-c.cl>div b{font:900 24px/1.1 "Nunito Sans",sans-serif;color:#0B1238}', Q + '.dt-c.cl em{margin-bottom:26px;font:900 20px/1 "Nunito Sans",sans-serif;font-style:normal;color:#0B1238}',
 Q + '.dt-e{display:flex;align-items:center;justify-content:center;gap:15px;margin:auto 0}', Q + '.dt-e>img{width:92px;height:auto}', Q + '.dt-e>i{width:2px;height:52px;border-radius:9px;background:#FFD94A}', Q + '.dt-e p{position:relative;margin:0;text-align:left;font:900 20px/1.05 "Nunito Sans",sans-serif;white-space:nowrap}', Q + '.dt-e p b{display:block;font:900 45px/.95 Fraunces,serif;' + F + ';background:linear-gradient(#FFF7C4 10%,#FFD23C 60%,#F5AE10);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 3px 2px rgba(0,20,90,.45))}', Q + '.dt-e .dt-tw{width:20px;height:26px}', Q + '.dt-e .a{margin-right:-8px}', Q + '.dt-e .b{align-self:flex-start;margin-left:-14px}',
 'html body:is(#dtA,#dtB,#dtC,body) #d10#d10.wait .dt-in>.dt-n{opacity:1!important}', Q + '.dt-b{margin-top:auto}', Q + '.dt-e+.dt-b{margin-top:12px}'])
i = s.rfind('</body>'); s = s[:i] + '<style>/* dayscore css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('dayscore ok')
