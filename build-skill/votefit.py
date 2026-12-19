# votefit (Dec 19, user: "Photo Bank is leaning on the voting photos" on a phone where the browser bars take room, and
# "what happened to the Your mission gold heading?"):
#  - The two vote photos shrink (from the top centre) whenever they would run into the Photo Bank card, so they never
#    overlap it on shorter screens; on tall screens nothing changes.
#  - The gold "Your mission" tab is back on the mission card (missioncard.py had hidden it).
#  - Update (user): the navy "LEVEL 1" pill under Your mission is removed (the title already says "Unlock Level 2").
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* votefit */' in s: sys.exit('votefit already applied')
A = "{Z} .gm-mis,{Z} .gm-ic{{display:none!important}}"
X = """<style>/* votefit */
html:is(#vtA,#vtB,#vtC,#vtD,#vtE,#vtF,html) body:is(#vtG,#vtH,#vtI,#vtJ,#vtK,#vtL,body) #shell #gmV.gm-v .gm-mis{display:block!important}
html body #shell #gmV.gm-v .gm-v1 .mc-lv{display:none!important}
#jcard.vf-fit{transform-origin:50% 0;transition:transform .2s ease}
</style>
<script>/* votefit */
setInterval(() => { try { const j = document.getElementById('jcard'), pn = document.getElementById('panes'); if (!j || !pn || pn.dataset.at !== 'judge') return;
  const tab = document.querySelector('#shell .pb-tab'); if (!tab || !tab.getClientRects().length) { j.style.transform = ''; return; }
  const top = j.getBoundingClientRect().top, h = j.offsetHeight, lim = tab.getBoundingClientRect().top - 8;
  const k = h > 0 ? Math.max(.6, Math.min(1, (lim - top) / h)) : 1;
  j.classList.add('vf-fit'); const t = k < .995 ? `scale(${k.toFixed(3)})` : ''; if (j.style.transform !== t) j.style.transform = t;
} catch (e) {} }, 300);
</script>
"""
k = s.rfind('</body>'); s = s[:k] + X + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('votefit ok')
