# lockpop (Dec 20, user screenshot of Games with locked duels: "The green CTA should not take you to the gallery page";
#  chose "show a lock pop"): tapping a locked game's button (e.g. Photo Duel "Coins or $1" under LEVEL 2) stays on Games
#  and opens a small pop: "<Game> opens at Level N", "Get 4 photos to 70 to open it. You have k of 4.", one blue Got it.
#  No toast and no jump to the Gallery map. The "Open gallery ›" banner button is unchanged.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* lockpop */' in s: sys.exit('lockpop already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("const at = +d.dataset.gxlock, N = window.__GM.G; toast(`Unlock at ${N[at].nm}: score 70+ on 4 ${N[at - 1].nm} photos`); ACT.map(); });",
  """const at = +d.dataset.gxlock; /* lockpop */ let nm = '', el = b; while (el && el !== d && !nm) { const m = (el.textContent || '').match(/([A-Z][a-z]+ (?:Duels?|Jackpot|Knockout|Showdown|Championships?))/); if (m && el.textContent.length < 160) nm = m[1]; el = el.parentElement; }
      const k = Math.min(4 * at, (S.photos || []).filter(q => q.s && q.s.total >= 70 && !q.card).length), need = 4 * at;
      celebrate({ title: `${nm || 'This game'} opens at Level ${at + 1}`, text: `Get ${need} photos to 70 to open it. You have <b>${k} of ${need}</b>.`, cta: 'Got it', onCta: () => {}, later: '', onLater: null });
      try { const x = document.querySelector('#coach .cr-score'); if (x) x.remove(); const ph = document.querySelector('#coach .cr-photo'); if (ph) { ph.innerHTML = '<span class="lkp-ic" aria-hidden="true">🔒</span>'; ph.classList.add('lkp'); } } catch (e2) {} });""")
css = """<style>/* lockpop */
html body #coach .cr-photo.lkp{display:grid!important;place-items:center!important;width:150px!important;height:150px!important;background:linear-gradient(#FFF6DA,#FBE7A6)!important}
html body #coach .cr-photo.lkp .lkp-ic{font-size:84px;line-height:1}
</style>
"""
i = s.rindex('</body>'); s = s[:i] + css + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('lockpop ok')
