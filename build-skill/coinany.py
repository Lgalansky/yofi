# Skill preview: the coin Photo Duel takes any photo; cash Photo Duels still need 70+.
#  Paris now ends with "Play a Photo Duel" straight after 20 votes (user, Dec 22), and a photo under 70 hit "Photo Duels need 70+" there.
#  The under-70 duel page gets the usual Coins / Cash switch: Coins plays, Cash keeps "Improve Milo to 70". After a coin duel, "Play for cash" with a
#  photo under 70 opens that Cash side instead of skipping the rule.
# Usage: python3 build-skill/coinany.py build-skill/preview.html   (run after grab4h.py)
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)
R("open(DX({ cls: 'dxk-pd', title: 'Photo Duel', q: 'Whose photo will win the vote?', rv: h,\n      left: side('me sq', `<img src=\"${m.src}\"",
  "open(DX({ cls: 'dxk-pd', title: 'Photo Duel', q: 'Whose photo will win the vote?', rv: h, /* coinany */\n      coin: { fee: CC_COIN, win: CC_COIN * 2, reopen: gate, go: () => coinPlay(CC_COIN, () => { window.__mrEv && window.__mrEv('pd'); openGemBattle(CC_COIN, null, { photo: m, free: false }); setTimeout(() => { const b = $('#gbGo'); if (b) b.click(); }, 60); }) },\n      left: side('me sq', `<img src=\"${m.src}\"")
R("scores <b>${m.s.total}</b>. Photo Duels need <b>${need}+</b>.`", "scores <b>${m.s.total}</b>. Cash duels need <b>${need}+</b>.`")
R("rules: `Photo Duels open once one of your photos scores ${need} or more. Improve your photo, then come back and pick your entry.", "rules: `Any photo can play for coins. Cash duels open once one of your photos scores ${need} or more.")
R("const ph = opt.photo || fighters()[0]; closeSheet(); openCashBattle(1, null, ph); };",
  "const ph = opt.photo || fighters()[0]; closeSheet(); if (ph && ph.s.total < CFG.QUALIFY) { window.__dxCur = 'cash'; setTimeout(() => h2hSheet(), 280); return; } openCashBattle(1, null, ph); };")
R("cph: () => { if (!fighters().length) { gsNeedPhoto(); return; }", "cph: () => { const cp = fighters()[0] || S.photos.filter(q => q.s && !q.heldBy && !q.card).sort((a, b) => b.s.total - a.s.total)[0]; if (!cp) { gsNeedPhoto(); return; }")
R("window.__mrEv && window.__mrEv('pd'); openGemBattle(CP_COIN); }", "window.__mrEv && window.__mrEv('pd'); openGemBattle(CP_COIN, null, { photo: cp }); }")
# a demo photo is also in the rivals' pool: never put the player's own picture against itself
R("  // Photo Duel when no photo is at 70 yet: show the duel, the button takes you to Improve", "  try { const _br = battleRival; battleRival = function () { const own = new Set(S.photos.flatMap(x => [x.src, x.orig])); let r; for (let i = 0; i < 12; i++) { r = _br.apply(this, arguments); if (!r || !own.has(r.src)) break; } return r; }; } catch (e) {}\n  // Photo Duel when no photo is at 70 yet: coins play with any photo, cash takes you to Improve")
open(p, 'w', encoding='utf-8').write(s); print('coinany ok')
