# Skill preview (Dec 18, user: "in the small pics I would not use medals, too small and busy"): on small thumbnails
# (Vote mission card, Gallery map, destination photo list, duel photo picker) the score is a plain white chip with a
# navy number, no medal face or ribbon tails. Medals stay on big photos (Improve, glow-up, Milo is live, duels, Free Roll).
# Usage: python3 build-skill/smallscore.py in.html out.html   (preview: after tourtop.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* smallscore */' in s: sys.exit('smallscore already applied')
SEL = ['.gm-ms em', '.gm-rt > b', '.dp-p > b']
P = 'html:is(#ssZa,#ssZb,#ssZc,html) body:is(#ssZd,#ssZe,body) '
face = ','.join(P + x + '[data-mg][data-mg][data-mg]' for x in SEL) + ',' + P + '#shell .gm-v .gm-th b,' + P + '#shell .gm-v .gm-th b.ok'
pse = ','.join(P + x + '[data-mg]::before,' + P + x + '[data-mg]::after' for x in SEL) + ',' + P + '#shell .gm-v .gm-th b::before,' + P + '#shell .gm-v .gm-th b::after'
CSS = """<style>/* smallscore */
%s{background:#fff!important;color:#14213D!important;box-shadow:0 0 0 1.5px #D9DEE8,0 2px 4px rgba(20,33,61,.25)!important;font-family:'Nunito Sans',sans-serif!important;font-weight:900!important}
%s{display:none!important;content:none!important}
</style>
""" % (face, pse)
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('smallscore ok')
