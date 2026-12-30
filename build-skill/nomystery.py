"""No more question marks (Dec 30, 21:13, Larry: "What all these question marks"). Runs last, after dailyrival.py.
usage: python3 nomystery.py in.html out.html
- The journey shows every mission's picture and name from the start; the ones ahead are a little paler and numbered.
- The Vote bar shows the next mission's picture and "Next: Daily Quiz"; the reels land that picture and say "Tap to open"."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* nomystery */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("<b>${sk ? k.st : `Mission ${j + 1}`}</b><u class=\"jn-v\">", "<b>${k.st}</b><u class=\"jn-v\">")
R("`<b>${seen ? k.st : `Mission ${j + 1}`}</b>${sk && !dn", "`<b>${k.st}</b>${sk && !dn")
R("${p ? p.src : seen ? k.img() : QM}", "${p ? p.src : k.img()}")
R("    const chal = () =>", "    /* nomystery */ const nxK = () => { const d = dy(); return DS[d.i < d.L.length ? d.L[d.i] : d.sk[0]]; };\n    const chal = () =>")
R("${last && !d.sk.length ? (window.__MCX || {}).coins || QM : QM}\" class=\"dy-q\"", "${last && !d.sk.length ? (window.__MCX || {}).wrap : nxK().img()}\" class=\"dy-q${last && !d.sk.length ? ' ct' : ''}\"")
R("${last && !d.sk.length ? `Then ${FIN} coins` : `${v} of ${GN} votes`}", "${last && !d.sk.length ? `Then cards and ${FIN} coins` : `Next: ${nxK().st}`}")
R("img: QM, nm: 'New mission', full: 1, act: 'Tap to reveal', gift: 1", "img: nxK().img(), nm: nxK().st, full: 1, act: 'Tap to open', gift: 1")
P = 'html:is(#nqA,#nqB,#nqC,#nqD,#nqE,#nqF,#nqG,#nqH,#nqI,#nqS,#nqT,html) body:is(#nqJ,#nqK,#nqL,#nqM,#nqN,#nqO,#nqP,#nqQ,#nqR,#nqU,body) '
i = s.rfind('</body>'); s = s[:i] + '<style>/* nomystery css */' + ','.join(P + x for x in ['.mr.jn .lk .jn-o>img', '.mr.jn .on[data-mrvote] .jn-o>img']) + '{transform:none!important}' + P + '.mr.jn .lk .jn-o{filter:saturate(.7) brightness(1.06)}' + P + '.mr.jn .lk .jn-o>img{opacity:.88}' + P + '#gmV .mr-tl.c img.dy-q.ct{object-fit:contain!important}</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nomystery ok')
