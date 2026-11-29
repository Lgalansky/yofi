# Skill preview: the Payday pop-up fits on a phone however many photos and stolen cards you have (user feedback).
#  - Each section shows its top earners, sorted by coins: 2 stolen cards; 2 of your photos (3 when you have no
#    stolen cards). The rest fold into one slim "+ N more cards   +12" line with their combined coins.
#  - Rows are more compact, and the "Stealing earned you +N extra" line is dropped (each card already shows its coins).
#  - The pop-up is capped at 86% of the screen height; the list still scrolls as a last resort.
# Usage: python3 build-skill/payfit.py in.html out.html  (run after platsafe.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)

MORE = r'''  const more = (arr, n, word, cls = '') => { const rest = arr.slice(n); if (!rest.length) return ''; const c = rest.reduce((a, x) => a + x.c, 0);
    return `<div class="jp-more ${cls}" style="animation-delay:${(.35 + k++ * .18).toFixed(2)}s"><span>+ ${rest.length} more ${word}${rest.length === 1 ? '' : 's'}</span><em data-jc="${c}" data-jd="${(.35 + (k - 1) * .18).toFixed(2)}">+0</em></div>`; };
  mine.sort((a, b) => b.c - a.c); won.sort((a, b) => b.c - a.c); const nMine = won.length ? 2 : 3;
'''
R("  const pk = x => `${per(x.p)} 🟡 a vote`;\n  const h = held[0], lt = stlLeft()",
  "  const pk = x => `${per(x.p)} 🟡 a vote`;\n" + MORE + "  const h = held[0], lt = stlLeft()")
R("${mine.map(x => row(x, `${tier(x.p)}${pk(x)}`)).join('')}",
  "${mine.slice(0, nMine).map(x => row(x, `${tier(x.p)}${pk(x)}`)).join('')}${more(mine, nMine, 'photo')}")
R("won.map(x => row(x, `${tier(x.p)}${pk(x)} · from ${esc(rvName(x.p.card.from))}`, 'won')).join('')",
  "won.slice(0, 2).map(x => row(x, `${tier(x.p)}${pk(x)} · from ${esc(rvName(x.p.card.from))}`, 'won')).join('') + more(won, 2, 'card', 'won')")
R(" + (wonT ? `<p class=\"jp-note\" style=\"animation-delay:${(.45 + k * .18).toFixed(2)}s\">🎉 Stealing earned you <b>+${wonT}</b> extra</p>` : '')", "")

CSS = r'''
html body .jpbox{max-height:86vh!important;max-height:86dvh!important}
html body .jpbox .jp-r{padding:4px 10px 4px 5px!important;margin-bottom:5px!important;gap:9px!important;min-height:0!important}
html body .jpbox .jp-r>img{width:34px!important;height:34px!important;border-radius:9px!important}
html body .jpbox .jp-r b{font-size:.98rem!important;line-height:1.15!important}
html body .jpbox .jp-r small{font-size:.74rem!important;line-height:1.2!important}
html body .jpbox .jp-r .jp-t{font-size:.7rem!important;padding:1px 6px!important}
html body .jpbox .jp-r em{font-size:1.05rem!important}
html body .jpbox .jp-list h3{margin:6px 0 5px!important}
html body .jpbox h2#jpT{margin:6px 0 2px!important}
html body .jpbox .jp-sub{margin:0 0 6px!important}
html body .jpbox .jp-go{margin-top:10px!important}
html body .jpbox .bt-no{padding-top:6px!important;padding-bottom:4px!important}
html body .jpbox .jp-more{display:flex;align-items:center;justify-content:space-between;padding:2px 12px 2px 14px;margin:-1px 0 6px;font:800 .82rem 'Nunito Sans',sans-serif;color:#7A6650;animation:cpop .4s both}
html body .jpbox .jp-more em{font:800 .9rem 'Nunito Sans',sans-serif;font-style:normal;color:#2D4E86}
html body .jpbox .jp-more.won em{color:#8A6410}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('payfit ok')
