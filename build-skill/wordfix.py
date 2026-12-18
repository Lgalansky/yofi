# Skill preview (Dec 18, found while mocking Games): player-facing wording fixes.
#  - "Head-to-head" is a banned term (style guide): the Santorini unlock pop says "Duels are open: ...", the level block
#    is "Quick Duels", the knockout rules say "4 rounds", the bounty duel says the photos "face off".
#  - The photo screen at the top level said "earns 4 coins per vote" while the table shows Elite at 20: now 20.
# Usage: python3 build-skill/wordfix.py in.html out.html   (preview: after gamechips.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* wordfix */' in s: sys.exit('wordfix already applied')
for a, b in [("'Head-to-head duels are open: Photo Duel, Pairs Duel and Judge Duel.'", "'Duels are open: Photo Duel, Pairs Duel and Judge Duel.'"),
             ("nm: 'Head-to-head duels', sub:", "nm: 'Quick Duels', sub:"),
             ("'<b>4 head-to-head rounds</b>, each decided live by member votes.'", "'<b>4 rounds</b>, each decided live by member votes.'"),
             ("Both photos go head-to-head in front of real members.", "Both photos face off in front of real members."),
             ("<p>${nm} earns 4 coins per vote and can’t be raided</p>", "<p>${nm} earns 20 coins per vote and can’t be raided</p>")]:
    assert s.count(a) == 1, a[:50]; s = s.replace(a, b)
s = s.replace('</body>', '<!-- wordfix --></body>', 1) if False else s
s = s[:s.rfind('</body>')] + '<script>/* wordfix */</script>\n' + s[s.rfind('</body>'):]
open(p, 'w', encoding='utf-8').write(s); print('wordfix ok')
