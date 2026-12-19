# mission4 (Dec 19, user: "I think I want revert to the original mission where we had 4 photos 1/4 up to 70"):
#  The Vote screen's card goes back to the missioncard.py goal card: four photo slots with score chips, k/4 photos at 70+,
#  and the $100 Daily Free Roll line under it. The one-at-a-time missions from missionflow.py are switched off
#  (window.__msOff): no mission rewards or toasts, no daily Free Roll mission, and the Level 1 gates they added
#  (no special tiles, cash balance, Games badge or Photo Bank card before Level 2) are lifted. Games open by the
#  Gallery rooms again (4 photos at 70 per room); saves that already finished missions keep what they opened.
#  The "<photo> is Gold!" / "is live!" pops come back for every photo (the mission photo no longer takes them over).
#  Delete the __msOff line to bring the missions back.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* mission4 */' in s: sys.exit('mission4 already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("    function tick() { if (!S || !S.user) return; const m = M();",
  "    window.__msOff = 1; /* mission4 */\n"
  "    function tick() { if (window.__msOff) { const h0 = document.documentElement; h0.classList.remove('ms-l1', 'ms-m1'); const g0 = document.getElementById('gmV'); if (g0) g0.classList.remove('ms-on'); const e0 = document.getElementById('eaCard'); if (e0 && e0.dataset.msHid) { e0.style.removeProperty('display'); delete e0.dataset.msHid; } return; }\n"
  "      if (!S || !S.user) return; const m = M();")
R("    function paint() { const el = document.getElementById('gmV'); if (!el || el.style.display === 'none') return;",
  "    function paint() { if (window.__msOff) return; const el = document.getElementById('gmV'); if (!el || el.style.display === 'none') return;")
R("    window.__msL1 = () => { try { return !!(S.user && M().lv < 2); } catch (e) { return false; } };",
  "    window.__msL1 = () => { try { return !window.__msOff && !!(S.user && M().lv < 2); } catch (e) { return false; } };")
R("    window.__msOwns = q0 => { try {", "    window.__msOwns = q0 => { try { if (window.__msOff) return false;")
open(p, 'w', encoding='utf-8').write(s)
print('mission4 ok')
