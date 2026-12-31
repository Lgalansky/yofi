"""Stump the crowd comes back after the Daily Quiz (Dec 31, 12:43, Larry: "What happened to stump the crowd after the quizz"). Runs after slidesnd.py.
usage: python3 stumpfirst.py in.html out.html
- It only showed to players who had already turned on the 8 AM alert, so "Tell me at 8 AM" took its place. Now it comes first: right after the coins are collected, or from the button on the score screen.
- "Not now" goes back to the score with "Tell me at 8 AM" (or on to voting when alerts are on). It asks again after 3 days, as before, and not while a photo of theirs is waiting.
- 12:44 "Not 100 perc what this means for the player", then his own picture at 12:46: the screen now says how it works, with the coin line as a wide pill."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* stumpfirst */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("(window.__qDemo || (S.gaOn && (S.qmNo == null || dayN(today()) - S.qmNo >= 3)));", "(window.__qDemo || S.qmNo == null || dayN(today()) - S.qmNo >= 3); /* stumpfirst */\n  const noStump = () => { S.qmNo = dayN(today()); save(); if (!S.gaOn && !window.__qDemo && (D().p || []).length >= N) finish(); else vote(); };")
R("on(d, '.dt-l', () => { S.qmNo = dayN(today()); save(); vote(); });", "on(d, '.dt-l', noStump);", 2)
R("B.textContent = 'Next'; B.onclick = () => ask();", "B.textContent = 'Make my question'; B.onclick = () => ask();")
R('<br>the crowd?</div><img class="pz-hp"', '<br>the crowd?</div><p class="pz-how">Add a photo and choose a question.<br>We’ll suggest 3 answers.</p><img class="pz-hp"')
R('<div class="pz-coin"><img src="${STACK}" alt=""><span><b>+${PAY} coins</b>if selected</span></div>', '<p class="pz-how two">You mark the right answer.<br>The crowd tries to guess it!</p><div class="pz-coin wide"><img src="${STACK}" alt=""><span><b>+${PAY} coins</b>if we feature your photo in the quiz</span></div>')
i = s.rindex('</body>'); s = s[:i] + '''<style>/* stumpfirst */html body #d10#d10#d10.pz.a .pz-how{flex:none;margin:6px 0 4px;font:800 19px/1.25 "Nunito Sans",sans-serif;color:#fff;text-align:center;text-shadow:0 2px 6px rgba(0,20,90,.35);white-space:nowrap}html body #d10#d10#d10.pz.a .pz-how.two{margin:0 0 10px;font-size:20px}html body #d10#d10#d10.pz.a .pz-hp{flex:0 1 270px;min-height:90px;height:auto;width:auto;max-width:100%;object-fit:contain;margin:0;-webkit-mask:linear-gradient(#000 82%,transparent);mask:linear-gradient(#000 82%,transparent)}html body #d10#d10#d10.pz.a .pz-coin.wide{flex:none;position:relative;width:100%;max-width:346px;box-sizing:border-box;margin:0 0 18px;padding:9px 14px 12px 18px;justify-content:flex-start;gap:10px}html body #d10#d10#d10.pz.a .pz-coin.wide img{width:58px}html body #d10#d10#d10.pz.a .pz-coin.wide span{font-size:14.5px;white-space:nowrap}html body #d10#d10#d10.pz.a .pz-coin.wide b{font-size:25px}@media(max-width:380px){html body #d10#d10#d10.pz.a .pz-how{font-size:17px}html body #d10#d10#d10.pz.a .pz-how.two{font-size:18px}html body #d10#d10#d10.pz.a .pz-coin.wide{padding-left:12px;gap:8px}html body #d10#d10#d10.pz.a .pz-coin.wide img{width:46px}html body #d10#d10#d10.pz.a .pz-coin.wide span{font-size:13.5px}}@media(max-height:700px){html body #d10#d10#d10.pz.a .pz-t{font-size:32px}}</style>''' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('stumpfirst ok')
