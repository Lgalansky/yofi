"""Grabbing explains itself (Dec 30, 18:51, Larry: "Not clear what is going on"). Runs last, after whyimprove.py.
usage: python3 grabclear.py in.html out.html
- Pick a rival: a line says what a grab is, and a new rival shows what they can lose ("Up to 270", with a coin).
- Their photos: "Beat its score and it's yours" sits at the top (it was a note at the bottom, below the fold).
- Your photo: the scores are on the photos from the start (yours, and ? for theirs), the title asks "Can Milo beat it?", the prize is the big line, and the button says "Grab it".
- The reveal: "Is theirs below 76?", then "Yes! 76 beats 74". A draw goes to the rival, and says so.
- Winning your own photo back uses the same screens."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* grabclear */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert '/* whyimprove */' in s
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("${n ? BT : ''}</p><img class=\"rk-rc\"", "${n ? BT : ''}</p><p class=\"gc-how\">Win their photo and coins</p><img class=\"rk-rc\"")
R("!r.me && !r.them ? ['New rival', '']", "!r.me && !r.them ? (/* grabclear */ L => L.length ? [`Up to ${COIN}${Math.max(...L.map(x => loot(x.sc)))}`, 'up'] : ['New rival', ''])(photosOf(h).filter(x => x.sc < 80 && !(S.stlTaken || []).includes(x.key)))")
R("<h3 class=\"rv-h3 rv-cta\">Pick a photo to raid</h3>", "<h3 class=\"rv-h3 rv-cta\">Which photo do you want?</h3><p class=\"rv-sub gc-rule\">Beat its score and it’s yours.<br>The easiest is at the top.</p>")
R("\n      <p class=\"rv-note\">Easiest at the top · beat their score on the day to win. Harder photos carry more coins, and a photo you win earns for you for 4 hours.</p>`", "`")
R("(F.stage < 3 ? 'Revealing…' : F.won", "(F.stage < 2 ? `Is theirs below ${me.s.total}?` : F.stage < 3 ? (F.won ? `Yes! ${me.s.total} beats ${F.roll}` : F.roll === me.s.total ? `A draw at ${F.roll}` : `No. ${F.roll} beats ${me.s.total}`) : F.won")
R(": back ? `Win ${esc(t.nm)} back` : 'Pick your photo';", ": `Can ${esc(alName(me)).length > 11 || /^my photo$/i.test(alName(me)) ? 'you' : esc(alName(me))} beat it?`;")
R("${F ? `<i class=\"rv-sc2\">${me.s.total}</i>` : ''}", "<i class=\"rv-sc2\">${me.s.total}</i>")
R("${F ? `<i class=\"rv-sc2${F.stage < 2 ? ' q' : F.stage === 2 ? ' land' : ''}\">${F.stage < 2 ? '?' : F.roll}</i>` : ''}", "${F ? `<i class=\"rv-sc2${F.stage < 2 ? ' q' : F.stage === 2 ? ' land' : ''}\">${F.stage < 2 ? '?' : F.roll}</i>` : '<i class=\"rv-sc2\">?</i>'}")
R("<p class=\"rv-big dim rv-drum\">Revealing ${back ? esc(rvName(t.h)) + '’s' : 'their'} score<i>.</i><i>.</i><i>.</i></p><p class=\"rv-pz\">Your ${esc(alName(me))} scored ${me.s.total}</p>",
  "${F.stage < 2 ? `<p class=\"rv-big dim rv-drum\">Checking their score<i>.</i><i>.</i><i>.</i></p><p class=\"rv-pz\">Lower than ${me.s.total} and you win</p>` : `<p class=\"rv-big\">${F.won ? 'You win!' : `${esc(rvName(t.h))} keeps it`}</p><p class=\"rv-pz\">${F.won ? 'Here comes your prize' : F.roll === me.s.total ? 'You need a higher score, not the same' : 'You needed a higher score'}</p>`}")
R("`<div class=\"rv-card pk\"><button class=\"rv-sel\" data-pick>", "`<div class=\"rv-card pk\"><button class=\"rv-sel${list.length > 1 ? '' : ' one'}\" data-pick>")
R("<p class=\"rv-pz\">${back ? `Beat ${esc(rvName(t.h))} to get ${pn(t.nm)} back for good` : `Win ${pn(t.nm)} for 4h and ${COIN} ${loot(t.sc)} coins`}</p>",
  "<p class=\"rv-big gc-w\">${back ? `Win ${pn(t.nm)} back` : `Win ${COIN} ${loot(t.sc)} coins`}</p><p class=\"rv-pz\">${back ? 'Your score has to be higher than theirs.' : `and ${pn(t.nm)} for 4 hours.<span class=\"gc-x\">Your score has to be higher than theirs.</span>`}</p>")
R("back ? 'Win it back · Free' : 'Start raid · Free'", "back ? 'Win it back · Free' : 'Grab it · Free'")
R("Uses 1 of ${n} raid${n === 1 ? '' : 's'} left today · votes are simulated", "${n} raid${n === 1 ? '' : 's'} left today")
C = 'html:is(#gxA,#gxB,#gxC,#gxD,#gxE,#gxF,#gxG,#gxH,#gxI,html) body:is(#gxJ,#gxK,#gxL,#gxM,#gxN,#gxO,#gxP,#gxQ,#gxR,body) '
css = '\n'.join([C + '.rk-hd .gc-how{margin:7px 0 0;padding-left:14px;font:900 16px/1.2 "Nunito Sans",sans-serif;color:#0B1238;text-shadow:0 0 6px #fff,0 0 6px #fff;text-align:left}', C + '.rv .gc-rule{margin:2px 0 12px}', C + '.rv .rv-sel.one{display:none}', C + '.rv .gc-w{display:flex;align-items:center;justify-content:center;gap:8px;white-space:nowrap}', C + '.rv .gc-w+.rv-pz{margin-top:4px}', C + '.rv .gc-w+.rv-pz>*{display:inline}', C + '.rv .gc-w+.rv-pz>.gc-x{display:block}', '@media(max-height:700px){' + C + '.rv .gc-w+.rv-pz>.gc-x{display:none}' + C + '.rv:has(.rv-pair) .rv-vs{display:none}}', '@media(max-width:380px){' + C + '.rk-n small.up{font-size:13px;letter-spacing:-.3px}' + C + '.rk-p{margin-left:4px;zoom:.88}}', C + '.rk-hd{height:112px}', C + '.rk-n small.up{white-space:nowrap}', C + '.rk-n small.up img,' + C + '.rk-n small.up svg,' + C + '.rk-n small.up i{width:15px;height:15px;margin:0 2px 0 0;vertical-align:-2px}'])
i = s.rfind('</body>'); s = s[:i] + '<style>/* grabclear css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('grabclear ok')
