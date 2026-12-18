# Skill preview (Dec 18, user: "looks good, now another one"): Pairs Duel and Judge Duel get the Photo Duel stage
# layout: ribbon, How to play pill centred under it (opens to the steps and the full rules), You vs rival as round
# avatars (players compete, not photos) with the coral VS, Change rival as a small link, one cream panel ("Winner gets
# $X", the game's own one-line rule, the entry choices when the game has them), the green button. Built by re-using the
# Photo Duel scripts (stageduel, howplay, howfold, howtop, howcenter) for every other duel kind.
# Usage: python3 build-skill/stageduels.py in.html out.html   (preview: after howcenter.py)
import sys, os, subprocess, tempfile
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* stageduels */' in s: sys.exit('stageduels already applied')
here = os.path.dirname(os.path.abspath(__file__))
blank = '<html><body>\n</body></html>'
d = tempfile.mkdtemp(); f = os.path.join(d, 'b.html'); open(f, 'w').write(blank)
for n in ['stageduel', 'howplay', 'howfold', 'howtop', 'howcenter']:
    subprocess.run([sys.executable, os.path.join(here, n + '.py'), f, f], check=True, capture_output=True)
add = open(f).read()
add = add[add.find('<body>') + 6: add.rfind('</body>')]
for n in ['stageduel', 'howplay', 'howfold', 'howtop', 'howcenter']:
    add = add.replace('/* %s */' % n, '/* %s:others */' % n)
add = add.replace('.dx.dxk-pd', '.dx:not(.dxk-pd)').replace('data-stg', 'data-stg2').replace('dataset.stg ', 'dataset.stg2 ')
add = add.replace('dx.dataset.stg = 1', 'dx.dataset.stg2 = 1').replace("not([data-stg2])", "not([data-stg2])")
# fixed-entry games (no $1/$5/$10 choice) and the game's own one-line rule
add = add.replace("if (!h || !vs || !st || !go) return;", "if (!h || !vs || !go) return;")
add = add.replace("<p class=\"stg-ln\">Voters pick the winner</p>`;",
  "<p class=\"stg-ln\">${([...dx.querySelectorAll('.dx-how p')].map(q => q.textContent.replace(/^\\s*\\d+/, '').trim()).find(t => /win/i.test(t) && !/tied/i.test(t)) || 'Beat your rival to win')}</p>`;")
add = add.replace("    st.parentNode.insertBefore(panel, st); panel.appendChild(st);",
  "    if (!st) { const m = dx.textContent.match(/Winner gets\\s*(\\$[\\d.,]+)/); panel.querySelector('.stg-win').textContent = m ? m[1] : ''; const sec = dx.querySelector('.dx-sec'); (sec || go).parentNode.insertBefore(panel, sec || go); [...dx.children].forEach(x => { if (sec && (sec.compareDocumentPosition(x) & 4) && x !== go && !x.contains(go) && !x.classList.contains('dx-rtx') && x !== panel) x.classList.add('stg-hide'); }); if (sec) sec.classList.add('stg-hide'); return; }\n    st.parentNode.insertBefore(panel, st); panel.appendChild(st);")
add = add.replace("const v = win(d); if (v && w.textContent !== v)", "if (!d.querySelector('.dx-st')) return; const v = win(d); if (v && w.textContent !== v)")
CSS = '''<style>/* stageduels */
html body .dx:not(.dxk-pd).stg .stg-hide{display:none!important}
html body .dx:not(.dxk-pd).stg .dx-fig.me,html body .dx:not(.dxk-pd).stg .dx-fig.them{transform:none}
html body .dx:not(.dxk-pd).stg .dx-fr{width:136px;height:136px!important;padding:6px!important;border-radius:50%!important}
html body .dx:not(.dxk-pd).stg .dx-fr>*:not(.shb){width:124px!important;height:124px!important;border-radius:50%!important;overflow:hidden}
html body .dx:not(.dxk-pd).stg .dx-fr img{width:124px!important;height:124px!important;border-radius:50%!important}
html body .dx:not(.dxk-pd).stg .dx-rib{top:146px}
html body .dx:not(.dxk-pd).stg .dx-under{margin-top:38px!important}
html body .dx:not(.dxk-pd).stg .dx-mid{margin-top:-20px!important}
html body div.dx:not(.dxk-pd).stg button.dx-chg,html body div.dx:not(.dxk-pd).stg [data-dxrv]{background:none!important;border:0!important;box-shadow:none!important;padding:2px 4px!important;font:900 15px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important}
html body div.dx:not(.dxk-pd).stg [data-dxrv] img{display:none!important}
</style>
'''
k = s.rfind('</body>'); s = s[:k] + CSS + add + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('stageduels ok')
