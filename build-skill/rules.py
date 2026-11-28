# Skill preview: every game's first screen says how you win, in three short steps (user request), and Compete's
# jackpot section is called "Jackpot Duels".
#  Jackpot Duel: your photo vs the ribbon holder's · voters pick the better one · win ⭐ stars, the jackpot is shared by stars at midnight
#  Photo Duel:   your photo vs a rival's · voters pick the better one · most votes takes the prize
#  Judge Duel:   you and a rival judge the same 10 pairs · pick the photo the crowd prefers · most right wins (tie: faster wins)
#  Photo Knockout: 16 photos, 4 rounds of 1 v 1 · voters pick each round · win all 4 to take $25
#  Showdown:     5 photos in one vote · voters pick their favourite · most votes takes the prize
#  Win it back:  a Photo Duel vs a player close to your score · voters pick · win $1.70 and your card back
# The steps replace the one-line description under the title, so the screen doesn't get longer.
# Usage: python3 build-skill/rules.py in.html out.html  (run after polish2.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
a = "💰 Daily jackpots <small>"
assert s.count(a) == 2, s.count(a)
s = s.replace(a, "💰 Jackpot Duels <small>")
s = s.replace("<h2>How jackpots work</h2>", "<h2>How Jackpot Duels work</h2>")
JS = r'''
// ---- "How to win" on every game's first screen ----
(() => { const RULES = [
    [/Win .+ back/, ['A Photo Duel vs a player close to your score', 'Voters pick the better photo', 'Win: <b>$1.70</b> and your card comes back']],
    [/Jackpot Duel/, ['Your photo vs the ribbon holder’s', 'Voters pick the better one', 'Win ⭐ stars · stars share the jackpot at midnight']],
    [/Judge Duel/, ['You and a rival judge the same 10 pairs', 'Pick the photo the crowd prefers', 'Most right wins · a tie goes to the faster']],
    [/Photo Knockout/, ['16 photos, 4 rounds of 1 v 1', 'Voters pick each round’s winner', 'Win all 4 rounds to take <b>$25</b>']],
    [/Showdown/, ['5 photos in one vote', 'Voters pick their favourite', 'Most votes takes the prize']],
    [/Photo Duel/, ['Your photo vs a rival’s photo', 'Voters pick the better one', 'Most votes takes the prize']]];
  function hw() { const w = document.querySelector('#sheetBody .pj'); if (!w || w.dataset.hw || w.classList.contains('gr')) return; const t = (w.querySelector('.pj-t') || {}).textContent || ''; const r = RULES.find(x => x[0].test(t)); if (!r) return; w.dataset.hw = 1;
    const box = `<div class="hw"><b>How to win</b><ol>${r[1].map(x => `<li>${x}</li>`).join('')}</ol></div>`;
    const what = w.querySelector('.gs-what'); if (what) { what.insertAdjacentHTML('afterend', box); what.style.display = 'none'; } else { const top = w.querySelector('.pj-top'); if (top) top.insertAdjacentHTML('afterend', box); } }
  new MutationObserver(() => { try { hw(); } catch (e) {} }).observe($('#sheetBody'), { childList: true, subtree: true });
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]
CSS = r'''
html body #sheetBody .hw{margin:4px 0 10px;padding:8px 12px 8px;border-radius:14px;background:#FBF6EC;box-shadow:inset 0 0 0 1.5px #E2D5BE;text-align:left}
html body #sheetBody .hw>b{display:block;font:800 .7rem "Nunito Sans",sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#8A5A0A;margin-bottom:3px}
html body #sheetBody .hw ol{margin:0;padding:0;list-style:none;counter-reset:hw}html body #sheetBody .hw li{counter-increment:hw;display:flex;align-items:flex-start;gap:8px;margin:2px 0;font:700 .86rem/1.3 "Nunito Sans",sans-serif;color:#2D2521}
html body #sheetBody .hw li::before{content:counter(hw);flex:none;display:grid;place-items:center;width:18px;height:18px;margin-top:1px;border-radius:50%;background:#14213D;color:#fff;font:900 .68rem "Nunito Sans",sans-serif}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('rules ok')
