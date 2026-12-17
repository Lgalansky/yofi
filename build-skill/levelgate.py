# Skill preview: a calmer Level 1 (Dec 17, user decisions).
#  - Every duel stays locked until Level 2 (Paris = Level 1). While voting at Level 1 no Photo Duel, Judge Duel
#    or Jackpot Duel special tiles appear (coins, shields, 2x and Steal still do). No cash / tournament pops at
#    Level 1 either: "Ready to compete!" (photo hits 70), "Ready to play for real!" (free $1 cash challenge),
#    "<Level> unlocked! $N tournaments", the every-20-votes tournament pop and the jackpot pot pop are all held
#    until Level 2. (User: "after I improve my photo I get a take-it-to-a-cash-game pop, too much".)
#  - No streak messages in the black bar ("🔥 Streak started! …" and the like).
#  - Ready to enhance stays, but no longer promises cash: "Get it to 70 for Gold: 10 coins per vote."
#  - The coin milestone pop ("You've got 275 coins") at Level 1 says to spend them improving your photo, with
#    "Improve Milo" (was "Practise Judge Duel for coins" / "Use my coins").
#  - Coin drop-down at Level 1: the coin games card reads "The Daily Free Roll · $100 every day" and opens the
#    Free Roll page (was "Duels and a daily $100 tournament", opening the coin duels).
#  - Coin Play page at Level 1: coin Quick Duels (Photo, Pairs, Judge) and Friend Challenge show locked with the
#    Level 2 banner, the same way as the cash Quick Duels.
#  - The Pairs coin card no longer takes over a vote slot at Level 1 (user agreed, Dec 17).
#  - Daily Free Roll: only photos from today's category can be entered (Landscapes takes landscape, sunrise and
#    golden-hour photos; Pets takes pets and wildlife; …). With none, step 1 says "Add a landscapes photo".
#  - The Pairs card toast says "Tap the Pairs card first" (it is a coin game, not a duel).
# Usage: python3 build-skill/levelgate.py in.html out.html   (preview: after improvefair.py)
import sys
src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if 'window.__lv1' in s: sys.exit('levelgate already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)
L1 = "(window.__lv1 && window.__lv1())"
R("function potCard(", "function potCard(k) { if " + L1 + " return; return potCard0(k); }\nfunction potCard0(")
R("function tPrompt() {", "function tPrompt() { if " + L1 + " return false;")
R("function showCompReady(p, goal) {\n  if (p) { p.readyShown = true; save(); }", "function showCompReady(p, goal) {\n  if (p) { p.readyShown = true; save(); }\n  if " + L1 + " return;")
R("if (!window.__pickRet && o.prevTotal != null && tot >= FR_MIN && o.prevTotal < FR_MIN && !S.frUnlock)", "if (!" + L1 + " && !window.__pickRet && o.prevTotal != null && tot >= FR_MIN && o.prevTotal < FR_MIN && !S.frUnlock)")
R("else if ((S.lgPlayed || 0) >= 3 && !window.__pickRet && o.prevTotal != null && L1 && L1.at > 70", "else if (!" + L1 + " && (S.lgPlayed || 0) >= 3 && !window.__pickRet && o.prevTotal != null && L1 && L1.at > 70")
R("if (first) S.vfFirst = 1; }", "if (first) S.vfFirst = 1; if (" + L1 + " && /^(chal|jduel|jpd)$/.test(kind || '')) kind = null; }")
R("toast('Tap the Pairs Duel card first')", "toast('Tap the Pairs card first')")
# coin milestone pop at Level 1 points to the photo, not to Judge Duel
R("  const what = 'practise Judge Duel for coins';", "  if " + L1 + " { const tp = p || S.photos.slice().sort((a, b) => b.s.total - a.s.total)[0]; if (!tp) return; const tn = esc(alName(tp));\n    celebrate({ src: tp.src, score: '🟡', title: `You’ve got ${g.toLocaleString()} coins`, text: `Earned from your votes and your photos. Spend them improving <b>${tn}</b>: Gold at 70 earns <b>${GAL.BASE * galMult(70)} coins</b> per vote.`, cta: `Improve ${tn}`, onCta: () => { S.cur = tp.id; WALL = false; save(); go('studio'); renderStudio(); }, later: 'Keep voting' }); return; }\n  const what = 'practise Judge Duel for coins';")
# coin drop-down at Level 1: the coin games card is just the Daily Free Roll (duels wait for Level 2)
R("<small>Duels and a daily $100 tournament</small>", "<small>${" + L1 + " ? 'The Daily Free Roll · $100 every day' : 'Duels and a daily $100 tournament'}</small>")
R("b.querySelector('[data-cbplay]').onclick = () => { closeSheet();", "b.querySelector('[data-cbplay]').onclick = () => { closeSheet(); if (" + L1 + " && window.__frPage) { window.__frPage(); return; }")
# Coin Play page: the coin Quick Duels and Friend Challenge are locked at Level 1, shown the same way as the
# cash Quick Duels on the Games tab (Level 2 banner + "🔒 LEVEL 2" tiles)
i = s.find('      <div class="gx-sec"><h2>Quick Duels</h2></div>\n      <div class="gx-q3 gxc">'); assert i > 0 and s.count('<div class="gx-q3 gxc">') == 1
j = s.find('<em>${C}100 ›</em></button>\n', i); assert j > 0; j += len('<em>${C}100 ›</em></button>\n')
blk = s[i:j]; inner = blk[blk.find('<div class="gx-q3 gxc">'):]
s = s[:i] + "${lvl < 1 ? `      <div class=\"gx-sec\"><h2>Quick Duels</h2></div>${banner(1)}<div class=\"gx-lkb\" data-gxlock=\"1\" style=\"--lv:'🔒  LEVEL 2'\">" + inner + "</div>` : `" + blk + "`}" + s[j:]
# the Pairs coin card no longer takes over a vote slot at Level 1
R("function tile() { if (document.getElementById('ppTile') || P().coinDone) return false;", "function tile() { if (document.getElementById('ppTile') || P().coinDone || " + L1 + ") return false;")
# Daily Free Roll: only photos from today's category can be entered (was any photo, e.g. a puppy in Landscapes)
R("const entryCard = () => { const e = entry(), mine = (S.photos || []).filter(p => p.src && !p.heldBy).slice(0, 4);",
  "const FRC = { Landscapes: ['landscape', 'sunrise', 'golden'], Pets: ['pets', 'wildlife'], Food: ['food'], Travel: ['travel', 'arch', 'city', 'street'], Night: ['night'], Style: ['style'], People: ['portrait', 'selfie'] };\n  const entryCard = () => { const e = entry(), fit = FRC[cat()] || [], mine = (S.photos || []).filter(p => p.src && !p.heldBy && fit.includes(p.cat)).slice(0, 4);")
R("Get it to <b>${CFG.QUALIFY}</b> to challenge for real cash.", "Get it to <b>${CFG.QUALIFY}</b> for Gold: <b>${window.__perVote ? window.__perVote(CFG.QUALIFY) : 10} coins</b> per vote.")
JS = r'''
/* levelgate: Level 1 is Paris (the first open gallery); duels and cash pops wait for Level 2 */
window.__lv1 = () => { try { return window.__GM.state().open < 1; } catch (e) { return false; } };
window.__perVote = v => GAL.BASE * galMult(v);
(() => { const _t = toast; toast = function (m) { if (/streak|🔥/i.test(String(m || ''))) return; return _t.apply(this, arguments); }; })();
'''
MK = '// ---- the earnings jar brings players back ----'
R(MK, JS + MK)
open(out, 'w').write(s); print('levelgate applied ->', out)
