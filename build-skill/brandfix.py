# Skill preview: brand fix for the sheets added recently (lock, shields, shield offer, Judge status, steal reveal).
#  Buttons used the darkest navy (#14213D, nearly black). They now use the app's standard button navy (#2D4E86),
#  like every other free action. The round icon at the top of these sheets (🔒 / 🛡) is a gold medal on cream, in the
#  app's gold, instead of a near-black disc.
# Usage: python3 build-skill/brandfix.py in.html out.html  (run last)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
CSS = r'''
html body #sheetBody .shs .shs-go,html body #sheetBody .js .js-go,html body .sh-chip{background:#2D4E86!important;color:#fff!important;box-shadow:0 6px 16px rgba(45,78,134,.25)!important}
html body #sheetBody .shp-ic{background:radial-gradient(circle at 50% 35%,#FFF3B0,#E7B940 72%)!important;box-shadow:0 0 0 3px #B8862A,0 0 0 8px rgba(217,174,79,.22)!important}
html body #sheetBody .js-med{background:radial-gradient(circle at 50% 35%,#3A5C96,#2D4E86 70%)!important}
html body .shm-b,html body #raid .rd-shb{background:radial-gradient(circle at 50% 35%,#FFF3B0,#E7B940 72%)!important}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('brandfix ok')
