"""Come-back pop, story first (Dec 25, 22:59, the user's picture "Milo is safe!"). Runs last, after awayshield.py.
usage: python3 comebackhero.py in.html out.html
- The guard dog (or raccoon) panel fills the top of the card under the ribbon, then one coins line ("Photo Bank / +5 coins"), then the photos in one outlined list with divider lines and no second line of text.
- Blocked reads "Milo is safe!", "David's grab was blocked.", a rule and "1 Guard Dog used". Grabbed keeps its words and countdown in the same layout.
- TEST ONLY: Settings > "Test: guard dog blocks a grab"."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* comebackhero */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
a = s.index("""      ${n ? `<div class="cbk-top"><img src="${STACK}\""""); b = s.index("      ${sp ? `<div class=\"cbk-pan ", a); c = s.index('      <div class="cbk-rows n${rows.length}', b)
top = """      ${n ? `<div class="cbk-top"><img src="${STACK}" alt=""><span><i class="cbk-lab" data-line>${o.line}</i><b data-f="37"><span data-n>+${n}</span> coin${n === 1 ? '' : 's'}</b></span></div>` : ''}
"""
s = s[:a] + s[b:c] + top + s[c:]
R("d.className = 'dpc cbk'; d.dataset.dpc = 1;", "/* comebackhero */ d.className = 'dpc cbk' + (sp ? ' cbk-h' : ''); d.dataset.dpc = 1;")
R("<b>${esc(alName(x.p))}</b><small>${x.sub}</small></span>", "<b data-f=\"23\">${esc(alName(x.p))}</b></span>")
R('<span class="cbk-shd"><img src="${SHD}" alt=""></span>`', '<span class="cbk-shd"><img src="${SHD}" alt=""></span><i class="cbk-tw a"></i><i class="cbk-tw b"></i><i class="cbk-tw c"></i>`')
R("L.innerHTML = `<b class=\"cbk-ok\">✓ ${n} coins collected</b>`;", "L.innerHTML = '<b class=\"cbk-ok\">✓ Collected</b>';")
a = s.index("else t.innerHTML = `<b class=\"cbk-big\">Grab</b>"); b = s.index("; fitT(); };", a)
s = s[:a] + """else t.innerHTML = `<b class="cbk-big${nm.length > 11 ? ' cbk-lg' : ''}" ${nm.length > 11 ? '' : 'data-f="40"'}>${esc(nm)} is</b><b class="cbk-big cbk-safe">safe!</b><small>${esc(rvName(bk.h))}’s grab was blocked.</small><span class="cbk-use"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.500c2.600 1.700 5.300 2.500 8.300 2.700 0 7.600-2.100 13-8.300 16.300C5.800 18.200 3.700 12.800 3.700 5.200 6.700 5 9.400 4.200 12 2.500z" fill="none" stroke="#2A6FF0" stroke-width="2" stroke-linejoin="round"/><path d="M8.300 11.800l2.600 2.600 4.800-5" fill="none" stroke="#2A6FF0" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>1 Guard Dog used</span>`""" + s[b:]
R("while (z > 15 && e.scrollWidth > e.clientWidth + 1) e.style.fontSize = --z + 'px'; });", "e.style.whiteSpace = 'nowrap'; while (z > 14 && e.scrollWidth > e.clientWidth + 1) e.style.fontSize = --z + 'px'; if (e.scrollWidth > e.clientWidth + 1) { e.style.whiteSpace = 'normal'; e.style.fontSize = Math.min(18, +e.dataset.f) + 'px'; } });")
R("<small>${nm.length < 9 ?", "<small data-f=\"15\">${nm.length < 9 ?")
# what earned it, above the number
R("line = (v, k) => `${v} vote${v === 1 ? '' : 's'} across ${k} photo${k === 1 ? '' : 's'}`", "line = v => `${v} new vote${v === 1 ? '' : 's'}`")
R("'From your Photo Bank'", "'Photo Bank'", 2)
R("line: 'Your Photo Bank is full'", "line: 'Photo Bank full'")
# test button
R('<button class="btn quiet block" id="mGr">Test: a rival grabs your photo</button>', '<button class="btn quiet block" id="mGr">Test: a rival grabs your photo</button><button class="btn quiet block" id="mGb">Test: guard dog blocks a grab</button>')
R("  if ($('#mGr')) $('#mGr').onclick", "  if ($('#mGb')) $('#mGb').onclick = () => { closeSheet(); if (!(S.photos || []).some(p => p.s && !p.card && p.s.total < 80)) { toast('Add a photo first'); return; } window.__rlT = 1; (S.photos || []).forEach(p => { p.heldBy = null; p.heldAt = null; }); S.awayNews = null; S.vgJar = Math.max(5, Math.floor(S.vgJar || 0)); save(); $('#segJudge').click(); setTimeout(() => window.__shBlockTest(), 900); };\n  if ($('#mGr')) $('#mGr').onclick")
P = 'html:is(#ckA,#ckB,#ckC,#ckD,#ckE,#ckF,#ckG,html) body:is(#ckH,#ckI,#ckJ,#ckK,#ckL,#ckM,#ckN,body)'
C = """
@ #dp.cbk .cbk-top{gap:14px;padding-top:74px;margin-bottom:9px}
@ #dp.cbk.cbk-h .cbk-top{padding-top:5px}
@ #dp.cbk .cbk-top>img{width:98px}
@ #dp.cbk .cbk-top>span{display:block;min-width:0;text-align:left}
@ #dp.cbk .cbk-top b{display:block;max-width:230px;font-size:37px;line-height:1.02}
@ #dp.cbk .cbk-lab{display:block;padding-left:4px;font:900 21px/1.1 Fraunces,serif;font-variation-settings:'opsz' 9;font-style:normal;color:#1741D6}
@ #dp.cbk .cbk-lab .cbk-ok{display:inline;font-size:21px;color:#16803C}
@ #dp.cbk .cbk-pan,@ #dp.cbk .cbk-pan.b{height:238px;margin:0 -10px 4px;animation:none;zoom:1}
@ #dp.cbk .cbk-pan.g{height:246px}
@ #dp.cbk .cbk-pan::before{border:0;box-shadow:none;border-radius:23px 23px 50% 50%/23px 23px 20px 20px;background:linear-gradient(transparent 86%,rgba(255,255,255,.55)),repeating-conic-gradient(from 4deg at 42% 60%,rgba(255,255,255,.26) 0 7deg,transparent 7deg 19deg),linear-gradient(100deg,#BCA8F5,#D9CCFE)}
@ #dp.cbk .cbk-pan.b::before{background:linear-gradient(transparent 84%,rgba(255,255,255,.6)),repeating-conic-gradient(from 4deg at 40% 60%,rgba(255,255,255,.3) 0 7deg,transparent 7deg 19deg),linear-gradient(100deg,#78C4FD,#B5E0FE)}
@ #dp.cbk .cbk-stg{inset:0;clip-path:inset(-60px 0 0 0 round 0 0 50% 50%/0 0 20px 20px)}
@ #dp.cbk .cbk-all{inset:auto auto 1px 6px;width:200px;height:192px;zoom:1.09}
@ #dp.cbk .b .cbk-all{bottom:3px;left:3px;height:174px;zoom:1.120}
@ #dp.cbk .cbk-say,@ #dp.cbk .b .cbk-say{left:222px;right:8px;top:36px;bottom:6px}
@ #dp.cbk .b .cbk-say{top:28px}
@ #dp.cbk .cbk-big,@ #dp.cbk .b .cbk-big{font-size:34px}
@ #dp.cbk .b .cbk-big{font-size:40px;line-height:.98}
@ #dp.cbk .b .cbk-big.cbk-lg{font-size:21px;line-height:1.05;margin:0}
@ #dp.cbk .b .cbk-big.cbk-safe{font-size:50px;line-height:.92;color:#1741D6}
@ #dp.cbk .b .cbk-say small{margin-top:9px;font-size:17px;line-height:1.05}
@ #dp.cbk .b .cbk-say small.cbk-uh{margin-top:4px;font-size:19px}
@ #dp.cbk .cbk-use{display:flex;align-items:center;justify-content:center;gap:5px;margin-top:10px;padding-top:9px;border-top:1.500px solid #3FA6F7;font:800 15px/1.2 "Nunito Sans",sans-serif;color:#0B1238;white-space:nowrap}
@ #dp.cbk .cbk-use svg{width:19px;height:19px;flex:none}
@ #dp.cbk .cbk-tw{position:absolute;width:17px;height:21px;background:#FFD84A;clip-path:polygon(50% 0,61% 39%,100% 50%,61% 61%,50% 100%,39% 61%,0 50%,39% 39%);opacity:0}
@ #dp.cbk .cbk-tw.a{left:148px;top:-13px}
@ #dp.cbk .cbk-tw.b{left:165px;top:11px;width:12px;height:15px}
@ #dp.cbk .cbk-tw.c{left:16px;top:54px;width:15px;height:19px}
@ #dp.cbk .saved .cbk-tw{opacity:1;animation:chTw 1.8s .3s ease-in-out infinite}
@ #dp.cbk .saved .cbk-tw.b{animation-delay:.8s}
@ #dp.cbk .saved .cbk-tw.c{animation-delay:1.200s}
@ #dp.cbk .cbk-rows{margin:0 2px 4px;padding:3px 9px;border:1.500px solid #EBC667;border-radius:18px;background:#FFFAF0;box-sizing:border-box}
@ #dp.cbk .cbk-rows.n0{display:none}
@ #dp.cbk .cbk-row{gap:13px;margin:0;padding:5px 2px 5px 0;border:0;border-radius:0;background:none;box-shadow:none}
@ #dp.cbk .cbk-row+.cbk-row{border-top:1.500px solid #EBC667}
@ #dp.cbk .cbk-row>img,@ #dp.cbk .sp.n3 .cbk-row>img{width:98px;height:51px;border-radius:12px}
@ #dp.cbk .cbk-rows:not(.sp) .cbk-row>img,@ #dp.cbk .sp.n2 .cbk-row>img,@ #dp.cbk .sp.n1 .cbk-row>img{height:60px}
@ #dp.cbk .cbk-row span b{font-size:23px}
@ #dp.cbk .cbk-say small{max-width:100%}
@ #dp.cbk .cbk-row em{min-width:84px;padding-left:13px;line-height:1.45;gap:9px}
@ #dp.cbk .cbk-more{margin:7px 0 4px}
%m (max-width:405px){ @ #dp.cbk .cbk-pan,@ #dp.cbk .cbk-pan.b{zoom:.92} @ #dp.cbk .cbk-say,@ #dp.cbk .b .cbk-say{left:218px;right:5px} @ #dp.cbk .cbk-row>img,@ #dp.cbk .sp.n3 .cbk-row>img{width:84px} @ #dp.cbk .cbk-row span b{font-size:20px} @ #dp.cbk .cbk-row em{min-width:78px;padding-left:10px;font-size:22px} }
%k chTw{0%,100%{transform:scale(1)}50%{transform:scale(.55) rotate(20deg);opacity:.5}}
""".replace('@ ', P + ' ').replace('%k', '@keyframes').replace('%m', '@media')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* comebackhero css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('comebackhero ok')
