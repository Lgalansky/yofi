# Skill preview (Dec 17, user: "In voting remove the crowd split comment").
# The "Crowd split 48/52" note under a close vote is gone (the photos already show each side's %).
# Usage: python3 build-skill/nosplit.py in.html out.html   (preview: after frfix.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
a = "  if (near) tr.insertAdjacentHTML('beforeend', `<span class=\"tot-x nm\">Crowd split ${mine}/${100 - mine}</span>`);"
assert s.count(a) == 1, s.count(a)
s = s.replace(a, "  /* nosplit: no 'Crowd split' note */")
s = s.replace('</body>', '<style>/* nosplit */html body .tot-x.nm{display:none!important}</style>\n</body>', 1) if False else s
i = s.rfind('</body>'); s = s[:i] + '<style>/* nosplit */html body .tot-x.nm{display:none!important}</style>\n' + s[i:]
open(p, 'w').write(s); print('nosplit ok')
