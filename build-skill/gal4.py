# Skill preview: a collection holds 4 photos (user request: "add a 4th photo per page"), filling the gallery's 2×2 page.
#  - A collection is full with 4 photos; Gold / Diamond / Platinum need all four at 70 / 80 / 90+.
#  - Every count follows: gallery sleeves (4), "2 of 4 photos · add 2 more", "1/4 filled", "3/4 at Gold",
#    "All four photos reached 70", the Vote card's "Add 2 more Pets photos", the collections board
#    ("4 at Gold finishes it", 4 slots per tile) and tutorial card 1 ("Four photos complete a category", 4 slots).
#  - Collections already at Gold keep their scene and badge; they show the 4th sleeve to fill.
# Usage: python3 build-skill/gal4.py in.html out.html  (run after noafford.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def RA(a, b, n=None):
    global s
    c = s.count(a); assert c >= 1 and (n is None or c == n), (a[:70], c); s = s.replace(a, b)
RA(".sort((a, b) => b.s.total - a.s.total).slice(0, 3), full = ph.length === 3;", ".sort((a, b) => b.s.total - a.s.total).slice(0, 4), full = ph.length === 4;", 1)
RA("const sleeves = [0, 1, 2].map(i =>", "const sleeves = [0, 1, 2, 3].map(i =>", 2)
RA("of 3 photos · add ${3 - r.ph.length} more", "of 4 photos · add ${4 - r.ph.length} more")
RA("of 3 photos · ${3 - r.ph.length} sleeve${3 - r.ph.length === 1 ? '' : 's'} to fill", "of 4 photos · ${4 - r.ph.length} sleeve${4 - r.ph.length === 1 ? '' : 's'} to fill")
RA("`${r.ph.length}/3 filled` : r.tier ? `${r.tier}` : `${r.at}/3 at Gold`", "`${r.ph.length}/4 filled` : r.tier ? `${r.tier}` : `${r.at}/4 at Gold`")
RA("if (!r.full) { const n = 3 - r.ph.length;", "if (!r.full) { const n = 4 - r.ph.length;")
RA("const r = galRoom(c), nm = galNm(c), n = 3 - r.ph.length;", "const r = galRoom(c), nm = galNm(c), n = 4 - r.ph.length;")
RA("empty = r ? Math.max(0, 3 - r.ph.length) : 2;", "empty = r ? Math.max(0, 4 - r.ph.length) : 2;")
RA("All three photos reached", "All four photos reached")
RA("All three at Platinum", "All four at Platinum")
RA("· all three at ${tr", "· all four at ${tr")
# collections board
RA("&& !p.heldBy && !p.card).sort((a, b) => b.s.total - a.s.total).slice(0, 3);\n    const n = ph.length, low = ph.filter(p => p.s.total < 70), adds = 3 - n, gold = galRank((S.galBest || {})[c]) >= 1 || (n === 3 && !low.length);",
   "&& !p.heldBy && !p.card).sort((a, b) => b.s.total - a.s.total).slice(0, 4);\n    const n = ph.length, low = ph.filter(p => p.s.total < 70), adds = 4 - n, gold = galRank((S.galBest || {})[c]) >= 1 || (n === 4 && !low.length);", 1)
RA("prog: ph.filter(p => p.s.total >= 70).length / 3,", "prog: ph.filter(p => p.s.total >= 70).length / 4,", 1)
RA("Add photos to any collection · 3 at Gold finishes it", "Add photos to any collection · 4 at Gold finishes it")
# tutorial card 1
RA("s: 'Three photos complete a category.'", "s: 'Four photos complete a category.'")
RA("<i class=\"tq0-s\"><img src=\"${s1}\" alt=\"\"></i><i class=\"tq0-s\"><img src=\"${s2}\" alt=\"\"></i>",
   "<i class=\"tq0-s\"><img src=\"${s1}\" alt=\"\"></i><i class=\"tq0-s\"><img src=\"${s2}\" alt=\"\"></i><i class=\"tq0-s\"><img src=\"${pA}\" alt=\"\"></i>")
RA("3 / 3 ✓ ${cat} complete", "4 / 4 ✓ ${cat} complete")
RA("const dots = [0, 1, 2].map(i => `<i class=\"${i < atBand ? 'on' : ''} b${band}\"></i>`).join('');", "const dots = [0, 1, 2, 3].map(i => `<i class=\"${i < atBand ? 'on' : ''} b${band}\"></i>`).join('');")
RA("`Get 3 ${esc(one === 'pet' ? 'pets' : one + ' photos')} to Gold (70+)${nx ? ` to unlock ${esc(galNm(nx))}` : ''}`", "`Get all 4 ${esc(one === 'pet' ? 'pets' : one + ' photos')} to Gold (70+) to finish ${esc(galNm(c))}`")
RA("`Get all 3 to ${bandNm}", "`Get all 4 to ${bandNm}")
CSS = r'''
#tut .tq0-sh{gap:7px!important}#tut .tq0-s{width:70px!important;height:88px!important}
html body #eaCard .ea-fan .f5{display:none}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('gal4 ok')
