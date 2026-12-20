# onelive2 (Dec 20, user: "Need to add some of the text you deleted from the Best friends live pop into the one we kept"):
#  the combined "<photo> is Gold!" pop gets back the live pop's next-level progress: "N points to Diamond", a bar from
#  the current level to the next, "Diamond earns 15 coins per vote", and the shield line "Diamond (80+) can't be grabbed".
#  Top level reads "Top level! Earns 20 coins per vote". Still one button.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* onelive2 */' in s: sys.exit('onelive2 already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("b.querySelector('h2').insertAdjacentHTML('beforebegin', `<span class=\"lvp-k\">${L ? L[0] + ' · Live' : 'Live'}</span>`); } catch (e) {} };",
  """b.querySelector('h2').insertAdjacentHTML('beforebegin', `<span class="lvp-k">${L ? L[0] + ' · Live' : 'Live'}</span>`);
      /* onelive2 */ const v = q.s.total, T = [['Silver', 60, 5], ['Gold', 70, 10], ['Diamond', 80, 15], ['Elite', 90, 20]], ci = T.reduce((a, x, k) => v >= x[1] ? k : a, 0), cur = T[ci], nx = T[ci + 1];
      const lo = v >= cur[1] ? cur[1] : Math.min(v, 60), pct = nx ? Math.max(6, Math.min(100, (v - lo) / (nx[1] - lo) * 100)) : 100;
      const html = nx ? `<div class="ol-nx"><b>${nx[1] - v} point${nx[1] - v === 1 ? '' : 's'} to ${nx[0]}</b><span class="ol-bar"><i style="width:${pct}%"></i></span><small>${nx[0]} earns ${nx[2]} coins per vote${v < 80 ? ' · 🛡️ Diamond (80+) can’t be grabbed' : ''}</small></div>`
        : `<div class="ol-nx"><b>Top level!</b><small>Earns 20 coins per vote</small></div>`;
      const tx = b.querySelector('.cr-txt, p'); (tx || b.querySelector('h2')).insertAdjacentHTML('afterend', html); } catch (e) {} };""")
css = """<style>/* onelive2 */
#coach .crbox .ol-nx{margin:10px 6px 4px;display:grid;gap:6px;justify-items:center;text-align:center}
#coach .crbox .ol-nx b{font:900 20px/1.15 Fraunces,serif;color:#14213D}
#coach .crbox .ol-nx .ol-bar{display:block;width:86%;height:10px;border-radius:99px;background:#EADFC6;overflow:hidden}
#coach .crbox .ol-nx .ol-bar i{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,#3A6EE8,#2A5FDC)}
#coach .crbox .ol-nx small{font:700 14px/1.3 'Nunito Sans',sans-serif;color:#5A4E3C}
</style>
"""
i = s.rindex('</body>'); s = s[:i] + css + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('onelive2 ok')
