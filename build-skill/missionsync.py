"""Mission counts agree everywhere (Dec 26, 23:21, user: "I noticed in voting the missions where not synchronised"). Runs last, after twochip.py.
usage: python3 missionsync.py in.html out.html
- Before: a pending duel result set the vote count to 0, and a finished duel pulled it back to at most n-10. Votes looked lost.
- Now every vote counts at once and the count never goes back. The rule "10 votes between games" stays: if a duel was just played, the bar fills and the card says "Pairs in 4 votes".
- A pack mark sits halfway on the bar, because the text under it counts to the pack. Vote card, Missions page, Cards page and reels all read the same numbers."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* missionsync */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# the count is the count
R("const gap = (m, n, v) => wd() ? 0 : m.gv == null ? v : Math.max(0, Math.min(v, n - 10 + (S.votes || 0) - m.gv));",
  "/* missionsync */ const gap = (m, n, v) => Math.max(0, v); // votes always count\n    const hold = (k, m) => k.tap !== vote || k.free ? 0 : wd() ? 1e9 : m.gv == null ? 0 : Math.max(0, 10 - ((S.votes || 0) - m.gv)); // votes still needed between two games\n    const toGo = (k, m) => Math.max(k.n - (k.v(m) || 0), hold(k, m)), done = (k, m) => (k.v(m) || 0) >= k.n && !hold(k, m);\n    const pkGo = (k, m) => Math.max(half(k) - (k.v(m) || 0), 3 - ((S.votes || 0) - popV)); // votes to the card pack\n    const nextNm = (k, L, m) => k.fin ? L.prize : k.nx ? k.nx.st : L.m[m.i + 1] && L.m[m.i + 1].pop ? L.m[m.i + 1].st.replace(/^Play /, '') : 'Next mission';\n    const line = (k, L, m) => { const v = val(k, m), h = hold(k, m); return pk(k) && v < k.n ? (x => x > 0 ? `Card pack in ${x} vote${x === 1 ? '' : 's'}` : 'Your pack is coming')(pkGo(k, m)) : v >= k.n && h > 0 ? (h > 1e6 ? 'Waiting for your duel' : `${nextNm(k, L, m)} in ${h} vote${h === 1 ? '' : 's'}`) : h > k.n - v ? `${v} of ${k.n} votes` : k.s(v); };\n    const mark = k => pk(k) ? `<em class=\"mr-half\">${window.__albPk}</em>` : '';")
# only steps that lead to a game or a pop wait for the ten votes
R("L.m.forEach((k, j) => { if (k.tap === vote && L.m[j + 1] && L.m[j + 1].pop) { const v0 = k.v; k.v = m => gap(m, k.n, v0(m)); } });", "L.m.forEach((k, j) => { if (k.tap === vote && !(L.m[j + 1] && L.m[j + 1].pop)) k.free = 1; });")
# vote card
R("we = (k.fin || k.mid) && wd(), W = we && wcard(we);", "we = (k.fin || k.mid || (k.tap === vote && !k.free && val(k, m) >= k.n)) && wd(), W = we && wcard(we);")
R("we = (q.k.fin || q.k.mid) && wd(); if (we &&", "we = (q.k.fin || q.k.mid || (q.k.tap === vote && !q.k.free && val(q.k, q.m) >= q.k.n)) && wd(); if (we &&")
R("""`<span class="mr-bar"><i style="width:${pct(k, m)}%"></i></span><p>${pk(k) ? (x => x > 0 ? `Card pack in ${x} vote${x === 1 ? '' : 's'}` : 'Your pack is coming')(half(k) - val(k, m)) : k.s(val(k, m))}</p>`""",
  """`<span class="mr-bar"><i style="width:${pct(k, m)}%"></i>${mark(k)}</span><p>${line(k, L, m)}</p>`""")
# missions page: same bar, same words
R("""<div class="mr-pg"><span class="mr-bar"><i style="width:${pct(k, m)}%"></i></span><em>${k.pg ? k.pg() : `${val(k, m)}/${k.n}`}</em></div>` : ''}""",
  """<div class="mr-pg"><span class="mr-bar"><i style="width:${pct(k, m)}%"></i>${mark(k)}</span><em>${k.pg ? k.pg() : `${val(k, m)}/${k.n}`}</em></div>${k.tap === vote && !pk(k) && ((val(k, m) >= k.n && hold(k, m) > 0)) ? `<p class="mr-ln">${line(k, L, m)}</p>` : ''}` : ''}""")
R("return c ? [c.lv, c.i, val(c.k, c.m), pct(c.k, c.m),", "return c ? [c.lv, c.i, val(c.k, c.m), pct(c.k, c.m), c.k.tap === vote ? line(c.k, c.L, c.m) : '', !!c.k.fin, !!c.k.mid,")
R("<span class=\"mr-rw pk\">${window.__albPk}Card pack</span>", "<span class=\"mr-rw pk\">${window.__albPk}${val(k, m) < k.n && pkGo(k, m) > 0 ? `Pack in ${pkGo(k, m)} vote${pkGo(k, m) === 1 ? '' : 's'}` : 'Card pack'}</span>")
# finishing, the reels and the Cards page
R("if (!c || val(c.k, c.m) < c.k.n) { since = 0; return; }", "if (!c || !done(c.k, c.m)) { since = 0; return; }")
R("return !!c.k.pop && c.k.v(c.m) >= c.k.n;", "return !!c.k.pop && done(c.k, c.m);")
R("const left = k.n - (k.v(m) || 0); if (left < 1) return null; let P;", "const left = toGo(k, m); if (left < 1 || left > 1e6) return null; let P;")
R("const L2 = Math.max(half(k) - (k.v(m) || 0), 3 - ((S.votes || 0) - popV));", "const L2 = pkGo(k, m);")
R("return { n: Math.max(0, half(c.k) - (c.k.v(c.m) || 0)) };", "return { n: Math.max(0, pkGo(c.k, c.m)) };")
css = r'''
@ .mr-bar{position:relative} @ .mr-bar:has(.mr-half){overflow:visible!important} @ .mr-half{position:absolute;left:50%;top:50%;width:20px;height:25px;margin:-13px 0 0 -10px;padding:0!important;background:none!important;border:0!important;transform:rotate(-8deg);line-height:0} @ .mr-half svg{width:100%!important;height:100%!important;display:block;margin:0!important}
@ .mr-cd .mr-ln{margin:5px 0 0;font:800 15px/1.2 "Nunito Sans",sans-serif;color:#14213D;text-align:left}
'''.replace('@ .', 'html:is(#myA,#myB,#myC,#myD,#myI,html) body:is(#myE,#myF,#myG,#myH,#myK,body) .')
i = s.rfind('</body>'); s = s[:i] + '<style>/* missionsync css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('missionsync ok')
