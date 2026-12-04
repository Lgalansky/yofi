# Skill preview: the daily jackpot payout pop (user design) replaces the ⭐ top-bar pill.
#  Once a day, the first time you're on Vote after midnight:
#  - a big royal-blue banner with the category in gold ("🐾 PET 🐾", wiggling emoji) and a gold "JACKPOT" tag;
#  - last night's winning photo from that category with the 🎗️ ribbon, the jackpot ("$1,532 · paid out to 38 players"),
#    "🏆 @maya.snaps took $460 · most stars ⭐ 31";
#  - your result: "YOU WON $14.20 · for your ⭐ 4 · added to your cash" (paid to your cash), or, if you weren't in it,
#    "⭐ 4 would have paid ~$14 · Today's Pet Jackpot is already $1,180";
#  - green "Play today's · from $1" (opens that jackpot) and "Back to voting".
#  Which jackpot: the one you won most in; otherwise the biggest one you have a 70+ photo for (no pop if none).
#  The ⭐ pill leaves the top bar; your stars stay on the jackpot cards in Games ("You ⭐ 2").
#  SIMULATED: last night's final jackpot, players and winner. Test hook: window.__jpNewsTest().
# Usage: python3 build-skill/jpnews.py in.html out.html  (run after gal4.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
JS = r'''
// ---- the daily jackpot payout pop ----
(() => {
  // settle yesterday's jackpots the moment the day rolls over
  const _lg = lgS;
  lgS = function () { const O = S.lg;
    if (O && O.d && O.d !== dayKey() && !(S.jpNews && S.jpNews.d === O.d)) { try { settle(O); } catch (e) {} }
    return _lg.apply(this, arguments); };
  function settle(O) { S.jpNews = { d: O.d, none: 1 }; const r2 = mulberry(hsh(O.d)), full = Object.fromEntries(CATS8.map(k => [k, Math.round(400 + (3000 + r2() * 3000))]));
    const rows = GAL.PATH.filter(k => full[k]).map(k => { const jp = full[k], qn = Math.max(2, Math.round(jp / 16)), y = (O.you || {})[k] || 0, K = (O.king || {})[k] || { h: 'maya.snaps', n: 30 };
      const kingN = Math.max(K.n, y + 1), share = y < LG_SHARE ? 0 : +(jp * (1 - LG_KING) * y / (qn * 6 + y)).toFixed(2);
      return { k, jp, qn, y, kingH: K.h, kingN, kingTook: +(jp * LG_KING).toFixed(0), won: share, would: +(jp * (1 - LG_KING) * 4 / (qn * 6 + 4)).toFixed(0) }; });
    let pick = rows.filter(r => r.won > 0).sort((a, b) => b.won - a.won)[0];
    if (!pick) { const can = rows.filter(r => { try { return S.photos.some(p => p.s && p.s.total >= CFG.QUALIFY && !p.heldBy && !p.card && fitsTheme(p, r.k)); } catch (e) { return false; } }); pick = can.sort((a, b) => b.jp - a.jp)[0]; }
    if (!pick) { S.jpNews = { d: O.d, none: 1 }; save(); return; }
    if (pick.won) { S.cash = +((S.cash || 0) + pick.won).toFixed(2); try { paintWallet(); } catch (e) {} }
    const pool = SEED.filter(x => x.src && x.cat === BATTLE_POOL[pick.k]);
    S.jpNews = { d: O.d, ...pick, src: (pool[hsh(pick.kingH) % Math.max(1, pool.length)] || {}).src, shown: 0 }; save(); }
  function show() { const N = S.jpNews; if (!N || N.none || N.shown || !S.user || !S.tutDone) return;
    if ($('#panes').dataset.at !== 'judge' || $('#coach').classList.contains('on') || $('#sheet').classList.contains('on') || $('#flow').classList.contains('on') || document.getElementById('raid') || document.getElementById('tut')) return;
    N.shown = 1; save(); const k = N.k, nm = esc(crownName(k).split(' ')[0]), ic = LG_IC[k] || '⭐', today = Math.round(lgS().jp[k] || 0), mo = v => '$' + (v % 1 ? (+v).toFixed(2) : Math.round(v).toLocaleString());
    const you = N.won ? `<div class="jn-you"><small>YOU WON</small><b>${mo(N.won)}</b><span>for your ⭐ ${N.y} · added to your cash</span></div>`
      : N.y ? `<div class="jn-you miss"><small>SO CLOSE</small><b>⭐ ${N.y} · ${LG_SHARE} needed to share</b><span>Today’s ${nm} Jackpot is already ${mo(today)}</span></div>`
      : `<div class="jn-you miss"><small>YOU WEREN’T IN IT</small><b>⭐ 4 would have paid ~${mo(N.would)}</b><span>Today’s ${nm} Jackpot is already ${mo(today)}</span></div>`;
    const c = $('#coach');
    c.innerHTML = `<div class="jn" role="dialog" aria-modal="true" aria-label="Last night’s jackpot"><i class="jn-rays" aria-hidden="true"></i>
      <div class="jn-k">LAST NIGHT’S JACKPOT</div><div class="jn-ban"><span class="jn-ic">${ic}</span><b>${nm.toUpperCase()}</b><span class="jn-ic r">${ic}</span></div><div class="jn-tag">JACKPOT</div>
      <div class="jn-ph"><img src="${N.src || ''}" alt=""><i>🎗️</i></div><div class="jn-amt">${mo(N.jp)}</div><div class="jn-pd">paid out to ${N.qn} players</div>
      <div class="jn-win"><b>🏆 <u>@${esc(N.kingH)}</u> took ${mo(N.kingTook)}</b><small>most stars · ⭐ ${N.kingN}</small></div>${you}
      <button class="jn-go" id="jnGo">Play today’s · from $1</button><button class="jn-no" id="jnNo">Back to voting</button></div>`;
    c.classList.add('on', 'cr'); c.onclick = null;
    const close = () => { c.classList.remove('on', 'cr'); c.innerHTML = ''; };
    $('#jnNo').onclick = close; $('#jnGo').onclick = () => { close(); try { goCash(); } catch (e) {} try { lgCat(k); } catch (e) {} };
    if (N.won) setTimeout(() => { try { const b = c.querySelector('.jn-you b'); const r = vfRel(b); vfPop(c, r.x + r.w / 2, r.y + r.h / 2, ['#3CCB8A', '#F3D27A', '#fff'], 30); } catch (e) {} }, 500); }
  setInterval(() => { try { lgS(); show(); } catch (e) {} }, 2000);
  window.__jpNewsTest = () => { const L = lgS(); L.d = 'test-' + Date.now(); S.jpNews = null; save(); lgS(); show(); return S.jpNews; };
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
html body #jsStar{display:none!important}
#coach .jn{position:relative;width:min(380px,calc(100% - 28px));max-height:calc(100% - 24px);overflow:hidden;margin:auto;border-radius:26px;background:#FFFCF4;box-shadow:0 0 0 3px #E2B33C,0 20px 40px -12px rgba(0,0,0,.6);padding:16px 18px 16px;text-align:center;box-sizing:border-box;animation:tuPop .45s cubic-bezier(.3,1.6,.5,1) both}
#coach .jn>*{position:relative}
#coach .jn-rays{position:absolute;left:50%;top:-150px;width:520px;height:520px;margin-left:-260px;background:repeating-conic-gradient(from 0deg,rgba(242,205,107,.28) 0 10deg,transparent 10deg 20deg);border-radius:50%;animation:jnSpin 30s linear infinite}
@keyframes jnSpin{to{transform:rotate(360deg)}}
#coach .jn-k{font:900 12px 'Nunito Sans',sans-serif;letter-spacing:.1em;color:#7A4E00}
#coach .jn-ban{display:flex;align-items:center;justify-content:center;gap:10px;margin:4px auto 0;width:88%;padding:6px 0 4px;border-radius:14px;background:linear-gradient(180deg,#3D5FC9,#1F37A8);box-shadow:0 5px 0 #14237A,0 10px 18px -6px rgba(0,0,0,.45);transform:rotate(-2deg)}
#coach .jn-ban b{font:900 clamp(34px,11vw,50px)/1 Fraunces,serif;letter-spacing:.04em;background:linear-gradient(180deg,#FFF3B0,#FFD54A 50%,#F0A81C);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;filter:drop-shadow(0 3px 0 #7A4200);white-space:nowrap}
#coach .jn-ic{font-size:28px;animation:jnWig 1.6s ease-in-out infinite}#coach .jn-ic.r{animation-delay:.8s}
@keyframes jnWig{50%{transform:rotate(18deg) scale(1.15)}}
#coach .jn-tag{display:inline-block;margin:-6px auto 8px;z-index:2;padding:3px 16px;border-radius:99px;background:linear-gradient(#FFF6D6,#F3D27A);box-shadow:0 0 0 2px #E2B33C;font:900 14px 'Nunito Sans',sans-serif;letter-spacing:.22em;color:#5A2E00;transform:rotate(-2deg)}
#coach .jn-ph{position:relative;width:128px;height:118px;margin:4px auto 2px;border-radius:16px;overflow:hidden;box-shadow:0 0 0 5px #fff,0 0 0 8px #E2B33C,0 12px 22px -8px rgba(0,0,0,.5)}
#coach .jn-ph img{width:100%;height:100%;object-fit:cover;display:block}#coach .jn-ph i{position:absolute;right:5px;top:3px;font-size:24px;font-style:normal}
#coach .jn-amt{margin-top:8px;font:900 44px/1 Fraunces,serif;color:#1F7A45}#coach .jn-pd{font:800 13.5px 'Nunito Sans',sans-serif;color:#5A4B3D}
#coach .jn-win{margin:10px 0 8px;padding:8px 12px;border-radius:14px;background:#FFF6DC;box-shadow:inset 0 0 0 1.5px #E2C27A;text-align:left}
#coach .jn-win b{display:block;font:900 15px Fraunces,serif;color:#1F2A44}#coach .jn-win u{text-decoration:none;color:#2D4E86}#coach .jn-win small{font:800 12.5px 'Nunito Sans',sans-serif;color:#5A4B3D}
#coach .jn-you{border-radius:16px;padding:9px 10px;background:linear-gradient(#EAF6EE,#DDF0E3);box-shadow:0 0 0 2px #8DCBA3}
#coach .jn-you small{font:900 11.5px 'Nunito Sans',sans-serif;letter-spacing:.1em;color:#2E7D4F}#coach .jn-you b{display:block;font:900 34px/1.1 Fraunces,serif;color:#1F6B3E}#coach .jn-you span{font:800 13px 'Nunito Sans',sans-serif;color:#2E7D4F}
#coach .jn-you.miss{background:#F3EEE6;box-shadow:0 0 0 2px #D8C7A6}#coach .jn-you.miss small{color:#7A6A55}#coach .jn-you.miss b{color:#5A4B3D;font-size:19px;margin:3px 0}#coach .jn-you.miss span{color:#5A4B3D}
#coach .jn-go{display:block;width:100%;margin-top:12px;border:0;border-radius:16px;padding:13px 0;background:#2B7A4B;color:#fff;font:900 17px 'Nunito Sans',sans-serif;cursor:pointer}
#coach .jn-no{display:block;margin:8px auto 0;border:0;background:none;font:800 15px 'Nunito Sans',sans-serif;color:#3B3128;text-decoration:underline;cursor:pointer}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('jpnews ok')
