"""Sign-up pop in the user's own design (Dec 24, sent as a picture): "Enter Biscuit for free". Runs after livepop.py.
usage: python3 signcard.py in.html out.html
Shares the ribbon, framed photo and medal with the live pop through window.__lvTop."""
import sys, re
s = open(sys.argv[1], encoding='utf8').read()
if '/* signcard */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
def take(a, b, new, inc=False):  # move a block out, leave new in its place
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); i = s.index(a); j = s.index(b, i) + (len(b) if inc else 0); x = s[i:j]; s = s[:i] + new + s[j:]; return x
# ---- shared top: ribbon, photo, medal ----
m = re.search(r"/\* livepop \*/ const A = (\{[^}]*\}), v = q\.s\.total", s); art = m.group(1); s = s[:m.start()] + "/* livepop */ const v = q.s.total" + s[m.end():]
tone = take("    const tone = v >= 90 ? ['#F6EFFF'", "})();\n", "", True)
top = take('      <div class="rb"><img src="${A.ribbon}"', '      <div class="pay">', "      ${window.__lvTop(q, `${nm} is live!`, theme, ic, LVCF)}\n")
fit = take("const fit = () => { try { const x = c.querySelector('.rb text')", "setTimeout(fit, 250);", "window.__lvFit(c);", True)
cf = re.search(r'<svg class="cf".*?</svg>', top, re.S).group(0); top = top.replace(cf, '${cf}').replace('A.ribbon', 'LVA.ribbon').replace('${nm} is live!', '${title}').replace('${fs}', '82')
R("${A.coins}", "${LVA.coins}"); R("${A.gold}", "${LVA.gold}")
R("  window.__lvCombo = (P, cn) =>", "  /* signcard */ const LVA = " + art + ", LVCF = `" + cf + "`;\n  window.__lvTop = (q, title, theme, ic, cf) => { const v = q.s.total;\n" + tone + "    return `" + top.strip() + "`; };\n  window.__lvFit = c => { " + fit + " };\n  window.__lvCombo = (P, cn) =>")
# ---- the sign-up card ----
i = s.index("  function signPop() {"); j = s.index("  function later() {", i); f = s[i:j]
ap, gg, em = re.findall(r'<button class="fv-sso \w+" data-v="\w+">(<svg.*?</svg>)', f, re.S)
SP = '<svg class="cf" viewBox="0 0 780 330" aria-hidden="true"><g fill="#F6BE2E"><path d="M42 26q4 22 24 26-20 4-24 26-4-22-24-26 20-4 24-26z"/><path d="M728 132q4 22 24 26-20 4-24 26-4-22-24-26 20-4 24-26z"/></g></svg>'
a0 = f.index("    const d = pop(`"); a1 = f.index("    const err = m =>")
f = f[:a0] + """    const d = pop(`<div class="lvn sn" role="group" aria-label="Create a free account">${window.__lvTop(P, `Enter ${nm} for free`, TN(P), TI(P), '""" + SP + """')}
      <button type="button" class="x" data-x aria-label="Close">✕</button>
      <p class="say">Create a free account to enter ${nm} and track every vote.</p>
      <label class="fv-18"><input type="checkbox" id="fv18"><span>I’m 18 or older</span></label><p class="fv-err" id="fvErr"></p>
      <button type="button" class="fv-sso ap" data-v="apple">""" + ap + """Continue with Apple</button><button type="button" class="fv-sso gg" data-v="google">""" + gg + """Continue with Google</button><button type="button" class="fv-sso em" data-v="email">""" + em + """Continue with email</button>
      <div class="fv-emf" id="fvEm" hidden><input id="fvH" placeholder="Username" maxlength="24" autocomplete="username"><input id="fvE" type="email" placeholder="you@example.com" autocomplete="email"><button type="button" class="mk" id="fvMk">Create account</button></div>
      <button type="button" class="lk" id="fvLater">Keep voting without signing up</button><small class="pv">Preview only. No account will be created and no photo will be shared.</small></div>`, 'snc');
    window.__lvFit(d);
""" + f[a1:]
f = f.replace('Please confirm you’re 18 or over.', 'Please confirm you’re 18 or older.')
s = s[:i] + f + s[j:]
# no account, no entry: don't say the photo is live
R("function later() { S.fvStage = 'done'; S.fvLater = 1; save(); close(); }", "function later() { S.fvStage = 'done'; S.fvLater = 1; try { if (Array.isArray(S.liveShown) && !S.liveShown.includes(P.id)) S.liveShown.push(P.id); } catch (e) {} save(); close(); }")
R("Math.min(82, 40 * 585 / w)", "Math.min(82, 40 * 615 / w)")
# ---- looks: the live pop's rules, plus its own ----
k = s.index('<style>/* livepop */') + len('<style>/* livepop */'); live = s[k:s.index('</style>', k)]; live = live[:live.index('@keyframes')]
B = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv'; C = B + ' .lvn.sn'
u = lambda n: f'calc(var(--u)*{n})'; SAN = '"Nunito Sans",sans-serif'; SER = "Fraunces,Georgia,serif;font-variation-settings:'opsz' 9"
css = live.replace('#coach .lvn', '#fv .lvn') + B + ' .fv-pop:has(.sn){background:rgba(11,20,48,.88)!important;backdrop-filter:none!important;overflow:hidden auto!important}' + \
 B + ' .fv-card.snc{width:auto!important;max-width:none!important;max-height:none!important;margin:auto!important;padding:0!important;border:0!important;background:none!important;box-shadow:none!important;overflow:visible!important;animation:none!important}'
