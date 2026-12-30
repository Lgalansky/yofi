"""Rename (Dec 31, 09:49, Larry: "We need to rename it to new photo daily free roll. Only available for new photos"). Runs after rollnew.py.
usage: python3 rollname.py in.html out.html
- Daily Free Roll is now "New Photo Daily Free Roll" wherever it is named. Sentences after that may still say "the Free Roll".
- The page says it is only for new photos, and the trophy tile's pill reads NEW PHOTO (art/frl-tile.jpg, made from frl-tile.svg)."""
import sys, os, re, base64
H = os.path.dirname(os.path.abspath(__file__)); s = open(sys.argv[1], encoding='utf8').read()
if '/* rollname css */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
s, k = re.subn(r'(?<!// )(?<!New Photo )Daily Free Roll(?! page: one line)', 'New Photo Daily Free Roll', s); assert k > 15, k
R("Daily Freeroll</h2><p><b>$100</b>", "New Photo Daily Free Roll</h2><p><b>$100</b>")
R("'Free entry • No minimum votes'", "'Free entry • Only for new photos'")
R("<i>📷</i>Add a new photo every day. It’s free to enter", "<i>📷</i>Only for new photos. Add one every day, free")
R("free. Your photo only faces", "free. Only new photos can enter. Your photo only faces")
m = re.search(r"FRL_IMG = '(data:image/jpeg;base64,[^']+)'", s); new = 'data:image/jpeg;base64,' + base64.b64encode(open(f'{H}/art/frl-tile.jpg', 'rb').read()).decode()
print('tile copies', s.count(m.group(1))); s = s.replace(m.group(1), new)
s = s.replace("row(8, 'New Photo Daily Free Roll'", "row(8, 'New Photo<br>Daily Free Roll'")
R("<u>$100</u> · New photo", "<u>$100</u> cash prize", 2)
R("<b>${k.st}</b><u class=\"jn-go\">", "<b${x === 'roll' ? ' class=\"rn-l\"' : ''}>${k.st}</b><u class=\"jn-go\">")
R("<b>${k.st}</b><u class=\"jn-v\">", "<b${x === 'roll' ? ' class=\"rn-l\"' : ''}>${k.st}</b><u class=\"jn-v\">")
R("`<b>${k.st}</b>${sk && !dn", "`<b${x === 'roll' ? ' class=\"rn-l\"' : ''}>${k.st}</b>${sk && !dn")
P = 'html:is(#rnA,#rnB,#rnC,#rnD,#rnE,#rnF,#rnG,#rnH,#rnI,#rnJ,#rnK,#rnL,#rnM,html) body:is(#rnN,#rnO,#rnP,#rnQ,#rnR,#rnS,#rnT,#rnU,#rnV,#rnW,#rnX,body) '
css = P + '.mr.jn .jn-s b.rn-l{font-size:12.500px!important;padding-left:8px!important;padding-right:8px!important;white-space:nowrap}' + P + '#gallery .gx-tn .tn-r .tn-m>b{line-height:1.15!important}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* rollname css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('rollname ok', k)
