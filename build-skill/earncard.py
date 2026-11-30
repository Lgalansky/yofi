# Skill preview: the top-of-Vote card becomes the earnings card (user-approved mock-up, 6 states).
#  One card above the vote, same height in every state, with a fan of the photos earning for you: your photos
#  (🛡 when shielded), captured photos (red corner), and a photo of yours that was captured (greyed, WIN BACK).
#  States, most important first:
#   5 captured  (rose)  "Milo was captured · @leo_snaps has it"            green "Win back · $1" (or navy "Add" with no
#                                                                           other photo to duel with)
#   1 earning   (gold)  "4 photos earning · 10 🪙 every vote"               gold "Collect +37 🪙"
#   3 improve   (blue)  "Milo can reach Diamond · Then 8 🪙 a vote", ⬆ on Milo   gold "Improve"
#   4 add       (rose)  "Add 2 more Pets photos · Each photo earns on votes", + slots in the fan   navy "Add"
#   6 quiet     (cream) "4 photos earning · All collected · next coins soon", no button
#   2 picked: when coins come in, the photo that earned hops forward with a gold ring and a "+2 🪙" badge, and the
#     Collect number ticks up. No pop-up over the bar; the card never changes height.
#  The old card (#vgGoal) is kept hidden and still decides Improve / Add and runs their actions.
# Usage: python3 build-skill/earncard.py in.html out.html  (run after livenow.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
JS = r'''
// ---- earnings card on Vote ----
(() => { let SIG = '', LASTJ = null, HOPT = 0, EL = null;
  const rate = p => GAL.BASE * galMult(p.s.total);
  const C = () => '<span class="ea-coin">🪙</span>';
  function state() { const ph = (S.photos || []).filter(p => p.s);
    const earners = ph.filter(p => !p.heldBy).sort((a, b) => (!!a.card - !!b.card) || (b.s.total - a.s.total)), held = ph.find(p => p.heldBy);
    const per = earners.reduce((a, p) => a + rate(p), 0), jar = Math.floor(S.vgJar || 0), n = earners.length;
    const fan = earners.slice(0, held ? 3 : 4).map(p => ({ p, sh: !!p.shield, cap: !!p.card }));
    const word = `${n} photo${n === 1 ? '' : 's'} earning`, nm = p => `<u>${esc(alName(p)).replace(/-/g, '\u2011')}</u>`;
    if (held) { const can = earners.length > 0, cn = (galNm(held.cat) || 'photo').toLowerCase().replace(/s$/, '');
      return { k: 'cap', cls: 'rose', fan: fan.concat([{ p: held, held: 1 }]), t: `${nm(held)} captured`, s: `by ${esc(rvName(held.heldBy))}`,
        go: can ? 'Win back<small>$1</small>' : 'Add', gc: can ? 'green' : 'navy', act: () => { if (can) { try { window.__hsBack ? window.__hsBack(held.id) : stealSheet({ back: held.id }); } catch (e) {} } else { try { addCatPhoto(held.cat); } catch (e) {} } } }; }
    if (jar > 0 && n) return { k: 'earn', cls: '', fan, t: word, s: `<em>${per} ${C()}</em> every vote`, go: `Collect<small>+${jar} ${C()}</small>`, gc: '', act: () => { try { jarCollect(); } catch (e) {} } };
    let g = null; try { g = vgGoal(); } catch (e) {}
    const old = () => { const v = document.getElementById('vgGoal'); if (v) v.click(); };
    if (g && g.p && (g.ready || /can reach|can score|Get .+ to \d|Improve/.test(g.t || ''))) { const m = String(g.s || '').match(/(\d+)\s*coins a vote/);
      const up = fan.find(x => x.p === g.p) || null; const f2 = up ? fan.map(x => x === up ? { ...x, up: 1 } : x) : [{ p: g.p, up: 1 }].concat(fan.filter(x => x.p !== g.p)).slice(0, 4);
      return { k: 'imp', cls: 'blue', fan: f2, t: `${nm(g.p)} can reach ${esc((String(g.t).match(/reach (\w+)/) || [])[1] || 'the next level')}`, s: m ? `Then <em>${m[1]} ${C()}</em> a vote` : esc(g.s || ''), go: 'Improve', gc: '', act: old }; }
    if (g && /^Add|^Start/.test(g.t || '')) { const r = g.p ? galRoom(g.p.cat) : null, empty = r ? Math.max(0, 3 - r.ph.length) : 2;
      return { k: 'add', cls: 'rose', fan: fan.slice(0, 4 - Math.min(2, empty)).concat([...Array(Math.min(2, empty))].map(() => ({ add: 1 }))), t: esc(g.t), s: 'Each photo earns on votes', go: 'Add', gc: 'navy', act: old }; }
    if (!n) return null;
    return { k: 'quiet', cls: 'plain', fan, t: word, s: 'All collected · next coins soon', go: '', gc: '', act: null }; }
  function paint() { const j = document.getElementById('judge'); if (!j || !S || !S.user) return; const st = state();
    let el = document.getElementById('eaCard') || EL; if (!st) { if (el && el.isConnected) el.remove(); return; }
    const sig = JSON.stringify([st.k, st.t, st.s, st.go, st.fan.map(x => [x.p ? x.p.id : '+', x.sh, x.cap, x.held, x.up])]);
    if (!el) { el = document.createElement('button'); el.id = 'eaCard'; el.className = 'ea'; SIG = ''; } EL = el;
    const anchor = j.querySelector('#vgGoal') || j.querySelector('#qsChip') || j.querySelector('.tot-h'); if (anchor && el.nextElementSibling !== anchor) anchor.before(el);
    el.onclick = () => { if (st.act) st.act(); };
    const j0 = Math.floor(S.vgJar || 0);
    if (sig !== SIG) { SIG = sig; el.className = 'ea ' + st.cls;
      el.innerHTML = `<span class="ea-fan">${st.fan.map((x, i) => x.add ? `<span class="f${i + 1} add">+</span>` : `<span class="f${i + 1} ${x.cap ? 'cap' : ''} ${x.held ? 'held' : ''} ${x.up ? 'up' : ''}" data-ei="${x.p.id}"><img src="${x.p.src}" alt="">${x.sh ? '<i class="ea-sh">🛡</i>' : ''}${x.held ? '<i>WIN BACK</i>' : ''}${x.up ? '<i>⬆</i>' : ''}</span>`).join('')}</span>
        <span class="ea-tx"><b>${st.t}</b><small>${st.s}</small></span>${st.go ? `<span class="ea-go ${st.gc}">${st.go}</span>` : ''}`; }
    // picked: coins came in, so the photo that earned hops with +N
    if (LASTJ != null && j0 > LASTJ && j0 - LASTJ <= 12 && st.k === 'earn') { const d = j0 - LASTJ, cs = [...el.querySelectorAll('.ea-fan span[data-ei]:not(.held)')]; const c = cs[Math.floor(Math.random() * cs.length)];
      if (c) { el.querySelectorAll('.hop').forEach(x => { x.classList.remove('hop'); const bb = x.querySelector('b.ea-plus'); if (bb) bb.remove(); }); c.classList.add('hop'); c.insertAdjacentHTML('beforeend', `<b class="ea-plus">+${d} ${C()}</b>`);
        clearTimeout(HOPT); HOPT = setTimeout(() => { c.classList.remove('hop'); const bb = c.querySelector('b.ea-plus'); if (bb) bb.remove(); }, 1800); } }
    LASTJ = j0; }
  setInterval(() => { try { paint(); } catch (e) { window.__eaErr = e && e.message; } }, 400); setTimeout(() => { try { paint(); } catch (e) {} }, 50);
  // the vote screen is redrawn after every vote: put the card back in the same moment, so the photos never jump
  const watch = () => { const j = document.getElementById('judge'); if (!j || j.dataset.eaW) return; j.dataset.eaW = 1;
    new MutationObserver(() => { if (!document.getElementById('eaCard')) { try { paint(); } catch (e) {} } }).observe(j, { childList: true }); };
  watch(); setInterval(watch, 1000); })();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
s = s.replace(a, JS + a)
CSS = r'''
html body #judge #vgGoal{display:none!important}
html body #eaCard.ea{box-sizing:border-box;display:flex;align-items:center;gap:12px;width:calc(100% - 12px);margin:10px 6px 6px;padding:10px 12px;border:0;border-radius:20px;text-align:left;cursor:pointer;font:inherit;
  background:linear-gradient(180deg,#FFF8E3,#FBE7B5);box-shadow:inset 0 0 0 2px #E2BE6E,0 8px 18px -12px rgba(60,40,10,.5)}
html body #eaCard.ea.blue{background:linear-gradient(180deg,#F1F5FC,#DCE6F6);box-shadow:inset 0 0 0 2px #9FB6DD,0 8px 18px -12px rgba(30,40,80,.4)}
html body #eaCard.ea.rose{background:linear-gradient(180deg,#FFF3F4,#F9DADD);box-shadow:inset 0 0 0 2px #E2A3AA,0 8px 18px -12px rgba(80,20,30,.4)}
html body #eaCard.ea.plain{background:#FFFDF6}
#eaCard .ea-fan{position:relative;width:104px;height:72px;flex:none}
#eaCard .ea-fan>span{position:absolute;bottom:0;width:46px;height:60px;border-radius:10px;box-shadow:0 0 0 2.5px #fff,0 4px 10px -4px rgba(0,0,0,.45);transition:transform .35s cubic-bezier(.3,1.6,.5,1),box-shadow .3s}
#eaCard .ea-fan>span img{width:100%;height:100%;object-fit:cover;display:block;border-radius:10px}
#eaCard .ea-fan .f1{left:0;transform:rotate(-12deg);z-index:1}#eaCard .ea-fan .f2{left:19px;transform:rotate(-4deg);z-index:2}#eaCard .ea-fan .f3{left:38px;transform:rotate(4deg);z-index:3}#eaCard .ea-fan .f4{left:57px;transform:rotate(12deg);z-index:4}
#eaCard .ea-fan .cap::after{content:"";position:absolute;right:0;top:0;border-style:solid;border-width:0 16px 16px 0;border-color:transparent #8E2530 transparent transparent;border-top-right-radius:9px}
#eaCard .ea-fan .held img{filter:grayscale(1) brightness(.7)}
#eaCard .ea-fan .held>i{position:absolute;inset:auto 0 0 0;padding:2px 0;border-radius:0 0 10px 10px;background:#2E6B42;color:#fff;font:900 .5rem 'Nunito Sans',sans-serif;font-style:normal;text-align:center}
#eaCard .ea-fan .ea-sh{position:absolute;left:2px;top:2px;font-size:.8rem;font-style:normal}
#eaCard .ea-fan .add{background:rgba(255,253,249,.8);border:2px dashed #C9A45E;box-shadow:none;display:grid;place-items:center;font:700 1.6rem 'Nunito Sans',sans-serif;color:#B8862E;box-sizing:border-box}
#eaCard .ea-fan .f2.add{left:30px}#eaCard .ea-fan .f3.add{left:62px}
#eaCard .ea-fan .up>i:last-child{position:absolute;right:-8px;top:-10px;z-index:9;width:22px;height:22px;border-radius:50%;background:#2D4E86;color:#fff;font:900 .8rem 'Nunito Sans',sans-serif;font-style:normal;display:grid;place-items:center;box-shadow:0 0 0 2px #fff}
#eaCard .ea-fan .hop{transform:translateY(-4px) rotate(2deg) scale(1.12)!important;z-index:9;box-shadow:0 0 0 3px #E0A82E,0 8px 16px -6px rgba(0,0,0,.5)}
#eaCard .ea-plus{position:absolute;left:50%;bottom:-8px;transform:translateX(-50%);white-space:nowrap;padding:1px 7px;border-radius:99px;background:linear-gradient(#FFF3C4,#F3D27A);box-shadow:0 0 0 1.5px #D9A21E,0 2px 6px rgba(0,0,0,.3);font:900 .78rem Fraunces,serif;color:#3A2600;animation:tuPop .4s cubic-bezier(.3,1.8,.5,1) both}
#eaCard .ea-plus svg,#eaCard .ea-ci{width:1em;height:1em;vertical-align:-.15em}
#eaCard .ea-tx{flex:1;min-width:0}
#eaCard .ea-tx b{display:block;font:800 1.1rem/1.1 Fraunces,serif;color:#1F2A44}
#eaCard .ea-tx b u{text-decoration:none;font-style:italic;color:#8E2530}
#eaCard .ea-coin{font-size:1.05em;line-height:1;vertical-align:-.05em}
html body #eaCard.ea{height:102px;min-height:102px;max-height:102px;overflow:visible}
html body #judge .tot-h{min-height:68px;box-sizing:border-box}
#eaCard .ea-tx small{display:block;margin-top:3px;font:700 .8rem 'Nunito Sans',sans-serif;color:#6B5B4B}
#eaCard .ea-tx em{font-style:normal;color:#8A6410;font-weight:900}
#eaCard .ea-go{flex:none;display:flex;flex-direction:column;align-items:center;padding:9px 14px;border-radius:14px;background:linear-gradient(#FFE58A,#E0A82E);color:#3A2600;font:900 .95rem 'Nunito Sans',sans-serif;box-shadow:0 6px 14px -8px rgba(0,0,0,.5)}
#eaCard .ea-go small{font:900 .72rem 'Nunito Sans',sans-serif}
#eaCard .ea-go.navy{background:#2D4E86;color:#fff}#eaCard .ea-go.green{background:#2E6B42;color:#fff}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('earncard ok')
