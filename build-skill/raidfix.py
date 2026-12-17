# Skill preview: raid and 2x-badge fixes (Dec 17, user feedback from the phone).
#  - After a raid the result offers "Back to voting" (was "Back to rivals", which dropped you on the rivals list).
#    Win: navy "Back to voting" + link "Back to rivals". Loss: "Improve Milo" + link "Back to voting".
#  - A lost raid always offers "Improve Milo" as the main button (never relabelled to "Vote to earn"), with
#    "Back to voting" as the link. "Back to voting" after a win is navy (a free action), not gold.
#  - Raid <rival> page: a clear call to action. A "Pick a photo to raid" heading above the list, and every photo
#    you can raid has a navy "Raid ›" button under its chance (protected / already won photos don't).
#  - 2x Voting / 2x Photos badge on the coin balance: smaller and lifted onto the pill's top edge, so it no
#    longer covers the coin number.
# Usage: python3 build-skill/raidfix.py in.html out.html   (preview: after frprizes.py, before smooth.py)
import sys
src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* raidfix */' in s: sys.exit('raidfix already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)
# result buttons
R("${F.won ? '<button class=\"rv-btn navy\" data-done>Back to rivals</button>' : `<button class=\"rv-btn navy\" data-imp=\"${me.id}\">Improve ${esc(alName(me))}</button><button class=\"rv-lk\" data-done2>Back to rivals</button>`}",
  "${F.won ? '<button class=\"rv-btn navy\" data-vote>Back to voting</button><button class=\"rv-lk\" data-done2>Back to rivals</button>' : `<button class=\"rv-btn navy\" data-imp=\"${me.id}\">Improve ${esc(alName(me))}</button><button class=\"rv-lk\" data-vote>Back to voting</button>`}")
R("g.querySelectorAll('[data-done],[data-done2]').forEach(b => b.onclick = () => { const F = RV.fx; RV.fx = null;",
  "/* raidfix */ g.querySelectorAll('[data-vote]').forEach(b => b.onclick = () => { RV.fx = null; RV.tab = 'rivals'; RV.mode = null; save(); try { go('judge'); } catch (e) {} });\n    g.querySelectorAll('[data-done],[data-done2]').forEach(b => b.onclick = () => { const F = RV.fx; RV.fx = null;")
# a lost raid always offers "Improve Milo" (the app-wide relabel used to turn it into "Vote to earn 50 more");
# if coins are short, the Improve screen itself says how many more to earn
R("[role=tablist], [role=tab], .jb-pop';", "[role=tablist], [role=tab], .jb-pop, .rv-res';")
# call to action on the rival's page
R("<div class=\"rv-vs solo\">${av(h)} You <b>${sc(h).me}–${sc(h).them}</b> ${esc(rvName(h))}</div>\n      <div class=\"rv-list\">",
  "<div class=\"rv-vs solo\">${av(h)} You <b>${sc(h).me}–${sc(h).them}</b> ${esc(rvName(h))}</div>\n      <h3 class=\"rv-h3 rv-cta\">Pick a photo to raid</h3><div class=\"rv-list\">")
R("`<span class=\"rv-ch\"><b>${chance(t)}%</b><small>Best chance</small></span>`",
  "`<span class=\"rv-ch\"><b>${chance(t)}%</b><small>chance</small><i class=\"rv-raid\">Raid ›</i></span>`")
CSS = ('<style>/* raidfix */'
  'html body #studio .rv-res .rv-btn[data-vote]{background:#2D4E86!important;color:#fff!important;box-shadow:0 4px 0 #1F3A6E!important;border-color:#2D4E86!important}'
  'html body .rv-h3.rv-cta{display:block;text-align:center;margin:14px 0 8px;font:800 1.25rem/1.2 Fraunces,serif;color:#14213D}'
  'html body .rv-t .rv-ch .rv-raid{display:inline-block;margin-top:6px;padding:6px 14px;border-radius:999px;background:#2D4E86;color:#fff;font:800 .85rem/1.2 "Nunito Sans",sans-serif;font-style:normal;white-space:nowrap;box-shadow:0 3px 0 #1F3A6E}'
  'html body #shell#shell#shell#shell > .wallet > #gemPill > #x2Chip,html body #shell#shell#shell#shell > .wallet > #gemPill > #x2pChip{top:-15px!important;right:6px!important;padding:0 6px!important;height:16px!important;line-height:16px!important;gap:3px!important}'
  'html body #shell #gemPill #x2Chip .x2a,html body #shell #gemPill #x2Chip .x2n,html body #shell #gemPill #x2pChip *{font-size:.64rem!important;line-height:16px!important}'
  'html body #shell #gemPill #x2Chip .x2n{margin-left:2px!important;padding-left:4px!important}'
  '</style>')
s = s.replace('</body>', CSS + '</body>', 1)
open(out, 'w').write(s); print('raidfix applied ->', out)
