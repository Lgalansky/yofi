"""A card pack lands when a bar fills, not halfway through one (Dec 27, 00:03, user: "I also had card packs reveal before I got close to ending voting"). Runs last, after missionsync.py.
usage: python3 packbar.py in.html out.html
- The pack's voting mission shows as two full bars: "Vote 10 times" ends with the pack, then "Vote 10 more times" ends with the next step. Same total votes. With a full album there is no pack, so it stays one bar."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* packbar */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("""const mark = k => pk(k) ? `<em class="mr-half">${window.__albPk}</em>` : '';""",
  """/* packbar */ const part = (k, m) => { if (k.tap !== vote || !k.pack) return null; const h = half(k), v = val(k, m); return pk(k) ? { n: h, v: Math.min(h, v), t: `Vote ${h} times` } : gotPk(k) ? { n: k.n - h, v: Math.max(0, v - h), t: `Vote ${k.n - h} more times` } : null; };
    const ttl = (k, m) => (part(k, m) || {}).t || k.t(), cnt = (k, m) => { const p = part(k, m); return p ? `${p.v}/${p.n}` : `${val(k, m)}/${k.n}`; }, fill = (k, m) => { const p = part(k, m); return p ? Math.max(4, Math.round(p.v / p.n * 100)) : pct(k, m); };""")
R("h > k.n - v ? `${v} of ${k.n} votes` : k.s(v); };", "(p => p && (h > p.n - p.v || p.n - p.v > 3) ? `${p.v} of ${p.n} votes` : h > k.n - v ? `${v} of ${k.n} votes` : k.s(v))(part(k, m)); };")
# vote card
R("`${tile(k)}<div class=\"mr-tx\"><h3>${k.t()}</h3>", "`${tile(k)}<div class=\"mr-tx\"><h3>${ttl(k, m)}</h3>")
R("""<span class="mr-bar"><i style="width:${pct(k, m)}%"></i>${mark(k)}</span><p>""", """<span class="mr-bar"><i style="width:${fill(k, m)}%"></i></span><p>""")
# missions page
R("""<h3>${k.t()}</h3></div>${pk(k)""", """<h3>${ttl(k, m)}</h3></div>${pk(k)""")
R("""<span class="mr-bar"><i style="width:${pct(k, m)}%"></i>${mark(k)}</span><em>${k.pg ? k.pg() : `${val(k, m)}/${k.n}`}</em>""", """<span class="mr-bar"><i style="width:${fill(k, m)}%"></i></span><em>${k.pg ? k.pg() : cnt(k, m)}</em>""")
R("""<em class="no">${j + 1}</em>` : ''}<b>${s.st}</b></button>`""", """<em class="no">${j + 1}</em>` : ''}<b>${c === 'cu' && !fin && part(s, m) ? ttl(s, m) : s.st}</b></button>`""")
R("return c ? [c.lv, c.i, val(c.k, c.m),", "return c ? [c.lv, c.i, val(c.k, c.m), c.m.pkd || 0,")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('packbar ok')
