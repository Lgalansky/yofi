# Skill preview (Dec 17, user mock-up): "Raid wins" shelf at the top of the Gallery map (was "Won photos").
#  - Header: gold trophy over a blue ribbon with a cream plaque "Raid wins"; line "Earn 5 coins per vote until
#    each photo goes back." (the rate shown when all won photos pay the same, else "Earn coins on every vote …").
#  - Cards scroll sideways (snap): trophy badge, the photo, a live hh:mm:ss countdown pill (turns purple with a
#    ringing clock in the last 15 minutes), a time-left bar (teal, gold when nearly out), "From @sophie" and a coin
#    stack with "35 earned" (coins that photo has earned you); a "+5" pops beside it when it earns while you look.
#  - Footer: "Swipe for more" with a hand and "1–2 of 6" that follows the scroll; a › button on the edge scrolls on.
#    Footer and › only show with 3+ wins.
# Usage: python3 build-skill/raidwins.py in.html out.html   (preview: after votecoins.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* raidwins */' in s: sys.exit('raidwins already applied')
i = s.find('function wonShelf() {'); j = s.find('  function bindMap(g, st)', i); assert i > 0 and j > i and s.count('function wonShelf() {') == 1
NEW = r'''function wonShelf() { /* raidwins */ const w = (S.photos || []).filter(p => p.s && p.card && !p.heldBy && (p.card.until || 0) > Date.now()).sort((a, b) => (a.card.until || 0) - (b.card.until || 0)); if (!w.length) return '';
    const rates = [...new Set(w.map(p => PER(p.s.total)))], line = rates.length === 1 ? `Earn ${rates[0]} coins per vote until each photo goes back.` : 'Earn coins on every vote until each photo goes back.';
    const stack = '<svg class="rw-st" viewBox="0 0 44 34" aria-hidden="true"><defs><linearGradient id="rwg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE27A"/><stop offset="1" stop-color="#E0A82E"/></linearGradient></defs>' + [[4, 22], [4, 16], [4, 10], [20, 24], [20, 18], [12, 4]].map(([x, y]) => `<ellipse cx="${x + 10}" cy="${y + 6}" rx="10" ry="4" fill="#B8780B"/><ellipse cx="${x + 10}" cy="${y + 4}" rx="10" ry="4" fill="url(#rwg)" stroke="#C98A12" stroke-width="1"/>`).join('') + '</svg>';
    return `<div class="gm-won rw"><div class="rw-hd"><span class="rw-cup" aria-hidden="true">🏆</span><i class="rw-sp a">✦</i><i class="rw-sp b">✦</i><div class="rw-rib"><b>Raid wins</b></div></div>
      <p class="rw-ln">${line}</p>
      <div class="rw-wrap"><div class="gm-wl rw-l">${w.map(p => { const earned = p.gl || 0;
        return `<div class="gm-wt rw-c${GM.flash === p.id ? ' gm-new' : ''}" data-won="${p.id}"><span class="gm-wi rw-ph"><img src="${p.src}" alt=""><i class="rw-tb">🏆</i>
          <span class="rw-tm" data-rwt="${p.card.until || 0}" data-rws="${p.at || 0}"><span class="rw-clk">⏰</span><span class="rw-tt">--:--:--</span></span></span>
          <span class="rw-bar"><span class="rw-bf" data-rwb style="width:0%"></span></span>
          <span class="rw-fr">From <b>@${esc(p.card.from || 'a player')}</b></span>
          <span class="rw-er">${stack}<b data-rwe="${p.id}">${earned.toLocaleString()} earned</b></span></div>`; }).join('')}</div>
        ${w.length > 2 ? '<button class="rw-nx" data-rwnx aria-label="More raid wins">›</button>' : ''}</div>
      ${w.length > 2 ? `<div class="rw-ft"><span class="rw-sw"><i aria-hidden="true">👆</i>Swipe for more</span><span class="rw-ct" data-rwct>1–2 of ${w.length}</span></div>` : ''}</div>`; }
'''
s = s[:i] + NEW + s[j:]
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
JS = r'''
/* raidwins: live countdowns, earned totals, swipe counter */
(() => { const seen = {};
  const f2 = n => String(n).padStart(2, '0');
  setInterval(() => { try { document.querySelectorAll('.rw [data-rwt]').forEach(e => { const end = +e.dataset.rwt, st = +e.dataset.rws || end - 4 * 36e5, ms = Math.max(0, end - Date.now());
        const t = `${f2(Math.floor(ms / 36e5))}:${f2(Math.floor(ms % 36e5 / 6e4))}:${f2(Math.floor(ms % 6e4 / 1e3))}`, b = e.querySelector('.rw-tt'); if (b.textContent !== t) b.textContent = t;
        e.classList.toggle('low', ms < 15 * 6e4); const c = e.closest('.rw-c'), bar = c && c.querySelector('[data-rwb]'); if (bar) { const k = Math.max(0, Math.min(1, ms / Math.max(1, end - st))); bar.style.width = (k * 100).toFixed(1) + '%'; bar.classList.toggle('low', k < .15); } });
      document.querySelectorAll('.rw [data-rwe]').forEach(e => { const p = (S.photos || []).find(x => x.id === e.dataset.rwe); if (!p) return; const v = p.gl || 0, was = seen[p.id];
        if (was != null && v > was) { e.textContent = `${v.toLocaleString()} earned`; const pop = document.createElement('i'); pop.className = 'rw-plus'; pop.textContent = `+${v - was}`; e.parentNode.appendChild(pop); setTimeout(() => pop.remove(), 1600); }
        seen[p.id] = v; });
      document.querySelectorAll('.rw .rw-l').forEach(l => { if (l.dataset.rwbound) return; l.dataset.rwbound = 1; const upd = () => { const cs = [...l.children], n = cs.length, ct = l.closest('.rw').querySelector('[data-rwct]'); if (!ct || !n) return; const w = cs[0].offsetWidth + 12, a = Math.min(n - 1, Math.round(l.scrollLeft / w)) + 1, b = Math.min(n, a + Math.max(1, Math.floor((l.clientWidth + 12) / w)) - 1); ct.textContent = `${a}–${b} of ${n}`; const nx = l.closest('.rw').querySelector('[data-rwnx]'); if (nx) nx.hidden = l.scrollLeft + l.clientWidth >= l.scrollWidth - 4; }; l.addEventListener('scroll', upd, { passive: true }); upd(); }); } catch (err) {} }, 500);
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-rwnx]'); if (!b) return; const l = b.closest('.rw').querySelector('.rw-l'), c = l.children[0]; if (l && c) l.scrollBy({ left: c.offsetWidth + 12, behavior: 'smooth' }); });
  // test hook: n won photos from rivals (prototype)
  window.__rwTest = (n = 3) => { const R = ['sophie', 'james', 'maya', 'david', 'zoe']; for (let i = 0; i < n; i++) { const x = SEED[(i * 3 + 1) % SEED.length], at = Date.now() - (i * 50 + 10) * 6e4; S.photos.push({ id: uid(), src: x.src, orig: x.src, cat: 'pets', nm: x.title || 'Won photo', nmAsk: 1, enh: 0, at, gl: [35, 80, 45, 10, 0][i % 5], card: { from: R[i % R.length], until: i === 1 ? Date.now() + 8.4 * 6e4 : at + 4 * 36e5 }, s: { light: 64, comp: 64, colour: 64, tech: 64, total: 64 } }); } save(); };
})();
'''
s = s.replace(a, JS + a)
CSS = r"""<style>/* raidwins */
html body .gm-won.rw{position:relative;margin:34px 0 18px;padding:44px 12px 12px;border-radius:24px;background:linear-gradient(#FFF8E6,#FFF1D2);box-shadow:inset 0 0 0 3px #F2C94C,0 5px 0 #C89A3A;text-align:center}
html body .rw .rw-hd{position:absolute;left:0;right:0;top:-38px;display:flex;flex-direction:column;align-items:center;pointer-events:none}
html body .rw .rw-cup{font-size:2.6rem;line-height:1;filter:drop-shadow(0 4px 4px rgba(150,90,0,.35));z-index:2}
html body .rw .rw-sp{position:absolute;top:6px;font-style:normal;color:#F5C232;font-size:1.3rem;text-shadow:0 0 8px rgba(255,220,90,.9)}html body .rw .rw-sp.a{left:24%}html body .rw .rw-sp.b{right:24%}
html body .rw .rw-rib{isolation:isolate;position:relative;margin-top:-10px;padding:6px 26px 7px;border-radius:14px;background:linear-gradient(#FFF6D8,#F7D981);box-shadow:inset 0 0 0 2px #E0A82E,0 3px 0 #B8832A}
html body .rw .rw-rib::before,html body .rw .rw-rib::after{content:"";position:absolute;top:8px;width:56px;height:26px;background:linear-gradient(#4A86EE,#2346A8);z-index:-1;clip-path:polygon(0 0,100% 0,100% 100%,0 100%,22% 50%)}
html body .rw .rw-rib::before{left:-44px}html body .rw .rw-rib::after{right:-44px;transform:scaleX(-1)}
html body .rw .rw-rib b{font:900 1.5rem/1 Fraunces,serif;color:#14213D}
html body .rw .rw-ln{margin:4px 0 10px;font:800 .86rem/1.3 'Nunito Sans',sans-serif;color:#2D4E86}
html body .rw .rw-wrap{position:relative}
html body .rw .rw-l{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:2px 2px 8px;scrollbar-width:none}
html body .rw .rw-l::-webkit-scrollbar{display:none}
html body .rw .rw-c{flex:0 0 46%;min-width:0;scroll-snap-align:start;display:flex;flex-direction:column;gap:6px;padding:8px 8px 10px;border-radius:18px;background:#FFFCF4;box-shadow:inset 0 0 0 2px #F1E0B4,0 4px 0 #E6C987;text-align:left}
html body .rw .rw-ph{position:relative;display:block;width:100%;aspect-ratio:1.2;border-radius:12px;overflow:visible}
html body .rw .rw-ph img{width:100%;height:100%;object-fit:cover;border-radius:12px;display:block}
html body .rw .rw-tb{position:absolute;left:-6px;top:-6px;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-size:.95rem;background:radial-gradient(circle at 35% 30%,#FFF1B0,#F2C14E);box-shadow:0 0 0 2px #fff,0 2px 4px rgba(0,0,0,.2)}
html body .rw .gm-wi .rw-tm{position:absolute;left:50%;bottom:-10px;transform:translateX(-50%);display:flex;align-items:center;gap:4px;padding:3px 10px;border-radius:99px;background:linear-gradient(#2D4E86,#1E3A6B);box-shadow:0 0 0 2px #fff;color:#fff;white-space:nowrap}
html body .rw .rw-tm .rw-tt{font:900 .95rem 'Nunito Sans',sans-serif!important;font-variant-numeric:tabular-nums;color:#fff!important}
html body .rw .rw-tm .rw-clk{position:static!important;width:auto!important;height:auto!important;background:none!important;box-shadow:none!important;font-style:normal;font-size:.85rem;display:inline-block}
html body .rw .rw-tm.low{background:linear-gradient(#8E4FD8,#6B2FB8)}html body .rw .rw-tm.low .rw-clk{animation:rwRing .5s ease-in-out infinite}
@keyframes rwRing{0%,100%{transform:rotate(-14deg)}50%{transform:rotate(14deg)}}
html body .rw .rw-bar{display:block;width:100%;align-self:stretch;flex:none;height:8px;margin-top:12px;border-radius:99px;background:#EDE6D8;box-shadow:inset 0 1px 2px rgba(0,0,0,.08);overflow:hidden}
html body .rw .rw-bf{display:block;height:100%;border-radius:99px;background:linear-gradient(#5FF0E0,#17C3B2)}html body .rw .rw-bf.low{background:linear-gradient(#FFE27A,#E0A82E)}
html body .rw .rw-fr{font:800 .85rem 'Nunito Sans',sans-serif;color:#2D4E86;white-space:nowrap;overflow:hidden;text-overflow:clip}
html body .rw .rw-fr b{font-weight:900;color:#2D4E86!important;font-style:normal}
html body .rw .rw-er{position:relative;display:flex;align-items:center;gap:6px}
html body .rw .rw-st{flex:none;width:38px;height:30px}
html body .rw .rw-er b{font:900 1.05rem 'Nunito Sans',sans-serif!important;color:#14213D!important;white-space:nowrap}
html body .rw .rw-plus{position:absolute;right:2px;top:-14px;font:900 .9rem 'Nunito Sans',sans-serif;font-style:normal;color:#C98A12;animation:rwUp 1.6s ease-out forwards}
@keyframes rwUp{0%{opacity:0;transform:translateY(6px) scale(.7)}20%{opacity:1;transform:translateY(0) scale(1.15)}100%{opacity:0;transform:translateY(-14px)}}
html body .rw .rw-nx{position:absolute;right:-4px;top:32%;width:38px;height:38px;border:0;border-radius:50%;background:#2D4E86;color:#fff;font:900 1.4rem/1 'Nunito Sans',sans-serif;box-shadow:0 0 0 3px #fff,0 4px 10px rgba(20,33,61,.3);cursor:pointer}
html body .rw .rw-ft{display:flex;align-items:center;justify-content:space-between;margin:6px 4px 0}
html body .rw .rw-sw{flex:1;text-align:center;font:900 italic .95rem 'Nunito Sans',sans-serif;color:#2D4E86}html body .rw .rw-sw i{font-style:normal;margin-right:6px}
html body .rw .rw-ct{font:800 .85rem 'Nunito Sans',sans-serif;color:#2D4E86}
@media (prefers-reduced-motion:reduce){html body .rw .rw-tm.low .rw-clk,html body .rw .rw-plus{animation:none}}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('raidwins ok')
