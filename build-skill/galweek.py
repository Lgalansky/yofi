"""Complete the week on the Gallery page (Dec 25, 21:35, user: "Is that steak hidden. Should it show in the gallery too", "Weekly complete", "The steel may need to be ontop of the photo", "Yes" to the pictures). Runs last, after galcat.py.
usage: python3 galweek.py in.html out.html
A card above the big photo: seven days, a blue + on today, and what today's photo wins (or how many more days to the next prize that can still be reached). Once today is
done it shrinks to one line; tapping that opens the days again. Same days and prizes as before (WK, WKP). The name "Complete the week" replaces "1-day streak" and "Your week"."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* galweek */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("  /* galcard */ const GCI =", r"""  /* galweek */ const gwCard = () => { const w = WK(), n = wkN(), d0 = dI(), dn = !!w.f[d0], max = n + 7 - d0 - (dn ? 1 : 0), nx = [3, 5, 7].find(x => x > n && x <= max), left = nx - n, C = '<i class="gm-coin"></i>', what = { 3: `200 ${C}`, 5: `500 ${C}`, 7: 'free $5 entry' }[nx], ok = '<svg viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="15.500" fill="#1E9BF0" stroke="#EBA91C" stroke-width="2.600"/><path d="M11 18.500l5 5 9.500-10" fill="none" stroke="#fff" stroke-width="3.600" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    const line = n >= 7 ? 'All 7 done!' : !nx ? 'New week on Monday' : !dn && left === 1 ? `Today wins ${what}` : `${left} more to ${what}`;
    const days = `<span class="gw-d">${WKD.map((x, i) => { const f = w.f[i], t = i === d0; return `<span class="${!f && i < d0 ? 'off' : ''}">${f ? ok : `<svg viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="15.500" fill="${t ? '#0F4BF0' : 'none'}" stroke="${t ? '#fff' : '#1B2F6B'}" stroke-width="2.600"${i < d0 ? ' stroke-dasharray="4 4"' : ''}/>${t ? '<path d="M18 11v14M11 18h14" stroke="#fff" stroke-width="3.600" stroke-linecap="round"/>' : ''}</svg>`}${t ? 'Today' : x}</span>`; }).join('')}</span>`;
    if (!dn) return `<button type="button" class="gw" data-gxadd aria-label="Complete the week. Add today’s photo"><span class="gw-h"><b>Complete the week</b><span class="gw-r">${line}</span></span>${days}</button>`;
    return `<button type="button" class="gw dn" data-gww aria-expanded="${!!GX.wo}"><span class="gw-h"><b>${ok}Complete the week</b><span class="gw-r">${GX.wo ? line : `${n} of 7`}<svg class="cv${GX.wo ? ' up' : ''}" viewBox="0 0 40 24" aria-hidden="true"><path d="M5 5l15 14L35 5" fill="none" stroke="#07123F" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg></span></span>${GX.wo ? days : ''}</button>`; };
  /* galcard */ const GCI =""")
R("data-gxadd><i>+</i>Add photo</button></div>\n      <div class=\"gc-card\"><div class=\"gv-ph\">", "data-gxadd><i>+</i>Add photo</button></div>${gwCard()}\n      <div class=\"gc-card\"><div class=\"gv-ph\">")
R("    g.querySelectorAll('[data-gcv]').forEach(", "    g.querySelectorAll('[data-gww]').forEach(b => { b.onclick = () => { GX.wo = !GX.wo; re(false); }; });\n    g.querySelectorAll('[data-gcv]').forEach(")
R("const title = !n ? 'Start your streak' : run === n ? `${n}-day streak` : `${n} day${n > 1 ? 's' : ''} this week`, max", "const title = 'Complete the week', max")
R("<div class=\"wk-h\"><span>Your week</span>", "<div class=\"wk-h\"><span>Complete the week</span>")
R("small: 'Your week', big: `${q.n} of 7`", "small: 'Complete the week', big: `${q.n} of 7`")
Z = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #studio .mw.gx.gx.gx'
u = lambda n: f'calc(var(--g)*{n})'; SER = "Fraunces,Georgia,serif;font-variation-settings:'opsz' 9"; SAN = '"Nunito Sans",sans-serif'; N = '#07123F'
rules = [(' .gw', f'display:block;width:100%;margin:0 0 {u(24)};padding:{u(20)} {u(26)} {u(18)} {u(30)};border:{u(5)} solid #1E6BE0;border-radius:{u(38)};background:#D3E7FE;color:{N};text-align:left;box-sizing:border-box'), (' .gw.dn', f'padding:{u(15)} {u(26)} {u(15)} {u(22)}'),
 (' .gw-h', 'display:flex;align-items:center;justify-content:space-between'), (' .gw-h b', f'display:flex;align-items:center;gap:{u(14)};font:900 {u(41)}/1.1 {SER};color:{N};white-space:nowrap'), (' .gw-h b svg', f'width:{u(50)};height:{u(50)}'), (' .gw-h .gw-r', f'display:flex;align-items:center;gap:{u(8)};font:900 {u(32)}/1 {SAN};font-style:normal;color:{N};white-space:nowrap'), (' .gw-h .gm-coin', f'width:{u(38)}!important;height:{u(38)}!important;margin:0!important;flex:none'), (' .gw-h .cv', f'width:{u(28)};height:{u(17)};margin-left:{u(10)}'), (' .gw-h .cv.up', 'transform:scaleY(-1)'),
 (' .gw-d', f'display:grid;grid-template-columns:repeat(7,1fr);margin-top:{u(18)};text-align:center'), (' .gw-d>span', f'font:900 {u(28)}/1 {SAN};color:{N}'), (' .gw-d svg', f'display:block;width:{u(70)};height:{u(70)};margin:0 auto {u(11)}'), (' .gw-d .off', 'opacity:.5')]
css = ''.join(Z + a + '{' + b + '}' for a, b in rules)
i = s.rindex('</body>'); s = s[:i] + '<style>/* galweek css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('galweek ok')
