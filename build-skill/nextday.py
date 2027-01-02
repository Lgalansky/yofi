"""A link that plays like a brand new player, with a "Next day" button (Dec 30, 19:07, Larry: "When will I see the daily quiz ... I need a link to next day"). Demo only, never part of preview.html.
usage: python3 nextday.py preview.html demo.html   (then split.py and update "Yofi - Next day demo")
Needs nextstart.py in the preview: this only makes every open start as a new visitor and shows "Day 1 Next ›" from the start."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
assert '/* nextstart */' in s
i = s.index('<script>/* nextstart */')
s = s[:i] + "<script>/* nextday */window.__ndAll = 1; try { const g = JSON.parse(localStorage['yofi.nd.go'] || 'null'); if (!sessionStorage['yofi.nextday'] && !(g && Date.now() - g.t < 6e5)) { localStorage.removeItem('yofi.proto.v1'); localStorage.removeItem('yofi.nd.bak'); } } catch (e) {}</script>" + s[i:]
# the signed-up player who stopped at mission 4 of 7 now comes with the preview (nextkeep.py)
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nextday ok')
