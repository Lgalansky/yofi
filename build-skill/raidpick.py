# Skill preview (Dec 17, user screenshots of Raid Sophie → Pick your photo → Revealing):
#  - "Milo · 71% chance to win" → "Milo · Score 67" (the % was a made-up estimate from the hidden rival score;
#    the player only needs their own score to choose). The Change ▾ list shows each photo's score too.
#  - The "You 2–2 Sophie" banner on the raid pages (Raid Sophie, Pick your photo, Revealing, result) reads
#    "You vs Sophie": the 2–2 was the all-games rivalry record (raids both ways, Photo/Judge/Pairs Duels), which
#    read like a raid score. The record stays on the Rivals list and in History, where each result is listed.
#  - Photo name ribbons on the raid pair shrink to fit instead of ending in "…" ("Adventure pup").
# Usage: python3 build-skill/raidpick.py in.html out.html   (preview: after luckybox.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* raidpick */' in s: sys.exit('raidpick already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)
R("<small>${chance(t, me)}% chance to win</small>", "<small>Score ${me.s.total}</small>")
R("<b>${esc(alName(p))}</b><small>${chance(t, p)}%</small></button>", "<b>${esc(alName(p))}</b><small>${p.s.total}</small></button>")
R("<div class=\"rv-vs solo\">${av(t.h)} You <b>${(() => { const r = sc(t.h), pre = F && F.stage < 3; return `${r.me - (pre && F.won ? 1 : 0)}–${r.them - (pre && !F.won ? 1 : 0)}`; })()}</b> ${esc(rvName(t.h))}</div>",
  "<div class=\"rv-vs solo\">${av(t.h)} You <b class=\"rv-vsx\">vs</b> ${esc(rvName(t.h))}</div>")
R("<div class=\"rv-vs solo\">${av(h)} You <b>${sc(h).me}–${sc(h).them}</b> ${esc(rvName(h))}</div>",
  "<div class=\"rv-vs solo\">${av(h)} You <b class=\"rv-vsx\">vs</b> ${esc(rvName(h))}</div>")
X = """<style>/* raidpick */html body #studio .rv-vs b.rv-vsx{font-size:1.4rem!important;font-style:italic;margin:0 4px}html body #studio .rv-pp em{white-space:nowrap!important;text-overflow:clip!important}</style>
<script>setInterval(function(){document.querySelectorAll('#studio .rv-pp em').forEach(function(e){if(e.dataset.fit===e.textContent)return;e.style.fontSize='';var f=parseFloat(getComputedStyle(e).fontSize)||20,n=0;while(e.scrollWidth>e.clientWidth+1&&f>11&&n<20){f-=1;n++;e.style.fontSize=f+'px';}e.dataset.fit=e.textContent;});},400);</script>
"""
i = s.rfind('</body>'); s = s[:i] + X + s[i:]
open(p, 'w').write(s); print('raidpick ok')
