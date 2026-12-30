"""After collecting the jar, the Photo Bank card suggests improving a photo (Dec 30, 10:06 "Do you think the jar needs to prompt the user to improve the photos"). Runs last, after bankgold.py.
usage: python3 jarnudge.py in.html out.html
- For the 5 votes after Collect the card reads "Milo can be Diamond / 10 -> 15 coins per vote" with a gold Improve button, then goes back to the jar. Only for a photo the player can afford to improve; picks the one closest to its next level."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* jarnudge */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("if (had) { S.jarCol = (S.jarCol || 0) + 1;", "if (had) { S.jn = { v: S.votes || 0 }; S.jarCol = (S.jarCol || 0) + 1;")
R("    if (jar > 0 && n) return { k: 'earn', cls: '', fan, t: frT || word,", """    /* jarnudge */ if (S.jn && !fr) { const used = (S.votes || 0) - S.jn.v, NB = p => [70, 80, 90].find(b => p.s.total < b), cost = p => { try { return fixCost(p) || 0; } catch (e) { return 0; } };
      const p = used >= 0 && used < 5 ? earners.filter(p => !p.card && NB(p) && cost(p) > 0 && cost(p) <= (S.gems || 0)).sort((a, b) => (NB(a) - a.s.total) - (NB(b) - b.s.total))[0] : null;
      if (used < 0 || used >= 5) S.jn = null;
      else if (p) { const nb = NB(p), nx = GAL.BASE * galMult(nb), l = alName(p).length;
        return { k: 'nud', cls: 'jnd', fan: [{ p }], t: l > 5 ? `Make it ${galBand(nb)}` : `${nm(p)} can be ${galBand(nb)}`, s: `${rate(p)} → ${nx} coins per vote`, go: 'Improve', gc: '', act: () => { S.jn = null; S.cur = p.id; TU_GAL = false; WALL = false; AL_OPEN = null; save(); go('studio'); try { renderStudio(); } catch (e) {} } }; } }
    if (jar > 0 && n) return { k: 'earn', cls: '', fan, t: frT || word,""")
R("const tx = b.querySelector('.ea-tx'); if (!tx) return; const f = full() && (S.vgJar || 0) > 0;", "const tx = b.querySelector('.ea-tx'); if (!tx || b.classList.contains('jnd')) return; const f = full() && (S.vgJar || 0) > 0;")
P = "html:is(#jnA,#jnB,#jnC,#jnD,#jnE,#jnF,#jnG,#jnH,#jnQ,#jnR,html) body:is(#jnI,#jnJ,#jnK,#jnL,#jnM,#jnN,#jnO,#jnP,#jnS,body) #judge #eaCard.jnd"
CSS = """@ .ea-tx b{display:block!important;font:900 18px/1.25 Fraunces,Georgia,serif!important;white-space:nowrap!important;color:#1E2F55!important}
@ .ea-tx b u{font-style:italic!important;color:#8E2530!important;text-decoration:none!important}
@ .ea-tx small{display:block!important;font:800 15.5px/1.4 "Nunito Sans",sans-serif!important;white-space:nowrap!important;color:#1E2F55!important}
@ .ea-go{display:grid!important;place-items:center!important;flex:none!important;width:98px!important;min-width:0!important;height:46px!important;min-height:0!important;margin:0!important;padding:0!important;border:0!important;border-radius:99px!important;background:linear-gradient(#FFE27A,#F5B81F 55%,#DB9310)!important;box-shadow:inset 0 2px 2px rgba(255,255,255,.6),0 4px 0 #A86A08!important;font:900 18px Fraunces,Georgia,serif!important;color:#4A2E00!important;text-shadow:none!important}
@{min-height:90px!important;animation:jnIn .45s cubic-bezier(.3,1.5,.5,1)}
@media (max-width:410px){
@ .ea-tx b{font-size:16.5px!important}
@ .ea-go{width:88px!important;font-size:17px!important}
}
@keyframes jnIn{0%{transform:translateY(14px) scale(.96)}100%{transform:none}}
"""
CSS = '<style>/* jarnudge */\n' + '\n'.join(P + l[1:] if l.startswith(('@ ', '@{')) else l for l in CSS.split('\n')) + '</style>\n'
i = s.rfind('</body>'); s = s[:i] + CSS + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('jarnudge ok')
