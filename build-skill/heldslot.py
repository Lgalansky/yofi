# Skill preview: a captured photo stays in its gallery slot until you win it back (user request).
#  Was: the slot looked like any empty sleeve ("+ Add a pet photo"), with a banner above the collection.
#  Now: the first empty slot in that photo's collection shows the photo, greyed, with a red "Captured" ribbon,
#  "Milo · @leo_snaps has it" and a green "Win it back · $1" button (the existing $1 Photo Duel vs the player who
#  has it). Tapping anywhere on the slot opens the same duel. With no other photo to duel with, the button is a navy
#  "Add a pet photo to win it back" that opens adding a photo in that category. The banner above is removed (the slot says it).
# Usage: python3 build-skill/heldslot.py in.html out.html  (run after dupseed.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
JS = r'''
// ---- a captured photo keeps its slot, with "Win it back" ----
(() => { const paint = () => { const st = document.querySelector('#studio'); if (!st || !S || !S.photos) return;
    const held = S.photos.filter(p => p.heldBy && p.s);
    st.querySelectorAll('.a2-sl.hs-held').forEach(b => { const hp = held.find(p => p.id === b.dataset.hs), can = hp && S.photos.some(x => x.s && !x.heldBy && x.id !== hp.id); if (hp && b.querySelector('.hs-add') && can) { b.classList.remove('hs-held'); b.innerHTML = b.dataset.hsWas; b.classList.add('empty'); b.setAttribute('data-gadd', hp.cat); delete b.dataset.hs; return; } if (!hp) { b.classList.remove('hs-held'); delete b.dataset.hs; b.innerHTML = b.dataset.hsWas || b.innerHTML; b.classList.add('empty'); } });
    if (!held.length) return; const ban = st.querySelector('.stl-ban'); if (ban) ban.remove();
    held.forEach(p => { if (st.querySelector(`.a2-sl.hs-held[data-hs="${p.id}"]`)) return;
      const slot = [...st.querySelectorAll(`.a2-sl.empty[data-gadd="${p.cat}"]:not(.hs-held)`)][0]; if (!slot) return;
      const who = typeof rvName === 'function' ? rvName(p.heldBy) : '@' + p.heldBy;
      slot.dataset.hsWas = slot.innerHTML; slot.dataset.hs = p.id; slot.classList.add('hs-held'); slot.classList.remove('empty'); slot.removeAttribute('data-gadd');
      const can = S.photos.some(x => x.s && !x.heldBy && x.id !== p.id), cn = (typeof galNm === 'function' ? galNm(p.cat) : 'photo').toLowerCase().replace(/s$/, '');
      slot.innerHTML = `<span class="a2-box hs-box"><img src="${p.src}" alt=""><i class="hs-rib">Captured</i></span><span class="a2-cap hs-cap"><span class="a2-l1"><b>${esc(alName(p))}</b></span><span class="a2-l2">${esc(who)} has it</span></span>${can ? `<span class="hs-go">Win it back · $1</span>` : `<span class="hs-go hs-add">Add a ${esc(cn)} photo to win it back</span>`}`;
      slot.onclick = e => { e.preventDefault(); e.stopPropagation(); if (can) window.__hsBack(p.id); else { try { addCatPhoto(p.cat); } catch (err) {} } }; }); };
  window.__hsBack = id => { try { stealSheet({ back: id }); } catch (err) { console.log('hsBack', err && err.message); } };
  setInterval(() => { try { paint(); } catch (e) {} }, 500); })();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
s = s.replace(a, JS + a)
CSS = r'''
html body .a2-sl.hs-held{cursor:pointer}
html body .a2-sl.hs-held .hs-box{position:relative;display:block;overflow:hidden;border-radius:12px;padding:0!important;background:#2D2521}
html body .a2-sl.hs-held .hs-box img{display:block;width:100%;height:100%;object-fit:cover;filter:grayscale(.85) brightness(.75)}
html body .a2-sl.hs-held .hs-rib{position:absolute;left:-30px;top:14px;width:120px;transform:rotate(-35deg);text-align:center;padding:3px 0;background:#8E2530;color:#fff;font:900 .66rem 'Nunito Sans',sans-serif;font-style:normal;letter-spacing:.06em;text-transform:uppercase;box-shadow:0 2px 6px rgba(0,0,0,.35)}
html body .a2-sl.hs-held .hs-cap{display:block!important;margin-top:6px;text-align:center}
html body .a2-sl.hs-held .hs-cap .a2-l1,html body .a2-sl.hs-held .hs-cap .a2-l2{display:block!important}
html body .a2-sl.hs-held .hs-cap .a2-l1 b{color:#8E2530;font-style:italic}
html body .a2-sl.hs-held .hs-go{display:block;margin-top:6px;padding:7px 0;border-radius:10px;background:#2E6B42;color:#EBF9F3;font:900 .82rem 'Nunito Sans',sans-serif;text-align:center;white-space:nowrap;box-shadow:0 6px 14px -8px rgba(46,107,66,.8);animation:hsPulse 1.8s ease-in-out infinite}
@keyframes hsPulse{50%{transform:scale(1.04)}}
html body .a2-sl.hs-held .hs-go.hs-add{background:#2D4E86;color:#fff;white-space:normal;line-height:1.2;padding:7px 6px;animation:none;box-shadow:0 6px 14px -8px rgba(45,78,134,.7)}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('heldslot ok')