for a, b in [('', f'margin-top:{u(84)};padding:{u(56)} {u(62)} {u(34)}'), (' .ph', f'height:{u(500)};margin:0 {u(-24)}'), (' .fr', f'width:{u(540)};height:{u(446)};top:{u(18)};left:{u(142)}'), (' .md', f'left:{u(572)};top:{u(274)};width:{u(178)}'), (' .md b', f'top:{u(50)};font-size:{u(82)}'), (' .cf', f'top:{u(110)}'),
 (' .x', f'position:absolute;right:{u(18)};top:{u(-40)};z-index:6;display:grid;place-items:center;width:{u(78)};height:{u(78)};padding:0;border:0;border-radius:50%;background:#fff;box-shadow:0 {u(4)} {u(12)} rgba(0,0,0,.35);font:900 {u(40)}/1 {SAN};color:#07124A;cursor:pointer'),
 (' .say', f'margin:0 {u(-24)} {u(30)};font:900 {u(39.5)}/1.24 {SAN};color:#07124A;text-align:center'),
 (' .fv-18', f'display:flex;align-items:center;justify-content:center;gap:{u(24)};margin:0 0 {u(34)};padding:0;background:none;border:0;font:900 {u(41)}/1.1 {SAN};color:#07124A;cursor:pointer'), (' .fv-18 span', 'font:inherit;color:inherit'), (' .fv-18 input', f'appearance:none;-webkit-appearance:none;flex:none;display:grid;place-items:center;width:{u(50)};height:{u(50)};margin:0;border:{u(3)} solid #26345F;border-radius:{u(8)};background:#fff'), (' .fv-18 input:checked', 'background:#1150EA;border-color:#1150EA'), (' .fv-18 input:checked::after', f'content:"✓";font:900 {u(38)}/1 {SAN};color:#fff'),
 (' .fv-err', f'margin:{u(-18)} 0 {u(18)};font:900 {u(32)}/1.2 {SAN};color:#C0262D;text-align:center'), (' .fv-err:empty', 'display:none'),
 (' .fv-sso', f'display:flex;align-items:center;justify-content:center;gap:{u(28)};width:100%;height:{u(100)};margin:0 0 {u(19)};padding:0;border:{u(3)} solid #A9B4D0;border-radius:99px;background:#fff;box-shadow:none;font:900 {u(41)}/1 {SAN};color:#07124A;cursor:pointer'), (' .fv-sso[hidden]', 'display:none'), (' .fv-sso.ap', 'border-color:#0A1020;background:linear-gradient(#131A2A,#05080F);color:#fff'), (' .fv-sso svg', f'width:{u(56)};height:{u(56)};margin:0'),
 (' .fv-emf input', f'display:block;width:100%;height:{u(94)};margin:0 0 {u(16)};padding:0 {u(32)};box-sizing:border-box;border:{u(3)} solid #A9B4D0;border-radius:{u(30)};background:#fff;font:800 max(16px,{u(36)})/1 {SAN};color:#07124A'), (' .mk', f'width:100%;height:{u(104)};margin:0 0 {u(16)};border:0;border-radius:99px;background:linear-gradient(#2A6BFF,#0B3FE0 52%,#0832C4);box-shadow:0 {u(6)} 0 #061F80;font:900 {u(48)}/1 {SER};color:#fff;cursor:pointer'),
 (' .lk', f'display:block;margin:{u(28)} auto {u(28)};padding:0 0 {u(3)};border:0;border-bottom:{u(4)} solid #0B46E0;background:none;font:900 {u(41)}/1.1 {SAN};color:#0B46E0;cursor:pointer;white-space:nowrap'), (' .pv', f'display:block;margin:0;font:700 {u(28)}/1.18 {SAN};color:#4A5478;text-align:center')]:
    css += C + a + '{' + ''.join(p + ('!important;' if '!important' not in p and p.strip() else ';') for p in b.split(';')) + '}'
i = s.rindex('</body>'); s = s[:i] + '<style>/* signcard css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('signcard ok')
