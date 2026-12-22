# Skill preview (Dec 23, user on calls: "one jackpot page where you see the category versus the top versus yours… challenge… for $1", "we'd have to remove the champions page and move it to games", "move all of my photos to… redo that one"):
#  Jackpot Duels is now where your photos live. Every category shows today's top photo against yours, the pot and one button.
#  Your other photos in that category sit under it; tap one to put it in. The My photos tab leaves the Gallery.
# Usage: python3 build-skill/jpchamps.py in.html out.html   (preview: after pairsduel.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* jpchamps */' in s: sys.exit('jpchamps already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
i = s.index("  function jpSheet() { const D = read(), L = D.jp"); j = s.index("  try { const _pc = payCash;", i)
s = s[:i] + r'''  /* jpchamps */
  const TOPW = { pets: 'Top pet', travel: 'Top trip', selfie: 'Top family photo', fitness: 'Top garden', style: 'Top home', food: 'Top kitchen', night: 'Top nature shot' };
  const toImprove = p => { closeSheet(); S.cur = p.id; TU_GAL = false; save(); try { go('studio'); } catch (e) {} };
  function jpSheet(keep) { const L = lgS(), ks = CATS8.filter(k => k !== 'any'), all = (S.photos || []).filter(p => p.s && !p.card), used = new Set();
    S.jpPick = S.jpPick || {};
    const R = ks.map(k => { const mine = all.filter(p => p.cat === k).sort((a, b) => b.s.total - a.s.total); mine.forEach(p => used.add(p.id)); const free = mine.filter(p => !p.heldBy), H = lgHold(k), hold = H.h === 'you' && !!lgMine(k);
      const me = hold ? lgMine(k) : free.find(p => p.id === S.jpPick[k]) || free[0] || mine[0] || null, ok = !!me && !me.heldBy && me.s.total >= CFG.QUALIFY;
      const near = hold ? (lgRank(k).filter(r => !r.me)[0] || {}).h || 'maya' : H.h;
      return { k, mine, me, hold, near, img: lgPhoto(near, k), pot: L.jp[k] || 0, st: !me ? 3 : me.heldBy ? 2 : ok ? 0 : 1 }; }).sort((a, b) => a.st - b.st || b.pot - a.pot);
    const nmP = p => `<i class="jc-pn">${esc(alName(p))}</i>`;
    const card = x => { const m = x.me, crown = '<i class="jc-cr" aria-hidden="true">👑</i>', others = x.mine.filter(p => p !== m);
      const them = `<span class="jc-ph${x.hold ? '' : ' lead'}">${x.hold ? '' : crown}<img src="${x.img}" alt=""><b>${esc(rvName(x.near))}</b></span>`;
      const you = m ? `<button class="jc-ph you${x.hold ? ' lead' : ''}" data-jcimp="${m.id}" aria-label="Improve ${esc(alName(m))}">${x.hold ? crown : ''}<img src="${m.src}" alt=""><b>${nmP(m)}</b><em class="${m.s.total >= CFG.QUALIFY ? 'g' : ''}">${m.s.total}</em></button>` : `<button class="jc-ph you" data-jcadd="${x.k}" aria-label="Add a photo"><span class="jc-add">+</span><b>Your photo</b></button>`;
      const btn = x.st === 0 ? `<button class="jc-b jcc" data-jcgo="${x.k}">${x.hold ? 'Defend' : 'Challenge'} · $1</button>` : x.st === 1 ? `<button class="jc-b jcg" data-jcimp="${m.id}">Improve to ${CFG.QUALIFY}</button>` : x.st === 2 ? `<button class="jc-b jcf" data-jcback>${esc(rvName(m.heldBy))} has it. Get it back</button>` : `<button class="jc-b jcf" data-jcadd="${x.k}">Add a photo</button>`;
      const strip = m ? `<div class="jc-s">${others.map(p => `<button data-jcpick="${x.k}|${p.id}" class="${p.heldBy ? 'held' : ''}" aria-label="Use ${esc(alName(p))}"><img src="${p.src}" alt=""><em>${p.s.total}</em></button>`).join('')}<button class="add" data-jcadd="${x.k}" aria-label="Add another photo">+</button>${others.length ? '<small>Tap one to put it in</small>' : '<small>Add another</small>'}</div>` : '';
      return `<div class="jc" data-jck="${x.k}"><div class="jc-h"><b>${x.hold ? 'You’re in front' : TOPW[x.k]}</b><strong>$${Math.round(x.pot).toLocaleString()}</strong></div><div class="jc-v">${them}<i class="jc-vs">VS</i>${you}</div>${btn}${strip}</div>`; };
    const rest = all.filter(p => !used.has(p.id)), old = keep ? (document.getElementById('sheet') || {}).scrollTop : 0;
    const b = page('Jackpot Duels', `<p class="jc-sub">Your best photo against today’s best.</p><p class="jc-t"><span>⏱ Pays at midnight</span></p>${R.map(card).join('')}
      ${rest.length ? sec('Other photos') + `<div class="jc-s big">${rest.map(p => `<button data-jcimp="${p.id}"><img src="${p.src}" alt=""><em>${p.s.total}</em></button>`).join('')}</div>` : ''}
      <button class="gx-rl" data-rules>How stars work</button><p class="gx-rt" hidden>Each Jackpot Duel is your photo against the ribbon holder’s, and voters pick the better one. Every $1 you win earns 1 ⭐. At midnight each category’s jackpot is split between the stars won that day.</p>`);
    if (keep) document.getElementById('sheet').scrollTop = old;
    const on = (q, f) => b.querySelectorAll(q).forEach(e => e.onclick = ev => { ev.stopPropagation(); f(e); });
    on('[data-rules]', () => { const t = b.querySelector('.gx-rt'); t.hidden = !t.hidden; });
    on('[data-jcgo]', e => { const k = e.dataset.jcgo, r = R.find(x => x.k === k); S.jpPick[k] = r.me.id; LG_FEE = 1; S.lgStake = 1; save(); goCash(); closeSheet(); setTimeout(() => lgCat(k), 260); });
    on('[data-jcimp]', e => { const q = S.photos.find(x => x.id === e.dataset.jcimp); if (q) { if (q.heldBy) { closeSheet(); window.__rvOpen('rivals'); } else toImprove(q); } });
    on('[data-jcadd]', e => { closeSheet(); setTimeout(() => addCatPhoto(e.dataset.jcadd), 260); });
    on('[data-jcback]', () => { closeSheet(); window.__rvOpen('rivals'); });
    on('[data-jcpick]', e => { const [k, id] = e.dataset.jcpick.split('|'), q = S.photos.find(x => x.id === id); if (q && q.heldBy) { closeSheet(); window.__rvOpen('rivals'); return; } S.jpPick[k] = id; save(); jpSheet(1); }); }
''' + s[j:]
# My photos leaves the Gallery; anything that led there opens Jackpot Duels
R("[['photos', 'Missions'], ['mine', 'My photos']]", "[['photos', 'Missions']]")
R("window.__rvTab = t => { if (t) RV.tab = t; return RV.tab; };", "window.__rvTab = t => { if (t === 'mine') { t = 'photos'; setTimeout(() => { try { window.__gxJps(); } catch (e) {} }, 320); } if (t) RV.tab = t; return RV.tab; };")
R("if (nm) nm = 'My photos'; const t = `‹ ${nm || 'Gallery'}`;", "if (nm) nm = 'My photos'; const t = `‹ ${nm ? 'Jackpot Duels' : 'Gallery'}`;")
css = '''<style>/* jpchamps */
#segStudio .enh-dot{display:none!important}
.jc-sub{font:800 16px/1.3 "Nunito Sans",sans-serif!important;color:#14213D!important;text-align:center;margin:4px 0 8px!important}.jc-t{text-align:center;margin:0!important}.jc-t span{display:inline-block;padding:4px 14px;border-radius:99px;background:#E0263B;color:#fff;font:900 14px/1.3 "Nunito Sans",sans-serif}
.jc{margin:14px 0 0;padding:12px 16px 14px;border-radius:22px;background:radial-gradient(120% 90% at 50% 20%,#3F7BE8,#1D479F);border:3px solid #F2BE3F;box-shadow:0 6px 14px rgba(20,40,100,.25)}
.jc-h{display:flex;justify-content:space-between;align-items:center;gap:8px}html body #sheetBody .jc-h b{font:900 21px/1.15 Fraunces,serif!important;color:#fff!important;text-align:left}html body #sheetBody .jc-h strong{font:900 29px/1 Fraunces,serif!important;color:#FFD54A!important;text-shadow:0 2px 0 #B87A0E}
.jc-v{display:flex;justify-content:center;gap:26px;margin:26px 0 16px;position:relative}
html body #sheetBody .jc-ph{position:relative;display:block;width:132px;padding:6px 6px 4px!important;background:#fff!important;border:0;border-radius:6px;box-shadow:0 6px 12px rgba(0,0,0,.3)!important;transform:rotate(-4deg);text-align:center}html body #sheetBody .jc-ph.you{transform:rotate(4deg)}html body #sheetBody .jc-ph.lead{box-shadow:0 0 0 3px #FFC93C,0 6px 12px rgba(0,0,0,.3)!important}
.jc-ph img,.jc-add{width:120px!important;height:124px!important;object-fit:cover;border-radius:3px;display:block}.jc-add{display:grid!important;place-items:center;background:#E8F0FF;color:#2D5FD0;font:900 54px/1 Fraunces,serif}
html body #sheetBody .jc-ph b{display:block;font:900 15px/1.55 Fraunces,serif!important;color:#14213D!important;white-space:nowrap;overflow:hidden}.jc-pn{font-style:italic;color:#8E2530}
.jc-cr{position:absolute;left:50%;top:-21px;transform:translateX(-50%);font-size:26px;line-height:1;font-style:normal;z-index:3}
.jc-ph em{position:absolute;right:-9px;top:-9px;width:35px;height:35px;border-radius:50%;background:#CBD5E4;box-shadow:0 0 0 2px #fff,0 2px 5px rgba(0,0,0,.3);font:900 15px/35px Fraunces,serif;font-style:normal;color:#14213D}.jc-ph em.g{background:#FFC93C}
.jc-vs{position:absolute;left:50%;top:48px;transform:translateX(-50%) rotate(-7deg);width:48px;height:48px;border-radius:50%;background:#F0604D;color:#fff;font:900 18px/48px Fraunces,serif;font-style:normal;text-align:center;z-index:4;box-shadow:0 0 0 3px #fff}
html body #sheetBody .jc-b{display:block;width:100%;height:54px;border:0;border-radius:99px;font:900 20px/1 Fraunces,serif!important;color:#fff!important;text-shadow:0 2px 0 rgba(0,0,0,.2)}
html body #sheetBody .jc-b.jcc{background:linear-gradient(#3FBF6E,#1E9A4C 55%,#15803D)!important;box-shadow:inset 0 2px 0 rgba(255,255,255,.4),0 4px 0 #0E5A2A!important}html body #sheetBody .jc-b.jcg{background:linear-gradient(#FFE780,#FFC93C 55%,#F2A818)!important;color:#1A2A5A!important;text-shadow:none;box-shadow:inset 0 2px 0 rgba(255,255,255,.6),0 4px 0 #B8780B!important}html body #sheetBody .jc-b.jcf{background:linear-gradient(#6A9DFF,#2a5fdc)!important;box-shadow:inset 0 2px 0 rgba(255,255,255,.4),0 4px 0 #123289!important}
.jc-s{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:14px}.jc-s button{position:relative;width:46px;height:46px;padding:0;border-radius:9px;border:2px solid #fff;background:#fff}.jc-s button img{width:42px!important;height:42px!important;object-fit:cover;border-radius:7px;display:block}.jc-s button em{position:absolute;right:-6px;bottom:-6px;min-width:22px;height:20px;border-radius:99px;background:#fff;color:#14213D;font:900 12px/20px "Nunito Sans",sans-serif;font-style:normal;text-align:center;box-shadow:0 1px 3px rgba(0,0,0,.35)}.jc-s button.held img{filter:grayscale(1);opacity:.6}html body #sheetBody .jc-s button.add{background:rgba(255,255,255,.16)!important;border:2px dashed rgba(255,255,255,.8);color:#fff!important;font:900 26px/1 Fraunces,serif}html body #sheetBody .jc-s small{font:800 14.5px/1.2 "Nunito Sans",sans-serif!important;color:#fff!important}
.jc-s.big button{width:76px;height:76px;box-shadow:0 2px 6px rgba(0,0,0,.2)}.jc-s.big button img{width:72px!important;height:72px!important}
</style>'''
k = s.rindex('</body>'); s = s[:k] + css + s[k:]
open(p, 'w', encoding='utf-8').write(s)
