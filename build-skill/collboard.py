# Skill preview: option B, a collections board instead of a path (user decision).
#  - Every collection is open from the start: any photo you add or capture starts its collection. No 🔒 tabs, no
#    "opens after Pets", no "choose your next collection" step.
#  - The map is replaced by "Your collections": a "next step" bar (the started collection closest to Gold) and one tile
#    per collection with its 3 photo slots and scores, empty "+" slots, a short line on what is left, a progress bar to
#    Gold, and its vote scene behind it (faint and "🔒 Scene at Gold" until earned, full colour once earned).
#    It opens from the 🗺 badge (never by itself over another screen). Tapping a tile opens that collection in the gallery, or the upload for an empty one.
#  - The gallery's 4th "next collection" tile is gone (nothing is locked now).
#  - The capture wall no longer locks cards from collections you haven't started.
# Usage: python3 build-skill/collboard.py in.html out.html  (run after capfront.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("const galOpen = c => { const i = GAL.PATH.indexOf(c); return i <= 0 || galRank((S.galBest || {})[GAL.PATH[i - 1]]) >= 1; };",
  "const galOpen = c => GAL.PATH.includes(c);")
R("cs.forEach((c, i) => { const w = W[+c.dataset.rd]; if (!w || own(w.cat)) return;",
  "cs.forEach((c, i) => { const w = W[+c.dataset.rd]; if (!w || own(w.cat) || window.__allOpen) return;")
