"""A link that plays like a brand new player, with a "Next day" button (Dec 30, 19:07, Larry: "When will I see the daily quiz ... I need a link to next day"). Demo only, never part of preview.html.
usage: python3 nextday.py preview.html demo.html   (then split.py and update "Yofi - Next day demo")
Needs nextstart.py in the preview: this only makes every open start as a new visitor and shows "Day 1 Next ›" from the start."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
assert '/* nextstart */' in s
i = s.index('<script>/* nextstart */')
s = s[:i] + "<script>/* nextday */window.__ndAll = 1; try { if (!sessionStorage['yofi.nextday']) { localStorage.removeItem('yofi.proto.v1'); localStorage.removeItem('yofi.nd.bak'); } } catch (e) {}</script>" + s[i:]
# Jan 1 2027, 23:44: the player went to bed after 4 of 8 missions, so day 2 opens on mission 5 in Paris (saveroad.py)
o = '"L": [], "i": 0, "gap": 1, "v0": 0, "sk": [], "dn": [], "fin": 1}'; assert s.count(o) == 1
s = s.replace(o, '"L": ["quiz", "roll", "grab", "duel", "pairs", "pduel", "shield", "judge"], "i": 4, "gap": 1, "v0": 6, "sk": [], "dn": ["quiz", "roll", "grab", "duel"]}')
u = '"user": {"h": "guest2146", "guest": 1}'; assert s.count(u) == 1
s = s.replace(u, '"user": {"h": "larry"}')  # already signed up
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nextday ok')
