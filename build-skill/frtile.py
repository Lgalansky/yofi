# Skill preview (Dec 19, user: "use the tile"): the Daily Free Roll no longer opens by itself once a day (it popped too
# early, right after a first upload, before the player had voted). Instead a slim tile sits on the Vote screen under the
# photos: trophy, "Daily Free Roll · $100", a bar and "N/100 votes today" (→ "You qualified! Enter your photo" at 100).
# Tapping it opens the Free Roll. It opens once by itself only when you reach 100 votes that day (a reward, not an
# interruption).
# Usage: python3 build-skill/frtile.py in.html out.html   (preview: after crpop.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* frtile */' in s: sys.exit('frtile already applied')
a = "    if (!S || !S.user || S.frIntro === new Date().toDateString()) return;"
assert s.count(a) == 1
s = s.replace(a, """    /* frtile */ if (!S || !S.user) return;
    { const td = new Date().toDateString(); if (!S.dt || S.dt.d !== td) { S.dt = { d: td, b: S.votes || 0 }; save(); }
      const dv = Math.max(0, (S.votes || 0) - S.dt.b), N = 100, ok = dv >= N, pn0 = document.getElementById('panes'), onV = pn0 && pn0.dataset.at === 'judge';
      let t = document.getElementById('frTile'); const host = document.getElementById('judge');
      if (host && !t) { t = document.createElement('button'); t.id = 'frTile'; t.type = 'button'; t.onclick = () => { if (window.__frPage) window.__frPage(); }; host.appendChild(t); }
      if (t) { const html = `<i class="frt-ic">🏆</i><span class="frt-tx"><b>Daily Free Roll · <em>$100</em></b><span class="frt-bar"><u style="width:${Math.min(100, dv)}%"></u></span><small>${ok ? 'You qualified! Enter your photo' : `${dv}/${N} votes today`}</small></span><i class="frt-go">›</i>`; if (t.dataset.h !== html) { t.innerHTML = html; t.dataset.h = html; } t.classList.toggle('frt-ok', ok); t.style.display = onV && !document.querySelector('#vfTile') ? '' : 'none'; }
      if (ok && S.frQual !== td && onV && !document.querySelector('#coach.on, #sheet.on, #flow.on, .jb-pop, .gm-pop, #fv, #dp')) { S.frQual = td; save(); if (window.__frPage) window.__frPage(); }
      return; }
    if (S.frIntro === new Date().toDateString()) return;""")
CSS = """<style>/* frtile */
html body #frTile{position:absolute;left:14px;right:14px;bottom:calc(var(--pbH, 150px) + 12px);z-index:5;display:flex;align-items:center;gap:10px;padding:8px 12px;border:0;border-radius:18px;background:#FFFCF4;box-shadow:0 0 0 1.5px #E8DCC2,0 6px 14px -8px rgba(20,33,61,.4);text-align:left;font-family:'Nunito Sans',sans-serif;color:#14213D;cursor:pointer}
html body #frTile .frt-ic{font-style:normal;font-size:24px;flex:none}
html body #frTile .frt-tx{flex:1;min-width:0}
html body #frTile b{display:block;font:900 16px Fraunces,Georgia,serif}html body #frTile b em{font-style:normal;color:#178045}
html body #frTile .frt-bar{display:block;height:7px;margin:4px 0 2px;border-radius:99px;background:#E9DFCB;overflow:hidden}
html body #frTile .frt-bar u{display:block;height:100%;border-radius:99px;background:linear-gradient(#5B90F5,#2A5FDC)}
html body #frTile small{font:800 12px 'Nunito Sans';color:#5D4B44}
html body #frTile .frt-go{font-style:normal;font:900 22px 'Nunito Sans';color:#2A5FDC}
html body #frTile.frt-ok{box-shadow:0 0 0 2px #23A05A,0 6px 14px -8px rgba(20,33,61,.4)}html body #frTile.frt-ok small{color:#178045}
</style>
<script>/* frtile pos */ setInterval(() => { const pb = document.querySelector('#judge .pb-dd, .pb-dd, #pbCard'), t = document.getElementById('frTile'), j = document.getElementById('judge'); if (!t || !j) return; const tab = document.querySelector('.pb-tab'); if (tab && tab.offsetParent) { const jr = j.getBoundingClientRect(), tr = tab.getBoundingClientRect(); t.style.bottom = 'auto'; t.style.top = Math.round(tr.top - jr.top - t.offsetHeight - 14 + j.scrollTop) + 'px'; } }, 300);</script>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('frtile ok')
