# grabdog (Dec 19, user chose "Photo Grab + Guard Dog" and a prize pop when one is revealed):
#  - Every player-facing "raid" becomes "grab" (raided -> grabbed, Raid protection -> Grab-proof, RAID -> GRAB) and every
#    "shield" becomes "Guard Dog" (shields -> guard dogs). Done on the text players see (text, aria-label, title, alt),
#    so code names and saved data are unchanged.
#  - Tile art: the RAID tile now reads PHOTO GRAB (assets/grab.jpg) and the SHIELD tile is a GUARD DOG on the shield
#    (assets/guarddog.jpg).
#  - Revealing a Guard Dog tile opens a prize pop: ribbon "You got a Guard Dog!", the tile art, one line ("It chases off
#    the next photo grab, so your photos keep earning for you. You have N of 3."), blue "Got it".
import sys, base64, os, re
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* grabdog */' in s: sys.exit('grabdog already applied')
d = os.path.dirname(os.path.abspath(__file__))
def url(n): return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(d, 'assets', n), 'rb').read()).decode()
for var, f in (('ST_IMG', 'grab.jpg'), ('SHD_IMG', 'guarddog.jpg')):
    m = re.search(var + r" = '(data:image/[a-z]+;base64,[A-Za-z0-9+/=]+)'", s); assert m, var
    s = s[:m.start(1)] + url(f) + s[m.end(1):]
_raid = base64.b64encode(open(os.path.join(d, 'assets', 'raid.jpg'), 'rb').read()).decode()
assert s.count(_raid) >= 1, 'raid art not found'
s = s.replace(_raid, base64.b64encode(open(os.path.join(d, 'assets', 'grab.jpg'), 'rb').read()).decode())
s = s.replace('alt="Steal: take another player’s treasure"', 'alt="Photo Grab: take a rival’s photo for 48 hours"', 1)
s = s.replace('alt="Shield: blocks one steal"', 'alt="Guard Dog: chases off one photo grab"', 1)
A = "else if (kind === 'shield') { S.shields = Math.min(VF_MAXSH, (S.shields || 0) + 1); save(); vfShPaint(); const sb = $('#vfSh'); if (sb) { sb.classList.remove('bump'); void sb.offsetWidth; sb.classList.add('bump'); } done(1600); }"
assert s.count(A) == 1
s = s.replace(A, A[:-1] + " setTimeout(() => { try { const n = Math.min(VF_MAXSH, (S.shields || 0) + (S.photos || []).filter(q => q.shield).length); window.__celebrate && window.__celebrate({ src: SHD_IMG, score: '', title: 'You got a Guard Dog!', text: `It chases off the next photo grab, so your photos keep earning for you. You have <b>${n} of ${VF_MAXSH}</b>.`, cta: 'Got it', onCta: () => {} }); const b = document.querySelector('#coach .crbox'); if (b) b.classList.add('gdp'); [60, 250].forEach(t => setTimeout(() => { const g = document.querySelector('#coach .crbox.gdp #crGo'); if (g) { g.classList.remove('green', 'gold'); g.classList.add('blue'); } }, t)); } catch (e) {} }, 1750); }", 1)
JS = r"""<script>/* grabdog */
(() => {
  const R = [[/\bRaid protection\b/g, 'Grab-proof'], [/\braid protection\b/g, 'grab-proof'], [/\bblocks (a|one) raid\b/gi, 'chases off $1 grab'],
    [/\bstops a capture\b/g, 'chases off a grab'], [/\bRAIDS\b/g, 'GRABS'], [/\bRAID\b/g, 'GRAB'], [/\bRAIDED\b/g, 'GRABBED'],
    [/\bRaided\b/g, 'Grabbed'], [/\braided\b/g, 'grabbed'], [/\bRaiders\b/g, 'Grabbers'], [/\braiders\b/g, 'grabbers'], [/\bRaider\b/g, 'Grabber'], [/\braider\b/g, 'grabber'],
    [/\bRaiding\b/g, 'Grabbing'], [/\braiding\b/g, 'grabbing'], [/\bRaids\b/g, 'Grabs'], [/\braids\b/g, 'grabs'], [/\bRaid\b/g, 'Grab'], [/\braid\b/g, 'grab'],
    [/\bSHIELDS\b/g, 'GUARD DOGS'], [/\bSHIELD\b/g, 'GUARD DOG'], [/\bShielded\b/g, 'Guarded'], [/\bshielded\b/g, 'guarded'],
    [/\bShields\b/g, 'Guard Dogs'], [/\bshields\b/g, 'guard dogs'], [/\bShield\b/g, 'Guard Dog'], [/\bshield\b/g, 'guard dog']];
  const T = /raid|shield/i, fix = v => { let o = v; for (const [a, b] of R) o = o.replace(a, b); return o; };
  const SKIP = { SCRIPT: 1, STYLE: 1, TEXTAREA: 1, INPUT: 1, NOSCRIPT: 1 };
  const node = n => { if (n.nodeType === 3) { const v = n.nodeValue; if (v && T.test(v) && !(n.parentNode && SKIP[n.parentNode.nodeName])) { const w = fix(v); if (w !== v) n.nodeValue = w; } return; }
    if (n.nodeType !== 1 || SKIP[n.nodeName]) return;
    for (const a of ['aria-label', 'title', 'alt']) { const v = n.getAttribute && n.getAttribute(a); if (v && T.test(v)) { const w = fix(v); if (w !== v) n.setAttribute(a, w); } }
    const tw = document.createTreeWalker(n, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT); let c; while ((c = tw.nextNode())) { if (c.nodeType === 3) node(c); else if (!SKIP[c.nodeName]) for (const a of ['aria-label', 'title', 'alt']) { const v = c.getAttribute(a); if (v && T.test(v)) { const w = fix(v); if (w !== v) c.setAttribute(a, w); } } } };
  new MutationObserver(rs => { for (const r of rs) { if (r.type === 'characterData') node(r.target); else if (r.type === 'attributes') node(r.target); else r.addedNodes.forEach(node); } })
    .observe(document.documentElement, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ['aria-label', 'title', 'alt'] });
  const go = () => node(document.body); if (document.body) go(); else document.addEventListener('DOMContentLoaded', go);
  setTimeout(() => { try { if (document.title && T.test(document.title)) document.title = fix(document.title); } catch (e) {} }, 500);
})();
</script>
<style>/* grabdog */
#coach .crbox.gdp .cr-score{display:none!important}
#coach .crbox.gdp img{object-fit:contain!important;background:#0B1A48!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('grabdog ok')
