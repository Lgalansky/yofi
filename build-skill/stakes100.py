"""Coin stakes that make a 250-coin Duel Card worth buying (Dec 27, 17:23, user said "Ok" to both). Runs last, after cardfriend.py.
usage: python3 stakes100.py in.html out.html
- Pairs Duel for coins: 100 to win 200 (was 25 to win 50). A full draw gives the 100 back.
- Friend Challenge for coins: 100 or 250 (25 and 50 are gone). Its reel tile says "WIN 200 COINS"."""
import sys, re, base64, io
from PIL import Image, ImageDraw, ImageFont
s = open(sys.argv[1], encoding='utf8').read()
if '/* stakes100 */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
# Pairs
R("const CP_COIN = 25;", "const CP_COIN = 100; /* stakes100 */")
R("coin: inv ? null : { fee: 25, win: 50,", "coin: inv ? null : { fee: 100, win: 200,")
R("go: () => coinPlay(25, () => {", "go: () => coinPlay(100, () => {")
R("S.gems = (S.gems || 0) - 25; save();", "S.gems = (S.gems || 0) - 100; save();")
R("(res === 1 ? 50 : res === 0 ? 25 : 0)", "(res === 1 ? 200 : res === 0 ? 100 : 0)")
R("prize('You won', CO ? 50 : money(PRIZE)", "prize('You won', CO ? 200 : money(PRIZE)")
R("prize('Entry back', CO ? 25 : money(FEE)", "prize('Entry back', CO ? 100 : money(FEE)")
R("winPop(CO ? 50 : PRIZE,", "winPop(CO ? 200 : PRIZE,")
R("o.coin ? '50 coins' : money(PRIZE)", "o.coin ? '200 coins' : money(PRIZE)")
R("G.coin ? '50 coins' : money(PRIZE)", "G.coin ? '200 coins' : money(PRIZE)")
# Friend Challenge
R("const FC_STAKES = [{ cur: 'gems', amt: 25 }, { cur: 'gems', amt: 50 }, { cur: 'gems', amt: 100 }, { cur: 'gems', amt: 250 }];", "const FC_STAKES = [{ cur: 'gems', amt: 100 }, { cur: 'gems', amt: 250 }];")
R("cost: FC_STAKES[1].amt", "cost: FC_STAKES[0].amt"); R("stake = o.stake || FC_STAKES[1]", "stake = o.stake || FC_STAKES[0]")
R("st = keep ? keep.st : 1, sel = keep", "st = keep ? keep.st : 0, sel = keep")
R("th: best.k, st: 1, sel", "th: best.k, st: 0, sel"); R("th: k, st: 1, sel", "th: k, st: 0, sel", 2)
R("S.frGemAmt = 25; save(); window.__dxFriend && window.__dxFriend('gems', 25);", "S.frGemAmt = 100; save(); window.__dxFriend && window.__dxFriend('gems', 100);", 2)
R('alt="Friend challenge: win 50 coins against a friend"', 'alt="Friend challenge: win 200 coins against a friend"')
m = re.search(r"const FCH_IMG = '(data:image/jpeg;base64,([^']+))'", s)
im = Image.open(io.BytesIO(base64.b64decode(m[2]))).convert('RGB'); c = im.getpixel((68, 335)); d = ImageDraw.Draw(im); d.rectangle((72, 324, 228, 347), fill=c)
f = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf', 17); d.text((150, 335.5), 'WIN 200 COINS', font=f, fill='#fff', anchor='mm')
o = io.BytesIO(); im.save(o, 'JPEG', quality=92); s = s.replace(m[1], 'data:image/jpeg;base64,' + base64.b64encode(o.getvalue()).decode())
im.save('/tmp/fch.png')
# two stakes share the row
P = 'html:is(#skA1,#skB1,#skC1,#skD1,#skI1,#skJ1,#skM1,#skO1,#skQ1,#skS1,#skU1,html) body:is(#skE1,#skF1,#skG1,#skH1,#skK1,#skL1,#skN1,#skR1,#skT1,#skV1,body) '
i = s.rfind('</body>'); s = s[:i] + '<style>/* stakes100 css */' + P + '#sheet .dxk-fr :has(> [data-dxs]:nth-child(2):last-child){display:grid!important;grid-template-columns:1fr 1fr!important;gap:10px!important} ' + P + '#sheet .dxk-fr :has(> [data-dxs]:nth-child(2):last-child)>[data-dxs]{width:auto!important;max-width:none!important;min-width:0!important;margin:0!important}</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('stakes100 ok')
