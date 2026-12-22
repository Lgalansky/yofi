# Skill preview (Dec 23, user: "Instead of the blue ribbon add a trophy"): the photo in front wears a gold trophy, not the blue ribbon, and the words say trophy.
#  Jackpot Duels uses the same trophy in place of the crown, so one sign means "in front" everywhere.
# Usage: python3 build-skill/trophy.py in.html out.html   (preview: after pairsstage.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* trophy */' in s: sys.exit('trophy already applied')
CUP = lambda c, g: f'<svg class="{c}" viewBox="0 0 100 100" aria-hidden="true"><defs><linearGradient id="{g}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFE68A"/><stop offset=".5" stop-color="#FFC21F"/><stop offset="1" stop-color="#E58F08"/></linearGradient></defs><g stroke="#B96C04" stroke-width="2.5" stroke-linejoin="round"><path d="M26 18H10c0 22 8 32 24 34M74 18h16c0 22-8 32-24 34" fill="none" stroke-width="11"/><path d="M26 18H10c0 22 8 32 24 34M74 18h16c0 22-8 32-24 34" fill="none" stroke="#FFC21F" stroke-width="6.5"/><path d="M24 8h52c0 32-6 50-20 56v12h-12V64C30 58 24 40 24 8z" fill="url(#{g})"/><path d="M32 76h36l5 16H27z" fill="url(#{g})"/></g></svg>'
i = s.index("const CRW = '"); j = s.index("</svg>'", i) + 7; s = s[:i] + "const CRW = '" + CUP('crw-ic', 'tcA') + "'" + s[j:]
a = '<i class="jc-cr" aria-hidden="true">👑</i>'; assert s.count(a) == 1; s = s.replace(a, '<i class="jc-cr">' + CUP('', 'tcB') + '</i>')
for a, b in [('Blue ribbons', 'Trophies'), ('blue ribbons', 'trophies'), ('Blue ribbon', 'Trophy'), ('blue ribbon', 'trophy'), ('Ribbon holder', 'Trophy holder'), ('ribbon holder', 'trophy holder'), ('takes the ribbon', 'takes the trophy'), ('take the ribbon', 'take the trophy'), ('keep the ribbon', 'keep the trophy'), ('Win the ribbon', 'Win the trophy'), ('hold the ribbon', 'hold the trophy'), ('took the ribbon', 'took the trophy')]: s = s.replace(a, b)
W = 'html:is(#dsA,#dsB,html) body:is(#dsC,#dsD,body) '
css = f'<style>/* trophy */{W}#sheet .pj .pj-rib,{W}#sheet .pj.stj .pj-rib,{W}#sheet#sheet .pj[data-dsj] .pj-rib{{left:-3px!important;top:auto!important;bottom:-12px!important;width:62px!important;height:62px!important;transform:none!important;z-index:5}}{W}#sheet .pj .pj-rib svg{{width:62px!important;height:62px!important}}{W}#sheet .jc .jc-cr{{left:-10px!important;top:auto!important;bottom:14px!important;transform:none!important;width:52px!important;height:52px!important;filter:drop-shadow(0 3px 4px rgba(0,0,0,.35))}}{W}#sheet .jc .jc-cr svg{{width:52px!important;height:52px!important;max-width:none!important;display:block}}</style>'
k = s.rindex('</body>'); s = s[:k] + css + s[k:]
open(p, 'w', encoding='utf-8').write(s)
