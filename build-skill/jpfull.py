# Skill preview (Dec 23, user: "Duel jackpot not opening up full screen with all the categories"): the jackpot card on Games opened one
#  category's pop. The whole card now opens the full Jackpot Duels page (all 7 categories); closing a duel from there returns to that page.
# Usage: python3 build-skill/jpfull.py in.html out.html   (preview: after coincount.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '<!-- jpfull -->' in s: sys.exit('jpfull already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
R('<button class="gx-hero jh" data-gxk="${hero.k}">', '<button class="gx-hero jh" data-gx="jps" data-jph="${hero.k}">')
R("e: HL ? 'View ›' : hero.on ? 'Beat it · $1' : HM ? 'Get ready ›' : 'Add a photo ›', c: hero.on && !HL ? 'jh-c' : 'jh-f' }", "e: 'Pick a duel ›', c: 'jh-f' }")
# closing a duel opened from the page goes back to the page
R("goCash(); closeSheet(); setTimeout(() => lgCat(k), 260); });\n    on('[data-jcimp]'", "goCash(); closeSheet(); setTimeout(() => { lgCat(k); window.__jpBack = 1; }, 260); });\n    on('[data-jcimp]'")
R("  window.__gxMy = mySheet; window.__gxJps = jpSheet;", """  window.__gxMy = mySheet; window.__gxJps = jpSheet;
  document.addEventListener('click', e => { if (!window.__jpBack) return; const sh = document.getElementById('sheet'); if (!sh || !sh.contains(e.target)) { if (!(e.target.closest && e.target.closest('[data-shclose], .stg-x'))) return; }
    const b = e.target.closest('button'); if (!b) return; if (b.matches('[data-shclose], .stg-x, [aria-label="Close"]')) { window.__jpBack = 0; if (!/Jackpot Duel/.test(sh.innerText)) return; setTimeout(() => { if (!sh.classList.contains('on')) jpSheet(); }, 340); } else if (/^Play for/.test(b.textContent.trim())) window.__jpBack = 0; }, true);""")
k = s.rindex('</body>'); s = s[:k] + '<!-- jpfull -->' + s[k:]
open(p, 'w', encoding='utf-8').write(s)
