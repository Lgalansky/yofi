# Skill preview (Dec 22, user: "do that", after the review found it): the finished-duel screen works again.
#  - Bug: stagetour.py/tourcard.py dress up tournament entry screens (.pj.gs) and also caught the finished result
#    (.pj.gs.gr), covering it with "Winner gets $1.00 / Voters pick the winner", a blank opponent and no button.
#    They now skip results.
#  - Every shared result (Photo Duel, Friend challenge, Jackpot Duel, Judge Duel, Showdown, Knockout, Championships)
#    is a stage card: ribbon ("You won!", "So close!" within 3 votes, "Not this time"), the prize on a win, both photos
#    with a WINNER tag and the final votes counting up, one heading ("Maya won by 5 votes"), one line, one button, one link.
#  - A loss with a photo that can still improve leads with gold "Improve Milo", with "Rematch · $1" under it; otherwise
#    "Rematch · $1" leads. Buttons are moved, not copied, so they act as before.
# Usage: python3 build-skill/duelend.py in.html out.html   (preview: after jarboost.py)
import sys, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* duelend */' in s: sys.exit('duelend already applied')
A = "document.querySelectorAll('#sheetBody .pj.gs:not([data-stt])').forEach(gs);"
assert s.count(A) == 1
s = s.replace(A, "document.querySelectorAll('#sheetBody .pj.gs:not(.gr):not([data-stt])').forEach(gs); /* duelend */")
H = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stg_helpers.js')).read().replace('stdR', 'deR').replace('stdP', 'deP')
JS = r"""<script>/* duelend */
(() => {
HELPERS
  const E = x => String(x == null ? '' : x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const T = e => e ? e.textContent.replace(/\s+/g, ' ').trim() : '';
  const own = e => e ? [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim() : '';
  const nice = h => { const k = h.replace(/^@/, ''); return /^(maya|james|sophie|david|zoe|emma)$/i.test(k) ? k.charAt(0).toUpperCase() + k.slice(1).toLowerCase() : '@' + k; };
  const face = (h, me) => { const im = !me && (window.__RVIMG || {})[h.replace(/^@/, '').toLowerCase()]; if (im) return `<img src="${im}" alt="">`;
    const av = document.getElementById('avatar'), pic = me && av && (av.querySelector('img') || {}).src; if (pic) return `<img src="${pic}" alt="">`;
    return `<span class="de-av">${E(me ? (T(av).charAt(0) || 'Y') : h.replace(/^@/, '').charAt(0).toUpperCase())}</span>`; };
  function deco(w) { if (w.dataset.de) return; w.dataset.de = 1; w.dataset.dr = 1; w.dataset.stt = 1;
    const won = w.classList.contains('won'), hd = w.querySelector('.gr-h'), sub = T(hd && hd.querySelector('small')), head = own(hd), box = w.querySelector('.gr-box');
    const bb = T(box && box.querySelector('b')), bs = own(box && box.querySelector('span')) || T(box && box.querySelector('span'));
    const fT = w.querySelector('.pj-them'), fM = w.querySelector('.pj-me'), duel = !!(fT && fM), judge = duel && /judge/i.test(T(w.querySelector('.pj-t')));
    const jack = /jackpot/i.test(T(w.querySelector('.pj-t')));
    const main = w.querySelector('.lt-gold, .gr-acts .btn, #grGo'), link = w.querySelector('.pj-how') || [...w.querySelectorAll(':scope > .link')].pop(), x = w.querySelector('.pj-x');
    let title = won ? 'You won!' : head, pair = '', heading, line;
    if (duel) { const nm = nice(own(fT.querySelector('figcaption'))), num = f => parseIntT(f.querySelector('figcaption small')) || 0;
      const sc = sub.match(/(\d+)–(\d+)/), tv = sc ? +sc[2] : num(fT), mv = sc ? +sc[1] : num(fM), d = Math.abs(tv - mv), unit = judge ? 'pick' : 'vote', by = d ? ` by ${d} ${unit}${d === 1 ? '' : 's'}` : judge ? ' on speed' : ' on a tie';
      if (!won) title = d <= 3 ? 'So close!' : 'Not this time';
      const im = f => (f.querySelector('.pj-ph img') || {}).src || '';
      heading = won ? `You won${by}` : `${E(nm)} won${by}`;
      const gold = main && main.classList.contains('lt-gold');
      line = jack ? (won ? bs : 'Stars you won today stay yours') : won ? (judge ? 'You read the crowd better' : 'Voters picked your photo') : gold ? 'A better photo wins more votes' : judge ? 'Vote more to sharpen your eye' : 'Same photo or a new one?';
      const fr = (f, cls, name, v, w1, me) => `<div class="de-f ${cls} ${w1 ? 'w' : 'l'}"><span class="stt-fr ${cls}">${judge ? face(own(f.querySelector('figcaption')), me) : `<img src="${im(f)}" alt="">`}${w1 ? '<em class="de-tag">WINNER</em>' : ''}</span><div class="de-cap"><b>${E(name)}</b><strong data-n="${v}">${v}</strong><small>${judge ? 'of 10 right' : v === 1 ? 'vote' : 'votes'}</small></div></div>`;
      pair = `<div class="de-pair">${fr(fT, 'l', nm, tv, !won)}<span class="stt-vs">VS</span>${fr(fM, 'r', 'You', mv, won, 1)}</div>`;
    } else { heading = E(won ? sub.charAt(0).toUpperCase() + sub.slice(1) : sub.charAt(0).toUpperCase() + sub.slice(1)); line = bs; }
    const band = won || !duel ? `<div class="tc-pz de-pz"><b>${star('de-st', '#FFD24A')}<span>${E(bb)}</span>${star('de-st', '#FFD24A')}</b><em>${E(won ? (jack ? 'Stars in today’s jackpot' : 'Added to your cash') : T(box && box.querySelector('small')))}</em></div>` : '';
    [...w.children].forEach(c => c.classList.add('stt-old')); w.classList.add('stt');
    const sh = document.getElementById('sheet'); if (sh) { sh.classList.add('stt-on'); sh.scrollTop = 0; }
    const o = document.createElement('div'); o.className = `stt-wrap tc de ${won ? 'won' : 'lost'}${duel ? ' duel' : ''}`; o.dataset.tc = 1;
    o.innerHTML = `<div class="stt-rib">${ribbon(title)}</div><div class="tc-band">${band}</div>${pair}
      <div class="stt-panel"><h3 class="stt-h">${heading}</h3><p class="stt-ln">${E(line)}</p><div class="de-list"></div></div><div class="stt-go"></div><div class="de-lk"></div>`;
    o.querySelectorAll('textPath').forEach(t => { t.textContent = title; });
    const ls = w.querySelector('.gpl'); if (ls) o.querySelector('.de-list').appendChild(ls);
    const word = b => { if (!b) return; const t = T(b); b.textContent = t.replace(/^✨\s*/, '').replace(/^Touch up /, 'Improve ').replace(duel ? /^(Play again|Challenge again)/ : /^$/, 'Rematch').replace('Back to Compete', 'Back to games'); };
    word(main); word(link);
    if (main) { const t = T(main); main.classList.remove('stt-old'); main.classList.add(/\$/.test(t) ? 'de-green' : main.classList.contains('lt-gold') || /🟡|🪙|coin/i.test(t) ? 'de-gold' : 'de-blue'); o.querySelector('.stt-go').appendChild(main); }
    if (link) { link.classList.remove('stt-old'); if (/\$/.test(T(link))) link.classList.add('cash'); o.querySelector('.de-lk').appendChild(link); }
    if (x) { x.classList.remove('stt-old'); x.classList.add('tc-x'); o.querySelector('.stt-rib').appendChild(x); }
    w.appendChild(o); const host = w.closest('.kg2'); if (host) { host.classList.add('de-host'); }
    // the final votes count up
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) { const t0 = performance.now(), ns = [...o.querySelectorAll('[data-n]')];
      const tick = t => { const k = Math.max(0, Math.min(1, (t - t0) / 800)); ns.forEach(n => { n.textContent = Math.round(+n.dataset.n * (1 - Math.pow(1 - k, 3))); }); if (k < 1 && o.isConnected) requestAnimationFrame(tick); else ns.forEach(n => { n.textContent = n.dataset.n; }); }; requestAnimationFrame(tick); } }
  const run = () => { try { document.querySelectorAll('#sheetBody .pj.gs.gr:not([data-de])').forEach(deco); } catch (e) { console.error('duelend', e); } };
  // after the app's own tidy-up of a lost result (it swaps the buttons in the same moment)
  new MutationObserver(() => setTimeout(run, 0)).observe(document.getElementById('sheetBody'), { childList: true, subtree: true }); setInterval(run, 400);
})();
</script>
""".replace('HELPERS', H)
CSS = r"""<style>/* duelend */
html body #sheet#sheet#sheet#sheet.on:has(.stt-wrap.de){background:radial-gradient(circle at 50% 16%,rgba(255,220,120,.5),transparent 34%),repeating-conic-gradient(from 0deg at 50% 16%,rgba(255,255,255,.09) 0 7deg,transparent 7deg 16deg),linear-gradient(#3C74E8,#1C3F9E)!important;border-radius:0!important}
html body #sheet#sheet#sheet#sheet.on:has(.stt-wrap.de) #sheetBody#sheetBody{background:none!important;box-shadow:none!important;border:0!important;padding:62px 8px 0!important;margin:0!important;max-width:none!important}
html body #sheet#sheet#sheet .kg2.de-host.de-host,html body #sheet#sheet#sheet .kg2.de-host .pj.gs.gr{padding:0!important;margin:0!important;background:none!important}
html body #sheet#sheet#sheet .kg2.de-host.de-host::before,html body #sheet#sheet#sheet .kg2.de-host.de-host::after{display:none!important}
html body #sheet#sheet .stt-wrap.tc.de .stt-go button{font:900 25px/1 Fraunces,Georgia,serif!important}
html body #sheet #sheetBody .kg2.de-host.de-host.de-host{background:none!important;box-shadow:none!important;border:0!important;padding:0!important;margin:0!important;min-height:0!important}
html body #sheet #sheetBody .kg2.de-host.de-host>:not(.gr),html body #sheet #sheetBody .kg2.de-host.de-host::before,html body #sheet #sheetBody .kg2.de-host.de-host::after{display:none!important}
html body #sheet #sheetBody:has(.kg2.de-host)::before,html body #sheet #sheetBody:has(.kg2.de-host)::after{display:none!important}
html body #sheet .stt-wrap.tc.de{padding:0 0 12px!important;text-align:center}
html body #sheet .stt-wrap.tc.de .tc-band{padding:40px 14px 128px!important}
html body #sheet .stt-wrap.tc.de.lost.duel .tc-band{padding:40px 14px 176px!important}
html body #sheet .stt-wrap.tc.de:not(.duel) .tc-band{padding-bottom:20px!important}
html body #sheet .stt-wrap.tc.de .de-pz .de-st{position:static;width:20px;height:20px}
html body #sheet .stt-wrap.tc.de .de-pair{position:relative;z-index:3;display:flex;justify-content:center;align-items:flex-start;margin:-118px 0 12px}
html body #sheet .stt-wrap.tc.de.lost.duel .de-pair{margin-top:-164px}
html body #sheet .stt-wrap.tc.de .de-f{margin:0;width:156px}
html body #sheet .stt-wrap.tc.de .de-f .stt-fr{width:150px;height:150px;margin:0 auto;box-sizing:border-box}
html body #sheet .stt-wrap.tc.de .de-f.w .stt-fr{box-shadow:0 0 0 4px #FFD24A,0 14px 26px -12px rgba(20,33,61,.6)}
html body #sheet .stt-wrap.tc.de .de-f.l .stt-fr img{filter:none}
html body #sheet .stt-wrap.tc.de .de-f .stt-fr .de-av{display:grid;place-items:center;width:100%;height:100%;border-radius:3px;background:#2D4E86;color:#fff;font:900 62px Fraunces,Georgia,serif}
html body #sheet .stt-wrap.tc.de .de-tag{position:absolute;left:50%;bottom:-11px;transform:translateX(-50%);padding:4px 12px;border-radius:99px;background:linear-gradient(#FFE38A,#F2A818);color:#1A2A5A;font:900 14px 'Nunito Sans',sans-serif;font-style:normal;letter-spacing:.04em;white-space:nowrap;box-shadow:0 0 0 2px #fff,0 3px 6px rgba(20,33,61,.3)}
html body #sheet .stt-wrap.tc.de .de-pair>.stt-vs{flex:none;margin:48px -26px 0}
html body #sheet .stt-wrap.tc.de .de-f .de-cap{display:block!important;margin:20px 0 0;text-align:center;color:#14213D}
html body #sheet .stt-wrap.tc.de .de-f .de-cap b{display:block;font:900 17px 'Nunito Sans',sans-serif;color:#2D4E86}
html body #sheet .stt-wrap.tc.de .de-f .de-cap strong{display:block;font:900 46px/1 Fraunces,Georgia,serif}
html body #sheet .stt-wrap.tc.de .de-f.l .de-cap strong{color:#E2473A}html body #sheet .stt-wrap.tc.de .de-f.r .de-cap strong{color:#2457E6}
html body #sheet .stt-wrap.tc.de .de-f .de-cap small{display:block!important;font:900 16px 'Nunito Sans',sans-serif;color:#5D4B44}
html body #sheet .stt-wrap.tc.de .stt-panel{margin:0 14px 14px!important;padding:14px 12px!important}
html body #sheet .stt-wrap.tc.de .stt-h{font-size:27px}
html body #sheet .stt-wrap.tc.de .de-list:empty{display:none}html body #sheet .stt-wrap.tc.de .de-list{margin-top:10px;text-align:left}
html body #sheet .stt-wrap.tc.de .stt-go{padding:0 14px!important}
html body #sheet .stt-wrap.tc.de .stt-go button.de-gold{background:linear-gradient(#FFE38A,#FFC93C 55%,#F2A818)!important;color:#1A2A5A!important;text-shadow:none!important;box-shadow:inset 0 0 0 2px #E8A21A,0 6px 0 #C47E0C,0 12px 18px -8px rgba(160,100,0,.55)!important}
html body #sheet .stt-wrap.tc.de .stt-go button.de-blue{background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;color:#fff!important;text-shadow:0 2px 0 rgba(10,30,90,.35);box-shadow:inset 0 0 0 2px #1C45B5,0 6px 0 #14348C,0 12px 18px -8px rgba(15,40,120,.55)!important}
html body #sheet .stt-wrap.tc.de .de-lk button{display:block;width:auto;min-height:44px;margin:12px auto 0!important;padding:6px 16px!important;border:0!important;background:none!important;box-shadow:none!important;font:900 18px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important;text-decoration:underline}
html body #sheet .stt-wrap.tc.de .de-lk button.cash{color:#178045!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('duelend ok')
