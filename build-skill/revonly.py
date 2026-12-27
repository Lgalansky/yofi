"""Reverse only shows in a duel when you are poisoned (Dec 27, 12:40, Larry). Runs last, after accmeter.py.
usage: python3 revonly.py in.html out.html
- The panel under a live duel shows one card, Poison. Once it is used (or in a cash duel without one) the prize line takes its place.
- Reverse appears only in "Maya sent Poison!", owned or for 250 coins as before. It can still be bought ahead in My Duel Cards and added before a cash duel."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* revonly */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
R("return `<div class=\"pcs\"><h4>", "/* revonly */ return `<div class=\"pcs one\"><h4>")
R("${c('psn', `Take ${n} ${w}s off ${nm}`)}${c('rev', 'Send Poison back')}</div></div>`; };", "${c('psn', `Take ${n} ${w}s off ${nm}`)}</div></div>`; };")
R("b.innerHTML = ON && (SELL || HD.psn + HD.rev > 0) ? DC.cells(X, T3, W, B, SELL ? (used ? 'rev' : 'psn rev') : '', FREE && !used ? 'A free Poison for you!' : 'Your cards') :", "b.innerHTML = ON && !used && (SELL || HD.psn > 0) ? DC.cells(X, T3, W, B, SELL ? 'psn' : '', FREE ? 'A free Poison for you!' : B.psn > 0 ? 'Your card' : 'Get a Poison') :")
i = s.index("        if (k === 'rev') { const q = show('ask', DC.pan('rev', 'pur', 'Get a Reverse?'"); j = s.index("if (used) { toast('One Poison per duel'); return; } ask(`Poison ${X}?`", i); s = s[:i] + "        } " + s[j:]
css = r'''
@ #gb .pcs.one>div{grid-template-columns:1fr} @ #gb .pcs.one .pcl{gap:calc(var(--u)*26);padding:0 calc(var(--u)*30) 0 calc(var(--u)*60)} @ #gb .pcs.one .pcl>u{left:calc(var(--u)*216)} @ #gb .pcs.one .pcl>span:last-child{font-size:calc(var(--u)*60);line-height:1.12} @ #gb .pcs.one h4{white-space:nowrap}
'''
P = 'html:is(#roA1,#roB1,#roC1,#roD1,#roI1,#roJ1,#roM1,#roO1,#roQ1,html) body:is(#roE1,#roF1,#roG1,#roH1,#roK1,#roL1,#roN1,#roR1,body) '
css = css.replace('@ #', P + '#')
i = s.rfind('</body>'); s = s[:i] + '<style>/* revonly css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('revonly ok')
