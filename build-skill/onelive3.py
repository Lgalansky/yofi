# onelive3 (Dec 20, user on the combined Gold pop: "You don't need 2 medals, make the 70 into a medal. Remove the 10 points
#  to Diamond"): the 🥇 badge on the photo is gone and the score chip is a gold rosette medal (gold disc, inner ring, two
#  blue ribbons, score in Fraunces) like the Improve screen's; the "N points to Diamond" heading is removed (bar and the
#  "Diamond earns 15 coins per vote · Diamond (80+) can't be grabbed" line stay). Diamond/Elite photos get their colour.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* onelive3 */' in s: sys.exit('onelive3 already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("if (L) b.querySelector('.cr-photo').insertAdjacentHTML('beforeend', `<span class=\"lvp-md\" aria-hidden=\"true\">${L[1]}</span>`); b.querySelector('h2').insertAdjacentHTML('beforebegin', `<span class=\"lvp-k\">${L ? L[0] + ' · Live' : 'Live'}</span>`);",
  """b.querySelector('h2').insertAdjacentHTML('beforebegin', `<span class="lvp-k">${L ? L[0] + ' · Live' : 'Live'}</span>`);
      /* onelive3: one medal */ const sc = b.querySelector('.cr-score'), tone = !L ? ['#E9ECF2', '#B9C1CF', '#8C97AA'] : L[0] === 'Diamond' ? ['#E6F4FF', '#8CC8F2', '#3E8FD0'] : L[0] === 'Elite' ? ['#F1E6FF', '#B78CF2', '#7A4FC4'] : ['#FFF3B8', '#F6CF4A', '#D99A17'];
      if (sc) { sc.classList.add('ol-md'); sc.innerHTML = `<svg viewBox="0 0 100 120" aria-hidden="true"><defs><radialGradient id="olg${q.id}" cx="38%" cy="30%" r="75%"><stop offset="0" stop-color="${tone[0]}"/><stop offset=".55" stop-color="${tone[1]}"/><stop offset="1" stop-color="${tone[2]}"/></radialGradient></defs><path d="M30 78 20 116 34 106 42 118 50 82Z" fill="#2A5FDC"/><path d="M70 78 80 116 66 106 58 118 50 82Z" fill="#1C45B5"/><circle cx="50" cy="50" r="46" fill="url(#olg${q.id})"/><circle cx="50" cy="50" r="37" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="3"/><circle cx="50" cy="50" r="46" fill="none" stroke="${tone[2]}" stroke-width="2.5"/></svg><b>${q.s.total}</b>`; }""")
R("const html = nx ? `<div class=\"ol-nx\"><b>${nx[1] - v} point${nx[1] - v === 1 ? '' : 's'} to ${nx[0]}</b><span class=\"ol-bar\">",
  "const html = nx ? `<div class=\"ol-nx\"><span class=\"ol-bar\">")
css = """<style>/* onelive3 */
html body #coach .crbox .cr-score.ol-md{width:84px!important;height:100px!important;background:none!important;border:0!important;box-shadow:none!important;border-radius:0!important;padding:0!important;display:block!important;filter:drop-shadow(0 6px 10px rgba(120,80,0,.35))}
html body #coach .crbox .cr-score.ol-md svg{position:absolute;inset:0;width:100%;height:100%}
html body #coach .crbox.crbox.lvp .cr-score.ol-md.ol-md,html body #coach .crbox.lvp[class*=lvp-] .cr-score.ol-md{background:transparent!important;background-image:none!important;border:0!important;outline:0!important;box-shadow:none!important}
html body #coach .crbox .cr-score.ol-md::before,html body #coach .crbox .cr-score.ol-md::after{content:none!important;display:none!important}
html body #coach .crbox .cr-score.ol-md b{position:absolute;left:0;right:0;top:20px;text-align:center;font:900 34px/1 Fraunces,serif;color:#14213D}
html body #coach .crbox .ol-nx{margin-top:12px}
</style>
"""
i = s.rindex('</body>'); s = s[:i] + css + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('onelive3 ok')
