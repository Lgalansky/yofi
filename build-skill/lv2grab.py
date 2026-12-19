# lv2grab (Dec 19, user: "move raids and shields to Level 2; bring friend challenges to Level 1 under a reveal"):
#  - At Level 1 there are no Photo Grab or Guard Dog special tiles: those draws become a FRIEND CHALLENGE reveal tile
#    (art/fch-tile, "Win 200 coins") that opens Challenge a friend in coins (100 coins, friend plays free).
#  - Rivals can't grab your photos while you're away at Level 1, and starting a grab says "Photo grabs open at Level 2".
#  - The Gallery map's Guard Dog row is hidden at Level 1; level perks read Lobby "Friend challenges and coin bonuses",
#    Studio "Grabs, Guard Dogs and duels"; the Level 2 pop says grabs and Guard Dogs are open too.
import sys, base64, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* lv2grab */' in s: sys.exit('lv2grab already applied')
d = os.path.dirname(os.path.abspath(__file__))
img = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(d, 'art', 'fch-tile.jpg'), 'rb').read()).decode()
L1 = "(window.__lv1 && window.__lv1())"
def R(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b, 1)
R("if ((window.__lv1 && window.__lv1()) && /^(chal|jduel|jpd|prs)$/.test(kind || '')) kind = null; }",
  "if ((window.__lv1 && window.__lv1()) && /^(chal|jduel|jpd|prs)$/.test(kind || '')) kind = null; else if ((window.__lv1 && window.__lv1()) && /^(steal|shield)$/.test(kind || '')) kind = 'fch'; }")
R("window.__frlTest = () => vfTile('frl');", "window.__frlTest = () => vfTile('frl'); window.__fchTest = () => vfTile('fch');\nconst FCH_IMG = '" + img + "';")
R(": kind === 'ppc' ? `<img", ": kind === 'fch' ? `<img class=\"vf-jk\" src=\"${FCH_IMG}\" alt=\"Friend challenge: win 200 coins against a friend\">` : kind === 'ppc' ? `<img")
R("else if (kind === 'ppc') {", "else if (kind === 'fch') { const r = vfRel(fr); vfPop(sh, r.x + r.w / 2, r.y + r.h / 2, ['#5B8DEF', '#F3D27A', '#fff', '#2EE59D'], 40); setTimeout(() => { el.remove(); VF_BUSY = 0; try { S.frSt = 'gem'; S.frGemAmt = 100; save(); window.__dxFriend && window.__dxFriend('gems', 100); } catch (e) {} }, 1500); }\n      else if (kind === 'ppc') {")
R("kind === 'jduel' || kind === 'prs' ? 'blue' :", "kind === 'jduel' || kind === 'prs' || kind === 'fch' ? 'blue' :")
R("S.lastSeen = now; save();\n  const away = now - last;", "S.lastSeen = now; save();\n  if " + L1 + " return; /* lv2grab: no grabs on you at Level 1 */\n  const away = now - last;")
R("const back = !!t.back; if (!back) { if (!left()) {", "const back = !!t.back; if (!back && " + L1 + ") { toast('Photo grabs open at Level 2'); return; } if (!back) { if (!left()) {")
R("const UNL = ['Raids, rivals and coin bonuses', 'Photo, Pairs and Judge Duels',", "const UNL = ['Friend challenges and coin bonuses', 'Grabs, Guard Dogs and duels',")
R("'Duels are open: Photo Duel, Pairs Duel and Judge Duel.'", "'Grabs, Guard Dogs and duels are open: Photo Duel, Pairs Duel and Judge Duel.'")
JS = """<style>/* lv2grab */
html body #sheet .dxk-fr .dx-go.gold{background:linear-gradient(180deg,#FFE38A,#F2C14E 55%,#E0A82E)!important;color:#3A2400!important;box-shadow:0 5px 0 #B57914,0 10px 18px -8px rgba(0,0,0,.4)!important;text-shadow:none!important}
</style>
<script>/* lv2grab: coin friend challenge shows its prize and a gold button that fits */
setInterval(() => { try { const x = document.querySelector('#sheet.on .dxk-fr'); if (!x) return; const on = x.querySelector('.dx-st [aria-checked="true"] small'), g = x.querySelector('.dx-go.gold'), w = x.querySelector('.stg-win');
  if (g && on) { const n = (on.textContent.match(/\d+/) || [])[0]; if (w && n && !w.textContent.trim()) w.textContent = n + ' coins'; const t = g.querySelector('.dx-wa'); if (!g.dataset.lv) { g.dataset.lv = 1; [...g.childNodes].forEach(c => { if (c !== t) c.remove(); }); g.append('Invite on WhatsApp'); } } } catch (e) {} }, 300);
</script>
<script>/* lv2grab */
setInterval(() => { try { const l1 = window.__lv1 && window.__lv1(); document.querySelectorAll('.shr').forEach(e => { const v = l1 ? 'none' : ''; if (e.style.display !== v) e.style.display = v; });
  if (l1) document.querySelectorAll('.rv-sub').forEach(e => { if (/grab/i.test(e.textContent) && e.textContent !== '🔒 Photo grabs open at Level 2') e.textContent = '🔒 Photo grabs open at Level 2'; }); } catch (e) {} }, 500);
</script>
"""
k = s.rfind('</body>'); s = s[:k] + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('lv2grab ok')
