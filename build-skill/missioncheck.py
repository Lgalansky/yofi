"""Fixes from playing all eight missions side by side (Dec 30, 22:33, Larry: "Check all missions"). Runs last, after heartfirst.py.
usage: python3 missioncheck.py in.html out.html
- Daily Quiz: its buttons are glossy blue (free), not gold (gold means coins), in the same serif as every other button.
- The solo Pairs board and card say "Pairs", the mission's name, not "Coin Challenge".
- On the last ten votes, with nothing skipped, the tab says "All 8 done!" instead of "Daily mission 8/8" a second time.
- 360px phones: the Photo Bank picture no longer covers the coin number. The Shield line wraps evenly."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* missioncheck */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R('<b>Coin Challenge</b>', '<b>Pairs</b>'); R('<h3>Coin Challenge</h3>', '<h3>Pairs</h3>')
R("? `Daily missions ${nT}/${nT}` : `Daily mission ${nI}/${nT}`;", "? `Daily missions ${nT}/${nT}` : /* missioncheck */ !d.cu && d.i >= nT && !d.sk.length ? `All ${nT} done!` : `Daily mission ${nI}/${nT}`;")
P = 'html:is(#msA,#msB,#msC,#msD,#msE,#msF,html) body:is(#msG,#msH,#msI,#msJ,#msK,#msL,body) '
css = P + '#d10#d10 .dt-b{background:linear-gradient(#5E97FF,#2A5FDC 55%,#1D49BE)!important;color:#fff!important;text-shadow:0 2px 0 rgba(8,30,110,.45)!important;box-shadow:0 0 0 3px #fff,inset 0 2px 0 rgba(255,255,255,.55),inset 0 -6px 0 #173C9E,0 10px 16px 0 rgba(0,15,80,.45)!important;font-family:Fraunces,Georgia,serif!important;font-variation-settings:"opsz" 9;font-size:25px!important}' + P + '#coach .shx p{text-wrap:balance}@media(max-width:380px){' + P + '#eaCard.bj-on .bjx{margin-left:15px!important}}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* missioncheck css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('missioncheck ok')
