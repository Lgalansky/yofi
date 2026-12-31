"""Every photo shows in My gallery (Dec 31, 17:33, Larry's screenshot: "I added another photo it not showing"). Runs after invitecard.py.
usage: python3 gallerysee.py in.html out.html
- The gallery showed one photo per category; a second Travel photo sat behind the small "Travel" tag with no sign of it. Now the other photos of that category are small tiles under the big one; a tap swaps them. More than six: "+N more" opens the category.
- A photo you just added becomes the big one.
- Bug from grabduel.py: the Photo Grab screen's photo style (`.gv-ph`) also landed on the gallery's big photo, squashed it and covered its name. It now only applies on the Grab screen."""
import sys, re
s = open(sys.argv[1], encoding='utf8').read()
if '/* gallerysee */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
s, n = re.subn(r'(#studio#studio#studio )(\.gv-ph)', r'\1.gv-p \2', s); assert n == 6, n
R("${gcTag(GX.c, L.length)}</div>\n      ${info}</div>", "${gcTag(GX.c, L.length)}</div>\n      ${info}${L.length > 1 ? `<div class=\"gx-t\">${(L.length > 6 ? L.slice(0, 5) : L).map(x => `<button type=\"button\" class=\"${x === p ? 'on' : ''}\" data-gxp=\"${x.id}\" aria-label=\"Show ${esc(alName(x))}, ${x.s.total}\"${x === p ? ' aria-current=\"true\"' : ''}><img src=\"${x.src}\" alt=\"\"><b>${x.s.total}</b></button>`).join('')}${L.length > 6 ? `<button type=\"button\" class=\"ad\" data-gcv=\"${GX.c}\"><i>+${L.length - 5}</i>more</button>` : ''}</div>` : ''}</div>")
R("if (GX.v && !by[GX.v]) GX.v = null; const V = GX.v;", "/* gallerysee */ { const ids = (S.photos || []).map(x => x.id), nw = GX.seen && (S.photos || []).find(x => !GX.seen.includes(x.id) && x.s && !x.card); GX.seen = ids; const nc = nw && has.find(c => by[c].includes(nw)); if (nc) { if (GX.v) { GX.v = nc; GX.vi = nw.id; } GX.c = nc; GX.id = nw.id; } } if (GX.v && !by[GX.v]) GX.v = null; const V = GX.v;")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('gallerysee ok')
