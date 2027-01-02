"""Photo Duel and Jackpot Duel on the same blue stage with your photos in a row (Jan 2 2027, 22:09-22:30, mock-ups approved by Larry: "Keep the ribbon and blue background",
"Add the ribbon and background to jackpot duel", "I like the cup blue banner").
- Photo Duel: "Choose your photo" row with medal scores (tap to switch, + to add) instead of the pencil; the rival's name opens the rival list; the balance sits in the Coins / Cash switch.
- Jackpot Duel: ribbon card, the cup banner, the same row, Balance and How to play over one button."""
import sys
src, dst = sys.argv[1:3]
s = open(src, encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# ---- shared row ----
JS = r"""<script>/* stagephotos */ (() => {
  const e = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  window.__phRow = (L, cur, how) => `<div class="pdr-h"><b>Choose your photo</b>${how || ''}</div><div class="pdr" role="radiogroup" aria-label="Your photos">${L.slice(0, 12).map(x => `<button type="button" role="radio" aria-checked="${x.id === cur}" data-pdp="${e(x.key || x.id)}" class="${x.id === cur ? 'on' : ''}${x.held ? ' held' : ''}" aria-label="${e(x.n)}, ${x.v}"><img src="${x.src}" alt="">${x.id === cur ? '<i class="ck"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5.5 12.500l4.500 4.500 8.500-10" fill="none" stroke="#fff" stroke-width="3.800" stroke-linecap="round" stroke-linejoin="round"/></svg></i>' : ''}<span class="imk-m"><b>${x.v}</b></span></button>`).join('')}<button type="button" class="ad" data-pdadd aria-label="Add another photo"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v18M3 12h18" stroke="#1450D2" stroke-width="4" stroke-linecap="round"/></svg></button></div>`;
  window.__phShow = r => { const o = r.querySelector('.pdr .on'), p = o && o.parentElement; if (o && o.offsetLeft + o.offsetWidth > p.clientWidth) p.scrollLeft = o.offsetLeft - 90; };
  // Photo Duel
  window.__pdDeco = (F, me, pick, add, bal) => { const C = document.querySelector('#sheetBody .du2.k-pd'); if (!C || !me || C.querySelector('.pdr')) return; const q = x => C.querySelector(x), v = q('.du2-v'), row = q('.du2-row'), how = row && row.querySelector('[data-d2how]');
    C.classList.add('spR'); const L = F.slice().sort((a, b) => b.s.total - a.s.total).map(p => ({ id: p.id, src: p.src, v: p.s.total, n: window.__nmOf(p) }));
    v.insertAdjacentHTML('afterend', window.__phRow(L, me.id)); if (how) q('.pdr-h').appendChild(how);
    const b = q('.du2-tg'); if (b && row) { b.querySelectorAll('button').forEach(x => { const t = [...x.childNodes].find(n => n.nodeType === 3); if (t) t.data = /Coins/.test(t.data) ? 'Coins ' + bal[0] : 'Cash ' + bal[1]; }); row.remove(); }
    const rv = q('figure.b [data-dxrv]'), nm = q('figure.b .du2-ph>b'); if (rv && nm) { C.classList.add('spV'); nm.insertAdjacentHTML('beforeend', '<svg class="rvd" viewBox="0 0 20 12" aria-hidden="true"><path d="M2.500 2.500l7.500 7 7.500-7" fill="none" stroke="currentColor" stroke-width="3.400" stroke-linecap="round" stroke-linejoin="round"/></svg>'); const f = q('figure.b .du2-ph'); f.setAttribute('role', 'button'); f.setAttribute('tabindex', '0'); f.setAttribute('aria-label', 'Change rival'); f.onclick = () => rv.click(); }
    C.querySelectorAll('[data-pdp]').forEach(x => x.onclick = () => { if (x.dataset.pdp !== me.id) pick(x.dataset.pdp); }); q('[data-pdadd]').onclick = add; window.__phShow(C); };
})();</script>"""
# ---- Photo Duel: decorate after the card opens ----
R("onMe: () => { if (F.length < 2) return; const i = F.indexOf(me); window.__h2hMe = F[(i + 1) % F.length].id; h2hSheet(); } });",
  "onMe: () => { if (F.length < 2) return; const i = F.indexOf(me); window.__h2hMe = F[(i + 1) % F.length].id; h2hSheet(); } }); window.__nmOf = alName; window.__pdDeco(F, me, id => { window.__h2hMe = id; try { window.__snd('pop'); } catch (e) {} h2hSheet(); }, () => { closeSheet(); setTimeout(() => addCatPhoto(null), 260); }, [(S.gems || 0).toLocaleString('en-US'), money(S.cash || 0).replace(/\\.00$/, '')]);")
# ---- Jackpot Duel: same card, cup banner ----
a = s.index("const b = page('Jackpot Duel', `<div class=\"bcp jd"); z = s.index("{ const o = b.querySelector('.jd-r .on');", a)
assert z - a < 2600
s = s[:a] + r"""/* stagephotos */ const D9 = window.__D2, bn = `<div class="jn-b${L.jp[sel.k] >= 999.5 ? ' k' : ''}"><span class="jn-c"><img src="${JDC}" alt="">${SPK('a')}${SPK('b')}</span><span class="jn-t"><span><b>Jackpot</b><strong>$${Math.round(L.jp[sel.k]).toLocaleString()}</strong></span><small>${you ? BC.line(L).replace('Most stars win prizes', 'Top 10 win').replace(/ with \d+ ⭐/, '') : 'Top 10 share it at midnight'}</small></span></div>`;
      const TRP = '<img class="jn-tr" src="' + JDC + '" alt="Trophy">', rn = hold ? 'Challenger' : `Best of ${nmc}`, gb = gob.replace(/class="cp-go( [gy])?"/, (x, c) => `type="button" class="du2-go ${c === ' g' ? 'green' : c === ' y' ? 'gold' : 'blue'}"`).replace(/<svg[\s\S]*?<\/svg>/g, '');
      openSheet(D9.card('k-jn ca spR', 'Jackpot Duel', `${bn}${D9.pair(m ? `<img src="${m.src}" alt="">` : '<span class="du2-pl">+</span>', `<img src="${riv}" alt="">`, `You${hold ? TRP : ''}`, `<span class="jn-n${rn.length > 15 ? ' xs' : rn.length > 11 ? ' s' : ''}">${rn}</span>`)}
      ${own.length ? window.__phRow(own.map(({ k, p }) => ({ id: p.id, key: k + '|' + p.id, src: p.src, v: p.s.total, n: alName(p), held: !!p.heldBy })), m ? m.id : '') : '<p class="du2-l jn-e">We match your photo with the best in its category.</p>'}
      <div class="du2-row"><span>${D9.note}Balance ${money(S.cash || 0)}</span><button type="button" data-rules>${D9.q}How to play</button></div>${gb}`), { full: true, cover: true });
      const b = document.querySelector('#sheetBody'); b.querySelectorAll('.du2-rib textPath').forEach(t => t.setAttribute('startOffset', '47.5%')); b.querySelector('.du2-rib g').setAttribute('font-size', '112'); b.closest('#sheet').classList.add('dxs'); window.__phShow(b); b.querySelectorAll('[data-dxclose]').forEach(x => x.onclick = () => closeSheet()); b.querySelectorAll('[data-pdp]').forEach(x => x.dataset.jcpick = x.dataset.pdp); b.querySelectorAll('[data-pdadd]').forEach(x => x.dataset.jdadd = '');
      """ + s[z:]
H = "html:is(#cgA,#cgB,#cgC,#cgD,#cgE,#cgF,#cgG,#cgH,#cgQ,#cgR,#cgT,html) body:is(#cgI,#cgJ,#cgK,#cgL,#cgM,#cgN,#cgO,#cgP,#cgS,body) .du2.spR"
NS = "font-family:'Nunito Sans',sans-serif"
css = (H + " .pdr-h{display:flex!important;justify-content:space-between;align-items:center;width:100%;min-height:24px;margin:0 0 1px;padding:0 2px;box-sizing:border-box}" + H + " .pdr-h>b{font:900 19px/1.1 'Nunito Sans',sans-serif;color:#0B1550}"
  + H + " .pdr-h [data-d2how]{display:flex;align-items:center;gap:6px;margin:0;padding:6px 0;border:0;background:none;font:900 16.5px/1 'Nunito Sans',sans-serif;color:#1440D6}" + H + " .pdr-h .du2-qi{width:22px;height:22px}"
  + H + " .pdr{display:flex!important;gap:9px;width:calc(100% + 14px);margin:0 -7px 5px;padding:9px 7px 15px;box-sizing:border-box;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}" + H + " .pdr::-webkit-scrollbar{display:none}"
  + H + " .pdr>button{position:relative;flex:0 0 calc((100% - 36px)/5);aspect-ratio:1;height:auto;margin:0;padding:0;border:0;border-radius:14px;background:#fff;box-shadow:0 0 0 3px #fff,0 3px 7px rgba(20,33,61,.28)}"
  + H + " .pdr>button>img{display:block;width:100%;height:100%;object-fit:cover;border-radius:13px!important;clip-path:inset(0 round 13px)}" + H + " .pdr>.on{box-shadow:0 0 0 3px #1450D2}" + H + " .pdr>.held>img{filter:grayscale(1);opacity:.6}"
  + H + " .pdr .ck{position:absolute;right:-6px;top:-8px;z-index:2;width:21px;height:21px;border-radius:50%;background:#1450D2;box-shadow:0 0 0 2px #fff;display:grid;place-items:center}" + H + " .pdr .ck svg{width:15px;height:15px}"
  + H + " .pdr .imk-m{position:absolute!important;right:-5px;bottom:-11px;width:32px!important;height:40px!important;display:block!important;margin:0!important}" + H + " .pdr .imk-m>b{font:900 13.5px/1 Fraunces,serif!important}" + H + " .pdr .shb{display:none!important}"
  + H + " .pdr>.ad{display:grid;place-items:center;background:#D6E5FF;box-shadow:inset 0 0 0 2px #9DBFFA}" + H + " .pdr>.ad svg{width:24px;height:24px}"
  + H + " figure.a .du2-u{display:none!important}" + H + ".spV .du2-u," + H + ".k-jn .du2-u{display:none!important}" + H + ".spV .du2-v," + H + ".k-jn .du2-v{height:auto!important;min-height:0!important;margin-bottom:13px!important}"
  + H + ".spV figure.b .du2-ph{cursor:pointer}" + H + ".k-pd figure.b .du2-u{display:none!important}" + H + ".k-pd .du2-v{height:auto!important;min-height:0!important;margin-bottom:13px!important}" + H + " .rvd{width:15px;height:10px;margin-left:8px;vertical-align:3px;color:#1450D2}"
  + H + " .du2-tg button{font-size:18px!important;white-space:nowrap}"
  + H + " .jn-b{position:relative;box-sizing:border-box;width:calc(100% + 4px);height:94px;margin:4px -2px 17px;border-radius:22px;border:3px solid #F9C22E;background:linear-gradient(#0B52DC,#0A3FBE 50%,#072E96);box-shadow:0 5px 10px rgba(10,20,60,.28);display:flex;align-items:center;padding:0 12px 0 11px;gap:8px}"
  + H + " .jn-c{position:relative;flex:none;width:90px}" + H + " .jn-c>img{display:block;width:90px;height:auto}" + H + " .jn-c svg{position:absolute}" + H + " .jn-c .a{left:-1px;top:-1px;width:15px;height:15px}" + H + " .jn-c .b{right:-5px;bottom:12px;width:11px;height:11px}"
  + H + " .jn-t{flex:1;min-width:0;text-align:center;white-space:nowrap}" + H + " .jn-t>span{display:flex;align-items:baseline;justify-content:center;gap:8px}" + H + " .jn-t b{font:900 23px/1 Fraunces,Georgia,serif;color:#fff}" + H + " .jn-t strong{font:900 40px/1 Fraunces,Georgia,serif;color:#FFD02E;text-shadow:0 2px 0 #C98A06}" + H + " .jn-t small{display:block;margin-top:5px;font:800 14.5px/1.1 'Nunito Sans',sans-serif;color:#fff}"
  + H + " .jn-n{white-space:nowrap}" + H + " .jn-n.s{font-size:17.5px!important}" + H + " .jn-n.xs{font-size:14.5px!important;letter-spacing:-.2px}" + H + " .jn-tr{display:inline-block!important;width:26px!important;height:auto!important;margin-left:7px;vertical-align:-3px}" + H + " .jn-e{margin:2px 0 12px!important}"
  + H + " .jn-b.k .jn-t strong{font-size:33px}" + H + " .jn-b.k .jn-t b{font-size:20px}" + H + " .jn-b.k .jn-t>span{gap:6px}" + "@media (max-width:380px){" + H + " .jn-t strong{font-size:36px}" + H + " .jn-t b{font-size:21px}" + H + " .jn-t small{font-size:13.5px}" + H + " .jn-c," + H + " .jn-c>img{width:80px}" + H + " .jn-n.s{font-size:16px!important}" + H + " .jn-n.xs{font-size:13.2px!important}" + H + " .du2-tg button{font-size:16px!important}" + H + ".k-jn .du2-row,"+ H + ".k-jn .du2-row>*{font-size:16px!important}" + H + " .jn-b.k .jn-t strong{font-size:30px}" + H + " .jn-b.k .jn-t b{font-size:19px}}")
i = s.rfind('</body>'); s = s[:i] + JS + '<style>/* stagephotos css */' + css + '</style>' + s[i:]
open(dst, 'w', encoding='utf8').write(s); print('stagephotos ok')
