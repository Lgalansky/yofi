"""The Photo Bank bars end in the level you're heading for, not a star (Jan 1, 12:47, Larry: "Why does photo bank have star at end of progress bar"). Runs after scoremed.py, before soundkit.py.
usage: python3 bankgem.py in.html out.html
- The star stood for the next level but never said so. Now it is the same blue 80 diamond (purple 90 for Elite, the gold medal for 70) as the bars in My gallery.
- Under 80 the bar fills the same way as in My gallery, so one photo shows one amount of progress."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* bankgem */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
a = s.index('return `<span class="pn-pg"><i style="width:${Math.max(8'); z = s.index("coins per vote</small>`; };", a)
s = s[:a] + '''/* bankgem */ const fill = nx === 80 ? (v - 40) / 40 : (v - lo) / (nx - lo), end = nx < 80 ? (window.__gxMed ? window.__gxMed(nx) : nx) : `<svg viewBox="0 0 80 70" aria-hidden="true"><path d="M17 2h46l15 21-38 45L2 23z" class="a"/><path d="M17 2h46l15 21H2z" class="b"/><path d="M28 23 40 2l12 21-12 45z" class="c"/></svg><b>${nx}</b>`; return `<span class="pn-pr"><span class="pn-pg"><i style="width:${Math.max(6, Math.min(94, fill * 100))}%"></i></span><span class="pn-gm${nx >= 90 ? ' el' : nx < 80 ? ' md' : ''}" role="img" aria-label="${esc(bn)} at ${nx}">${end}</span></span><small class="pn-nx">${esc(bn)} earns ${GAL.BASE * galMult(nx)} ''' + s[z:]
H = 'html:is(#ckA,#ckB,#ckC,#ckD,#ckE,#ckF,#ckG,html) body:is(#ckH,#ckI,#ckJ,#ckK,#ckL,#ckM,#ckN,body) '
css = '''@.pn-pr{display:flex!important;width:100%;box-sizing:border-box;align-items:center;gap:7px;margin:3px 0 1px}@.pn-pr .pn-pg{flex:1 1 0;width:auto!important;min-width:0;margin:0}@.pn-gm{position:relative;flex:none;display:grid;place-items:center;width:38px;height:33px}@.pn-gm>svg{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 2px 2px rgba(20,60,120,.35))}@.pn-gm .a{fill:#5CB9F2;stroke:#2F8FD6;stroke-width:2.5;stroke-linejoin:round}@.pn-gm .b{fill:#C9EDFF}@.pn-gm .c{fill:#9ADBFB}@.pn-gm.el .a{fill:#A77BE6;stroke:#7B4BC4}@.pn-gm.el .b{fill:#E6D6FF}@.pn-gm.el .c{fill:#CDB0F7}@.pn-gm>b{position:relative;margin-top:-5px;font:900 16px/1 Fraunces,Georgia,serif;color:#07123F}
@.pn-gm.md{width:32px;height:40px}@.pn-gm.md .gx-m{position:relative;display:block;width:32px;font-size:14px}@.pn-gm.md .gx-m svg{display:block;width:100%}@.pn-gm.md .gx-m b{position:absolute;left:0;right:0;top:0;aspect-ratio:1;display:grid;place-items:center;font:900 1em/1 Fraunces,Georgia,serif;color:#07123F}'''.replace('@', H)
i = s.rfind('</body>'); s = s[:i] + '<style>/* bankgem css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('bankgem ok')