JS = r'''
// ---- option B: every collection open; "Your collections" board replaces the map ----
(() => { window.__allOpen = 1; try { if (S.galPick) { S.galPick = null; save(); } } catch (e) {}
  const IC = { pets: '🐾', travel: '✈️', night: '🍃', selfie: '👨‍👩‍👧', fitness: '🌷', food: '🧁', style: '🏠' };
  function info(c) { const r = galRoom(c), ph = S.photos.filter(p => p.s && p.cat === c && !p.heldBy && !p.card).sort((a, b) => b.s.total - a.s.total).slice(0, 3);
    const n = ph.length, low = ph.filter(p => p.s.total < 70), adds = 3 - n, gold = galRank((S.galBest || {})[c]) >= 1 || (n === 3 && !low.length);
    const parts = []; if (adds && n) parts.push(`Add ${adds}`); if (low.length === 1) parts.push(`improve ${low[0].s.total} to 70`); else if (low.length) parts.push(`${low.length} to 70`);
    const line = !n ? 'Start · add a photo' : gold ? `🥇 ${r.tier || 'Gold'} · ${GAL.BASE * galMult(r.min || 70)} 🪙 a vote` : parts.join(' · ');
    return { c, ph, n, adds, low: low.length, gold, need: adds + low.length, prog: ph.filter(p => p.s.total >= 70).length / 3, line }; }
  const scnOpen = c => galRank((S.galBest || {})[c]) >= 1 || S.scnHome === c;
  window.collBoard = function () { const L = GAL.PATH.map(info), SC = (window.__scn && window.__scn.SCN) || {}, NM = (window.__scn && window.__scn.NM) || {};
    const nx = L.filter(x => x.n && !x.gold).sort((a, b) => a.need - b.need)[0] || L.find(x => !x.n);
    const nxImg = nx && (nx.ph[nx.ph.length - 1] || {}).src;
    const head = nx ? `<button class="cb-nx" data-cb="${nx.c}">${nxImg ? `<img src="${nxImg}" alt="">` : `<span class="cb-nxi">${IC[nx.c] || '📷'}</span>`}<span><b>${nx.n ? `${esc(galNm(nx.c))} is closest to Gold` : `Start ${esc(galNm(nx.c))}`}</b><small>${nx.n ? `${nx.line}${NM[nx.c] ? ` · ${esc(NM[nx.c])} at Gold` : ''}` : 'Add your first photo'}</small></span><em>${nx.adds ? 'Add' : 'Improve'}</em></button>` : '';
    const tile = x => `<button class="cb-t ${x.gold ? 'gold' : x.n ? '' : 'new'}" data-cb="${x.c}">${SC[x.c] ? `<span class="cb-bg" style="background-image:url('${SC[x.c]}')"></span>` : ''}
      <span class="cb-hd"><b>${IC[x.c] || ''} ${esc(galNm(x.c))}</b>${x.gold ? '<i>🥇</i>' : ''}</span>
      <span class="cb-sl">${x.ph.map(p => `<span><img src="${p.src}" alt="">${p.card ? '<u>📸</u>' : ''}<i>${p.s.total}</i></span>`).join('')}${'<span class="e">+</span>'.repeat(x.adds)}</span>
      <span class="cb-ln">${x.line}</span><span class="cb-bar"><i style="width:${Math.round(x.prog * 100)}%"></i></span>${scnOpen(x.c) ? (x.gold ? '' : '<span class="cb-sc ok">Your scene</span>') : '<span class="cb-sc">🔒 Scene at Gold</span>'}</button>`;
    openSheet(`<div class="cb"><div class="cb-top"><h2>Your collections</h2><button class="pj-x" data-shclose aria-label="Close">✕</button></div><p class="cb-sub">Add photos to any collection · 3 at Gold finishes it</p>${head}<div class="cb-g">${L.map(tile).join('')}</div></div>`);
    document.querySelectorAll('#sheetBody [data-cb]').forEach(b => b.onclick = () => { const c = b.dataset.cb, x = info(c); closeSheet();
      setTimeout(() => { if (!x.n || (x.adds && b.classList.contains('cb-nx'))) { try { addCatPhoto(c); } catch (e) {} return; } S.galCat = c; save(); try { go('studio'); renderStudio(); } catch (e) {} }, 250); });
    S.mapSeen = 1; save(); };
  showMap = function () { const tap = window.event && /click|keydown|pointerup|touchend/.test(window.event.type); if (!tap) { S.mapSeen = 1; return; } window.collBoard(); };
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
html body #studio .a2-nx,html body #studio .al-nx{display:none!important}
.cb{padding:2px 2px 8px}.cb-top{display:flex;justify-content:space-between;align-items:center}.cb-top h2{margin:0;font:900 26px Fraunces,serif;color:#1F2A44}
.cb-sub{margin:2px 0 12px;font-weight:800;color:#5A4B3D;font-size:14px}
html body #sheetBody .cb-nx.cb-nx{display:flex;align-items:center;gap:10px;width:100%;border:0;text-align:left;cursor:pointer;background:linear-gradient(160deg,#24407A,#14254A)!important;color:#fff!important;border-radius:16px;padding:10px 12px;margin-bottom:12px;box-shadow:0 0 0 2px #E2BE6E!important;height:auto!important}
.cb-nx img{width:44px;height:56px;object-fit:cover;border-radius:8px;flex:none}.cb-nxi{width:44px;height:56px;display:grid;place-items:center;font-size:26px;flex:none}
.cb-nx>span{flex:1;min-width:0}html body .cb-nx b{display:block;font:900 16px Fraunces,serif;color:#fff}.cb-nx small{display:block;font-weight:700;color:#C9D6EE;font-size:12.5px}
html body .cb-nx em{flex:none;font-style:normal;color:#fff;background:#2D4E86;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.4);border-radius:10px;padding:8px 12px;font-weight:900;font-size:14px}
.cb-g{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.cb-t.cb-t{position:relative;display:flex;flex-direction:column;align-items:flex-start;border:0;text-align:left;cursor:pointer;border-radius:16px;overflow:hidden;padding:8px 8px 9px;background:#FFFCF4;box-shadow:0 0 0 1.5px #E2D5BE,0 6px 14px -8px rgba(0,0,0,.35)}
.cb-bg{position:absolute;inset:0;background-size:cover;background-position:center;opacity:.28}.cb-t.gold .cb-bg{opacity:.85}.cb-t.new .cb-bg{filter:grayscale(1) blur(2px);opacity:.18}
.cb-t>*:not(.cb-bg){position:relative}.cb-hd{display:flex;width:100%;justify-content:space-between;align-items:center}
.cb-hd b{font:900 15px Fraunces,serif;color:#1F2A44;background:rgba(255,252,244,.88);padding:1px 6px;border-radius:8px;white-space:nowrap}.cb-hd i{font-style:normal;font-size:20px}
.cb-sl{display:flex;gap:4px;margin:6px 0;width:100%}.cb-sl>span{position:relative;flex:1;height:58px;border-radius:8px;overflow:hidden;box-shadow:0 0 0 2px #fff}
.cb-sl img{width:100%;height:100%;object-fit:cover;display:block}.cb-sl i{position:absolute;right:2px;bottom:2px;font:900 10px 'Nunito Sans',sans-serif;font-style:normal;background:#1F2A44;color:#fff;border-radius:5px;padding:0 3px}
.cb-sl u{position:absolute;left:2px;top:2px;text-decoration:none;font-size:10px}.cb-t.gold .cb-sl>span{box-shadow:0 0 0 2px #E2B33C}
.cb-sl .e{display:grid;place-items:center;background:rgba(255,252,244,.85);color:#B08A3E;font-weight:900;font-size:20px;outline:1.5px dashed #C9AE7A;outline-offset:-4px;box-shadow:none}
.cb-ln{font-weight:900;font-size:12px;color:#2D4E86;background:rgba(255,252,244,.9);padding:1px 6px;border-radius:7px;white-space:nowrap}.cb-t.gold .cb-ln{color:#7A4E00}
.cb-bar{display:block;width:100%;height:5px;border-radius:9px;background:rgba(0,0,0,.12);margin-top:6px;overflow:hidden}.cb-bar i{display:block;height:100%;background:linear-gradient(90deg,#F3D27A,#E0A82E)}
.cb-sc{margin-top:5px;font-size:10.5px;font-weight:900;color:#fff;background:rgba(31,42,68,.78);border-radius:99px;padding:1px 7px;white-space:nowrap}.cb-sc.ok{background:#2E7D4F}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('collboard ok')
