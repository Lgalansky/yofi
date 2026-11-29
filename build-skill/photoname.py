# Skill preview: photo names stand out wherever they appear in a sentence or title (user chose A): bold italics in
# the app's burgundy title colour (#8E2530). In serif titles the name is serif italic; in body text it is bold italic.
# Covers pop-ups, sheets, the top-of-Vote card and the steal screen (gold there, on the dark background).
# Names come from your photos and the sample/rival photos. Buttons are left alone (their colour means the cost).
# Player names (Emma, @kim.selfies) are bold navy, not italic, so a person never looks like a photo.
# Usage: python3 build-skill/photoname.py in.html out.html  (run last)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
JS = r'''
// ---- photo names: bold italic burgundy ----
(() => { let re = null, sig = '';
  const names = () => { const set = new Set(); try { (S.photos || []).forEach(p => { if (p.nm) set.add(p.nm); else if (p.s) { try { set.add(alName(p)); } catch (e) {} } }); } catch (e) {}
    try { SEED.forEach(x => x.title && set.add(x.title)); } catch (e) {} try { (window.__rdWall || []).forEach(w => w.nm && set.add(w.nm)); } catch (e) {}
    return [...set].filter(n => n && n.length >= 3 && n !== 'Photo').sort((a, b) => b.length - a.length); };
  const players = () => { const set = new Set(); try { RIVALS.forEach(r => { set.add(r.n); set.add('@' + r.h); }); } catch (e) {} try { OPP.forEach(o => o.h && set.add('@' + o.h)); } catch (e) {}
    try { ((S.lg || {}).pl || []).forEach(o => o.h && set.add('@' + o.h)); } catch (e) {} return [...set].filter(n => n && n.length >= 3); };
  let PL = new Set();
  const getRe = () => { const pl = players(); PL = new Set(pl); const n = [...new Set([...names(), ...pl])].sort((a, b) => b.length - a.length), k = n.join('|'); if (k !== sig) { sig = k; re = n.length ? new RegExp('(^|[^\\p{L}@])(' + n.map(x => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|') + ')(?![\\p{L}])', 'gu') : null; } return re; };
  const SKIP = 'button,.btn,input,textarea,.pnm,.unm,.rd-who,.shp-card,.lgx,.c3-jp,.a2-sl,.tot-c,.rd-card,.sdr,.gpl,.sd-l,.im2-t,em,.pj-ph,figcaption,.vg-cta';
  function wrap(root) { const r = getRe(); if (!r || !root) return; const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), hits = [];
    while (w.nextNode()) { const t = w.currentNode, el = t.parentElement; if (!el) continue; const cx = el.closest(SKIP); if (cx && cx.id !== 'vgGoal') continue; r.lastIndex = 0; if (r.test(t.nodeValue)) hits.push(t); }
    hits.forEach(t => { const f = document.createDocumentFragment(); let last = 0, m; const v = t.nodeValue; r.lastIndex = 0;
      while ((m = r.exec(v))) { const st = m.index + m[1].length; f.appendChild(document.createTextNode(v.slice(last, st))); const sp = document.createElement('span'); sp.className = PL.has(m[2]) ? 'unm' : 'pnm'; sp.textContent = m[2]; f.appendChild(sp); last = st + m[2].length; }
      f.appendChild(document.createTextNode(v.slice(last))); t.parentNode.replaceChild(f, t); }); }
  let q = 0; const run = () => { q = 0; ['#sheetBody', '#coach', '#vgGoal', '#raid', '.shm', '#flowBody', '#studio .im2-sh'].forEach(sel => document.querySelectorAll(sel).forEach(wrap)); };
  new MutationObserver(() => { if (!q) q = requestAnimationFrame(run); }).observe(document.body, { childList: true, subtree: true, characterData: true });
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]
CSS = r'''
.pnm{font-weight:900;font-style:italic;color:#8E2530}.unm{font-weight:900;font-style:normal;color:#2D4E86}#raid .unm{color:#BFD6FF;margin:0!important;padding:0!important;width:auto!important;height:auto!important;background:none!important;box-shadow:none!important;display:inline!important;border-radius:0!important}#raid .pnm,.lgx .pnm{color:#F3D27A}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('photoname ok')
