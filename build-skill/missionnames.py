# missionnames (Dec 19, user: "You talking about unlocking levels but that's confusing as we have gallery levels which
#  require 4 photos to progress"): missions no longer talk about levels and no longer open Gallery rooms.
#  - Gallery rooms (Lobby, Studio, ...) open only by photos again: 4 photos at 70 per room.
#  - Missions unlock games directly. Card label "Mission 1 of 3" (no "Level"); the reward chip names the games
#    ("🔓 Grabs & duels", "🔓 Jackpot Duels", "🔓 Tournaments", "🔓 Championships").
#  - Finishing a mission set shows "New games open!" with what opened and a blue See your new games.
#  - Games are open when either the missions or the Gallery rooms open them (whichever comes first).
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* missionnames */' in s: sys.exit('missionnames already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
# rooms by photos only; games open by rooms or missions (outside callers of window.__GM.state())
R(" try { const ml = Math.min(G.length - 1, Math.max(0, ((S.ms && S.ms.lv) || 1) - 1)); if (ml > open) open = ml; } catch (e) {}", "")
R("  window.__GM = { state, G, UNL, scene: () => G[state().open].img };",
  "  window.__GM = { state, G, UNL, scene: () => G[state().open].img }; /* missionnames */\n  window.__GM.rooms = state; window.__GM.state = () => { const st = state(); let ml = 0; try { ml = Math.min(G.length - 1, Math.max(0, ((S.ms && S.ms.lv) || 1) - 1)); } catch (e) {} return ml > st.open ? Object.assign({}, st, { open: ml }) : st; };")
R("You finished your Level ${i} missions. ", "All four photos in ${G[i - 1].nm} reached 70. ")
R("Duels open at Level 2: finish your Level 1 missions", "Duels open when you finish your first 3 missions")
# mission card wording
R("tag = k.daily ? 'Daily mission' : `Level ${c.lv} · Mission ${c.i + 1} of ${c.of}`", "tag = k.daily ? 'Daily mission' : `Mission ${c.i + 1} of ${c.of}`")
R("🔓<b>Level ' + (c.lv + 1) + '</b>", "🔓<b>' + (UNLK[c.lv + 1] || 'New games') + '</b>")
R("nx: 'Reward: Level 2 opens'", "nx: 'Reward: grabs and duels open'")
R("nx: 'Reward: Level 3 opens', win: () => { M().lv = 3; } }];", "nx: 'Reward: Jackpot Duels open', win: () => { M().lv = 3; newGames(3); } }];")
R("nx: `Reward: Level ${lv + 1} opens`, win: () => { M().lv = lv + 1; } }];", "nx: `Reward: ${UNLL[lv + 1] || 'new games'} open`, win: () => { M().lv = lv + 1; newGames(lv + 1); } }];")
R("win: () => { M().lv = 2; } }];", "win: () => { M().lv = 2; newGames(2); } }];")
# missions don't follow the rooms any more
R("const o = lvOpen(); if (o > m.lv) { m.lv = o; m.i = 0; base(m); save(); }", "")
R("    const coins = n =>", """    const UNLK = { 2: 'Grabs & duels', 3: 'Jackpot Duels', 4: 'Tournaments', 5: 'Championships' }, UNLL = { 2: 'grabs and duels', 3: 'Jackpot Duels', 4: 'tournaments', 5: 'Championships' };
    const UNLT = { 2: 'Photo grabs, Guard Dogs and duels are open: Photo Duel, Pairs Duel and Judge Duel.', 3: 'Jackpot Duels are open: a jackpot in every category, paid out every day.', 4: 'Sit and go tournaments are open: Photo Knockout and Showdown.', 5: 'Hourly Championships and the Finals are open.' };
    const newGames = n => cel({ title: 'New games open!', text: UNLT[n] || 'New games are open.', cta: 'See your new games', onCta: () => tab('segGallery'), later: 'Keep voting', onLater: () => {} });
    const coins = n =>""")
open(p, 'w', encoding='utf-8').write(s); print('missionnames ok')
