"""Add a photo page: the game (today's Free Roll) comes first (Dec 24, 19:32, user: "Move game of the week to top of add a photo"). Runs last, after direct.py.
usage: python3 freetop.py in.html out.html"""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* freetop' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
R("</button>`).join('')}</div>${ban}\n      <footer>", "</button>`).join('')}</div>\n      <footer>")
R("coins</b></div>` : ''}\n      <section class=\"wk\">", "coins</b></div>` : ''}${ban}\n      <section class=\"wk\">")
A = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #dp.adp'; a = lambda n: f'calc(var(--a)*{n})'
css = f'{A} .ad-f{{margin:0 0 {a(11)}}}{A} .q{{margin:{a(14)} 0 {a(11)}}}{A} .g{{margin-bottom:{a(4)}}}{A} footer{{padding-top:{a(10)}}}' \
      f'@media (max-height:850px){{{A} .g img{{height:{a(76)}}}{A} .g button:nth-child(n+5) img{{height:{a(80)}}}{A} .wk{{padding:{a(10)} {a(14)}}}{A} .wk p{{margin:{a(9)} 0}}{A} .wk u{{margin-top:{a(9)}}}}}'
i = s.rindex('</body>'); s = s[:i] + '<style>/* freetop */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('freetop ok')
