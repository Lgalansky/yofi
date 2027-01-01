"""One pop when you come back, not two (Jan 1, 11:57, Larry sent "Maya grabbed your photo!" and "While you were away" seconds apart: "We need them combined"). Runs after heist.py, last.
usage: python3 awayone.py in.html out.html
- Cause: while the opening screen was still closing, the newer pop could not show and handed over to the old grab pop, which did. The day pop then showed the same grab again. The old pop also emptied the Photo Bank first, so the second one had nothing from it.
- Now a grab (or a blocked grab) waits until the screen is clear, and on a new day it waits for the day pop, which shows all of it: who grabbed what, the coins lost, when it comes home, the daily gift and what your other photos earned. Collect, then "Win it back". The old grab pop is never used.
- A grab is told once (`p.told`).
- The countdown fits inside it and the rival's name clears the ribbon."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* awayone */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("  window.__dayPop = () => {", "  /* awayone */ window.__dayDue = () => !!(S && S.user && DB_LAST && dayOf(DB_LAST) !== TODAY() && S.dayPop !== TODAY() && !(S.fvStage && S.fvStage !== 'done' && !S.fvLive));\n  window.__dayPop = () => {")
a = s.index("    if (!st || N.shown || !S.user || !((st.raid && st.photo) || st.blocked) || $('#panes').dataset.at"); z = s.index("    N.shown = 1; save(); window.__cbk({ ...bank(), grab:", a)
s = s[:a] + """    if (!st || N.shown || !S.user || !((st.raid && st.photo) || st.blocked)) return _a.apply(this, arguments);
    if ($('#panes').dataset.at !== 'judge' || ok('#coach') || ok('#sheet') || ok('#flow') || document.querySelector('#dp, .jb-pop, #alp, #fv') || (window.__dayDue && window.__dayDue())) return;
    const p = st.photo && S.photos.find(x => x.id === st.pid && x.heldBy && x.s); if (st.photo && !p) { N.shown = 1; save(); return; }
""" + s[z:]
R("window.__cbk = o => { if (o.grab) window.__hitNow();", "window.__cbk = o => { if (o.grab) { window.__hitNow(); o.grab.told = o.grab.heldAt; save(); }")
R("grab: held || null, blk: st ? blkP(st) : null, link: O.list.length", "grab: held && held.told !== held.heldAt ? held : null, blk: st ? blkP(st) : null, link: O.list.length")
R("<small class=\"cbk-hm\">Photo back in <b", "<small class=\"cbk-hm\">Back in <b")
a = s.index("if (g) { t.innerHTML = `<b class=\"cbk-big\" data-f=\"33\">"); z = s.index("`; const iv", a); b = s[a:z]; assert b.count('33') == 2
s = s[:a] + b.replace('<b class="cbk-big">grabbed', '<b class="cbk-big" data-f="29">grabbed').replace('33', '29') + s[z:]
R("if (H > room) inn.style.zoom = Math.max(.72, room / H).toFixed(3);", "if (H > room) inn.style.zoom = Math.max(.72, room / H).toFixed(3); else if (room - H > 60) inn.style.setProperty('margin-top', Math.round((room - H) * .42) + 'px', 'important');")
css = '<style>/* awayone */html:is(#ckA,#ckB,#ckC,#ckD,#ckE,#ckF,#ckG,html) body:is(#ckH,#ckI,#ckJ,#ckK,#ckL,#ckM,#ckN,body) #dp#dp.cbk .cbk-pill{width:auto!important;min-width:0!important;max-width:100%!important;box-sizing:border-box!important;padding-left:22px!important;padding-right:22px!important}html body #shell#shell #dp.cbk .shb{display:none!important}html:is(#ckA,#ckB,#ckC,#ckD,#ckE,#ckF,#ckG,html) body:is(#ckH,#ckI,#ckJ,#ckK,#ckL,#ckM,#ckN,body) #dp#dp.cbk .g .cbk-say.told{top:40px;bottom:10px}html:is(#ckA,#ckB,#ckC,#ckD,#ckE,#ckF,#ckG,html) body:is(#ckH,#ckI,#ckJ,#ckK,#ckL,#ckM,#ckN,body) #dp#dp.cbk .g .cbk-say.told small{margin-top:7px}</style>'
i = s.rfind('</body>'); s = s[:i] + css + '\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('awayone ok')
