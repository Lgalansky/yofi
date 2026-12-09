# Skill preview: raids take a photo for 48 hours (user decision: "wait, or pay to raid them back").
#  - Getting raided (while away 2h+): a rival takes your best photo (not one already held) for 48 hours, instead of
#    coins. While they hold it, it earns for them, not you. A shield still blocks the raid.
#    The "while you were away" pop: "Leo raided you! · Leo took *Milo*. It comes home free in 48 hours, or win it back
#    now." Green "Win it back · $1" (the $1 Photo Duel from winback.py: win $1.70 and the photo) or "Wait 48 hours".
#  - The held photo keeps its gallery slot with a live countdown ("Leo has it · back in 47h 12m"), and the card above
#    the vote reads "Milo raided · by Leo · back in 47h". When the 48 hours are up it comes home on its own with a
#    "Milo is back!" pop.
#  - Your own raids: beat the photo you pick and it's yours for 48 hours, earning you coins on every vote, then it goes
#    back to its owner. Result: "RAID WON! · Pine road is yours for 48 hours · earns you 8 🪙 a vote".
#  - Tutorial card 5: "Raid a rival's photo!".
#  SIMULATED: rivals, their photos and the 48-hour hold run on this device's clock.
# Usage: python3 build-skill/raidhold.py in.html out.html  (run after fdoffer.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a)); s = s.replace(a, b)

# --- getting raided: your best photo for 48 hours, not coins ---
R("    else { const a = Math.min(150, Math.max(5, Math.round(S.gems * (.1 + Math.random() * .1)))); S.gems -= a; S.raided = { h: r.h, amt: a, at: now }; st = { raid: 1, h: r.h, amt: a }; }",
  "    else { const tp = S.photos.filter(x => x.s && !x.card && !x.heldBy && x.s.total < RH_SAFE).sort((a, b) => b.s.total - a.s.total)[0]; if (tp && !held) { tp.heldBy = r.h; tp.heldAt = now; S.raided = null; st = { raid: 1, photo: 1, pid: tp.id, nm: alName(tp), src: tp.src, h: r.h }; } else if (!held) st = { blocked: 1, gold: 1, h: r.h }; }")
R("  if ((S.gems || 0) >= 20 && S.photos.some(x => x.s)) { const r = RIVALS[hsh(String(now)) % RIVALS.length], shp = S.photos.find(x => x.shield);",
  "  if (!held && S.photos.some(x => x.s && !x.card && !x.heldBy)) { const r = RIVALS[hsh(String(now)) % RIVALS.length], shp = S.photos.find(x => x.shield);")
R("    if ((force || away >= 2 * 36e5) && (S.shields || 0) > 0 && (S.gems || 0) >= 20 && S.photos.some(x => x.s)) { const r = RIVALS[hsh(String(now)) % RIVALS.length];",
  "    if ((force || away >= 2 * 36e5) && (S.shields || 0) > 0 && !S.photos.some(x => x.heldBy) && S.photos.some(x => x.s && !x.card)) { const r = RIVALS[hsh(String(now)) % RIVALS.length];")

# --- on load: only photos whose 48 hours are up go home ---
R("""  try { let ch = 0; S.photos.forEach(x => { if (x.heldBy) { x.heldBy = null; x.heldAt = null; ch = 1; } }); const n0 = S.photos.length; S.photos = S.photos.filter(x => !x.card);
    if (S.awayNews && S.awayNews.st && S.awayNews.st.pid) S.awayNews.st = null; if (ch || S.photos.length !== n0) save(); } catch (e) {}""",
  """  try { rhExpire(true); } catch (e) {}""")

# --- the "while you were away" pop for a photo raid ---
R("""    if (st.blocked) celebrate({ src: (me || {}).src, score: '🛡', title: 'Raid blocked!',""",
  """    if (st.photo) { const hp = S.photos.find(x => x.id === st.pid && x.heldBy), can = hp && S.photos.some(x => x.s && !x.heldBy && !x.card && x.id !== hp.id);
      const end = ((hp && hp.heldAt) || Date.now()) + RH_MS, pn = `<b class="pnm">${esc(st.nm)}</b>`;
      celebrate({ src: st.src, score: '🔒', title: `${who} raided your photo!`, text: `${pn} is now earning coins for <b>${esc(who)}</b>.${coins ? ` Your other photos earned <b>+${coins} 🪙</b>.` : ''}`,
        cta: can ? 'Raid it back · $1' : 'Back to voting', onCta: () => { if (can) { try { window.__hsBack(st.pid); } catch (e) {} } }, later: can ? 'I’ll wait for the free return' : undefined });
      setTimeout(() => { const co = document.querySelector('#coach.on'); if (!co) return; const tx = [...co.querySelectorAll('p')].find(x => /earning coins for/.test(x.textContent)); if (!tx) return;
        const two = n => String(n).padStart(2, '0'), parts = () => { const ms = Math.max(0, end - Date.now()); return [Math.floor(ms / 36e5), Math.floor(ms % 36e5 / 6e4), Math.floor(ms % 6e4 / 1e3)]; }, [a0, b0, c0] = parts();
        tx.insertAdjacentHTML('afterend', `<div class="rh-cd"><b class="rh-cdh">RETURNS FREE IN</b><div class="rh-cdt"><span><b data-cd="0">${two(a0)}</b><small>HOURS</small></span><i>:</i><span><b data-cd="1">${two(b0)}</b><small>MINUTES</small></span><i>:</i><span><b data-cd="2">${two(c0)}</b><small>SECONDS</small></span></div><p>${pn} returns automatically.</p></div>
          ${can ? `<p class="rh-cw">Can’t wait?<br>Raid ${esc(who)} back and ${pn} comes home now.</p>` : ''}`);
        const b = co.querySelector('#crGo, .bt-cta'); if (b && can) { b.classList.add('aw-cash'); b.insertAdjacentHTML('afterend', '<p class="rh-fine">Instant · <i class="rh-shi"></i>photos at 70+ can’t be raided</p>'); }
        const iv = setInterval(() => { if (!co.classList.contains('on') || !co.querySelector('[data-cd]')) { clearInterval(iv); return; } const v = parts(); co.querySelectorAll('[data-cd]').forEach(e => { e.textContent = two(v[+e.dataset.cd]); }); }, 1000); }, 30);
      return; }
    if (st.blocked && st.gold) { celebrate({ src: (me || {}).src, score: '🛡', title: 'Raid blocked!', text: `While you were away <b>${esc(who)}</b> tried to raid you. Your photos are all 70+, so they can’t be raided${coins ? `, and they earned <b>+${coins} 🪙</b>` : ''}.`, cta: 'Back to voting', onCta: () => {} }); return; }
    if (st.blocked) celebrate({ src: (me || {}).src, score: '🛡', title: 'Raid blocked!',""")

# --- your raid: their photo is yours for 48 hours ---
R("  else if (won) { const a = rdTake(rv); window.__rdAmt = a; S.gems = (S.gems || 0) + a; S.stlTaken = (S.stlTaken || []).concat(them.key); save(); setTimeout(() => { try { paintGems(); } catch (e) {} }, 900); }",
  "  else if (won) { window.__rdAmt = 0; S.photos.push({ id: uid(), src: them.src, orig: them.src, cat: them.cat, nm: them.nm, nmAsk: 1, enh: 0, at: Date.now(), card: { from: rv.h, until: Date.now() + RH_MS }, s: { light: them.sc, comp: them.sc, colour: them.sc, tech: them.sc, total: them.sc } }); S.stlTaken = (S.stlTaken || []).concat(them.key); save(); }")
R("`<i class=\"rd-new\">+${window.__rdAmt} 🪙</i>`", "'<i class=\"rd-new\">📸 YOURS FOR 48 HOURS</i>'")
R("`+${window.__rdAmt} coins from ${rv.n}`", "`${esc(them.nm)} is yours for 48 hours`")
R("`${m} ${m === t ? 'matches' : 'beats'} ${t} · ${rv.n}’s photos stay theirs`", "`It earns you ${cardRate(them.sc)} 🪙 a vote, then goes back to ${rv.n}`")
R("<b>${esc(c.nm)} is earning for you</b><small>🃏 Stolen card · in your collection</small>", "<b><i class=\"pnm\">${esc(c.nm)}</i> earns for you</b><small>📸 Raided · yours for 48 hours</small>")
# the raid wall: what you win
R("<p class=\"rd-jar\">🪙 ${rdBal(rv).toLocaleString()} · up to <b>${rdCap(rv)}</b> to take</p>", "<p class=\"rd-jar\">Win one · <b>yours for 48 hours</b></p>")
# raid result (Photo Raid design)
R("${won ? `<div class=\"rp-coins\"><span>🪙</span><span>🪙</span><span>🪙</span><b>+${a} 🪙</b></div>` : `<p class=\"rp-s\">${t} beat your ${m} · nothing lost · another raid is coming</p>`}",
  "${won ? `<div class=\"rp-coins rp-48\"><b>📸 ${esc(them.nm)} is yours for 48 hours</b><small>Earns you ${cardRate(them.sc)} 🪙 every vote it gets</small></div>` : `<p class=\"rp-s\">${t} beat your ${m} · nothing lost · another raid is coming</p>`}")
R("<div class=\"rp-acts\"></div><p class=\"rp-f\">The photos stay with their owners.</p>", "<div class=\"rp-acts\"></div>")
R("if (won) go.textContent = 'COLLECT REWARD'; go.classList.add('rp-gold');", "if (won) { go.textContent = 'BACK TO VOTING'; go.classList.add('rp-free'); } else go.classList.add('rp-gold');")

# --- the held photo: countdown in its gallery slot and on the card above the vote ---
R("<span class=\"a2-l2\">${esc(who)} has it</span>", "<span class=\"a2-l2\" data-hsl=\"${p.id}\">back in ${rhLeft(p)}</span>")
R("    if (!held.length) return; const ban = st.querySelector('.stl-ban'); if (ban) ban.remove();",
  "    if (!held.length) return; const ban = st.querySelector('.stl-ban'); if (ban) ban.remove(); st.querySelectorAll('[data-hsl]').forEach(el => { const hp = held.find(p => p.id === el.dataset.hsl); if (hp) el.textContent = 'back in ' + rhLeft(hp); });")
R("t: `${nm(held)} captured`, s: `by ${esc(rvName(held.heldBy))}`,", "t: `${nm(held)} raided`, s: `back in ${Math.max(1, Math.ceil(((held.heldAt || 0) + RH_MS - Date.now()) / 36e5))}h`,")


# the won photo lands on the visible earnings card (an older hidden #vgGoal can come first in the page)
i = s.index("function rdLand(c) {"); j = s.index("\n", s.index("}, 950); }", i))
seg = s[i:j]; assert seg.count("$('#vgGoal')") == 3, seg.count("$('#vgGoal')")
s = s[:i] + seg.replace("$('#vgGoal')", "rhVg()") + s[j:]


# --- win-back screen: say "photo", not "card" ---
R("[/Win .+ back/, ['A Photo Duel vs a player close to your score', 'Voters pick the better photo', 'Win: <b>$1.70</b> and your card comes back']],",
  "[/Win .+ back/, ['A Photo Duel vs a player close to your score', 'Voters pick the better photo', 'Win: <b>$1.70</b> and your photo comes home']],")
R("prize: `$${WB_WIN.toFixed(2)} + card`", "prize: `$${WB_WIN.toFixed(2)}`")
R("fixedSub: `win $${WB_WIN.toFixed(2)} and the card`", "fixedSub: `win $${WB_WIN.toFixed(2)} and ${esc(nm)}`")


# --- 70+ is shielded for everyone (user decision) ---
# rivals' photos you can raid are all under 70 (their 70+ photos are shielded)
R("sc: 68 + hsh(x.id) % 22", "sc: 52 + hsh(x.id) % 18", 2)
# gallery: every 70+ photo of yours shows the shield badge
R("if (p && p.shield && !has) { const ph = b.querySelector('.a2-ph') || b; ph.insertAdjacentHTML('beforeend', '<i class=\"sh-bdg\" title=\"Shielded\">🛡</i>'); } else if (p && !p.shield && has) has.parentNode.removeChild(has);",
  "const shd = p && (p.shield || (p.s && !p.card && !p.heldBy && p.s.total >= RH_SAFE)); if (shd && !has) { const ph = b.querySelector('.a2-ph') || b; ph.insertAdjacentHTML('beforeend', `<i class=\"sh-bdg\" title=\"${p.shield ? 'Shielded' : '70+ · can’t be raided'}\">🛡</i>`); } else if (!shd && has) has.parentNode.removeChild(has);")


# --- Improve: reaching 70 means Gold and shielded (user request) ---
R("sh.innerHTML = op && t1 && t1 !== t0 ? (t1 === 'Platinum' ?", "sh.innerHTML = op && t1 && t1 !== t0 ? (!t0 ? `${esc(op.v)} could make ${nm} 🥇 <b>Gold</b> · <i class=\"rh-shi\"></i>can’t be raided` : t1 === 'Platinum' ?")
R("<b>${t1}</b> · never stolen`", "<b>${t1}</b> · ${GAL.BASE * galMult(to)} coins a vote`")
R("<b>${t0}</b> · 🛡 never stolen`", "<b>${t0}</b> · <i class=\"rh-shi\"></i>can’t be raided`")
R("`${nm} is not ranked yet · reach <b>70</b> for 🥇 Gold`", "`Get ${nm} to <b>70</b> · <i class=\"rh-shi\"></i>can’t be raided`")
R("'Not ranked · reach 70 for 🥇 Gold'", "'Reach 70 · <i class=\"rh-shi\"></i>can’t be raided'")
R("return `${TIER_IC[t]} Becomes ${t} · ${pay} coins per vote`;", "return `${TIER_IC[t]} Becomes ${t} · ${t0 ? pay + ' coins per vote' : '<i class=\"rh-shi\"></i>can’t be raided'}`;")
# a manual shield on a photo that reaches 70 goes back to the player (70+ is shielded anyway)
R("({ 70: '🥇', 80: '💎', 90: '🏆' })[nb]}</span>`", "({ 70: '🥇', 80: '💎', 90: '🏆' })[nb]}</span>${nb === 70 ? '<i class=\"rh-shi\" style=\"margin:0 0 0 3px\"></i>' : ''}`")
R("x.shield && x.s && x.s.total >= 90 && !x.heldBy", "x.shield && x.s && x.s.total >= RH_SAFE && !x.heldBy")

# --- tutorial card 5 ---
R("{ t: 'Raid a rival’s coins!', s: 'Beat their photo’s score to take up to 150.',", "{ t: 'Raid a rival’s photo!', s: 'Beat its score and it earns for you for 48 hours.',")
R("<span class=\"tq8-pz\">+120 ${C}</span><span class=\"tq8-ln\">🛡 Shields block raids · photos are never taken</span>", "<span class=\"tq8-pz\">📸 48h</span><span class=\"tq8-ln\">🛡 Shields block raids · raided photos come home in 48h</span>")

# --- the 48-hour clock: held photos come home, raided photos go back ---
JS = r'''
// ---- raids hold a photo for 48 hours ----
const RH_MS = 48 * 36e5, RH_SAFE = 70;
const rhVg = () => [...document.querySelectorAll('#eaCard, #vgGoal')].find(e => e.offsetParent) || document.querySelector('#vgGoal');
function rhLeft(p) { const end = p.card ? (p.card.until || 0) : (p.heldAt || 0) + RH_MS, ms = Math.max(0, end - Date.now()), h = Math.floor(ms / 36e5), m = Math.floor(ms % 36e5 / 6e4);
  return h ? `${h}h ${String(m).padStart(2, '0')}m` : `${Math.max(1, m)}m`; }
function rhExpire(quiet) { if (!S || !S.photos) return; const now = Date.now(); let ch = 0;
  S.photos.forEach(x => { if (x.heldBy && now - (x.heldAt || 0) >= RH_MS) { const who = rvName(x.heldBy); x.heldBy = null; x.heldAt = null; ch = 1; S.rhBack = { id: x.id, who }; } });
  const n0 = S.photos.length; S.photos = S.photos.filter(x => !(x.card && now >= (x.card.until || 0))); if (S.photos.length !== n0) ch = 1;
  if (ch) { save(); if (!quiet) { try { renderStudio(); } catch (e) {} } } rhPop(); }
function rhPop() { const b = S.rhBack; if (!b || !S.user) return; if ($('#coach').classList.contains('on') || $('#sheet').classList.contains('on') || $('#flow').classList.contains('on') || document.getElementById('raid')) return;
  const p = S.photos.find(x => x.id === b.id); S.rhBack = null; save(); if (!p) return;
  celebrate({ src: p.src, score: '🏠', title: `${alName(p)} is back!`, text: `${esc(b.who)}’s 48 hours are up. <b class="pnm">${esc(alName(p))}</b> is home and earning for you again.`, cta: 'Back to voting', onCta: () => {} }); }
setInterval(() => { try { rhExpire(false); } catch (e) {} }, 15000);
window.__raidTest = () => { try { raidStart(); return 'ok'; } catch (e) { return e.message; } };
window.__rhTest = (h = 47.9) => { const p = S.photos.find(x => x.heldBy) || S.photos.find(x => x.card); if (!p) return 'nothing held'; if (p.card) p.card.until = Date.now() - 1; else p.heldAt = Date.now() - h * 36e5; save(); rhExpire(false); return 'ok'; };
'''
a = "// ---- raids take coins: rival balances, getting raided, revenge ----"
R(a, JS + a)

CSS = r'''

#coach .rh-cd{margin:14px 0 12px;padding:12px 10px 10px;border-radius:18px;background:#E6EEFB;text-align:center}
#coach .rh-cdh{display:block;font:900 1.05rem 'Nunito Sans',sans-serif;letter-spacing:.04em;color:#1E3F8A}
#coach .rh-cdt{display:flex;justify-content:center;align-items:flex-start;gap:6px;margin:4px 0 2px}
#coach .rh-cdt span{display:flex;flex-direction:column;align-items:center;min-width:72px}
#coach .rh-cdt b{font:900 2.6rem/1 'Nunito Sans',sans-serif;color:#2B211B;font-variant-numeric:tabular-nums}
#coach .rh-cdt small{margin-top:4px;font:800 .7rem 'Nunito Sans',sans-serif;letter-spacing:.05em;color:#2B211B}
#coach .rh-cdt i{font:900 2.2rem/1 'Nunito Sans',sans-serif;font-style:normal;color:#2B211B;padding-top:2px}
#coach .rh-cd p{margin:6px 0 0!important;font:600 .98rem 'Nunito Sans',sans-serif;color:#2B211B}
#coach .rh-cw{margin:0 0 12px!important;font:600 .98rem/1.35 'Nunito Sans',sans-serif;color:#2B211B;text-align:center}
#coach .rh-fine{margin:6px 0 2px!important;font:600 .82rem 'Nunito Sans',sans-serif;color:#5A4B3D;text-align:center}
html body #raid .rd-go.rh-imp{color:#3A2600!important;background:linear-gradient(180deg,#FFE27A,#E0A82E)!important;box-shadow:0 6px 0 #A8741A,0 10px 22px rgba(0,0,0,.3)!important}
#coach .pnm,#sheet .pnm{color:#8E2530!important;font-style:italic;font-weight:900}
#eaCard.vg-got{position:relative;overflow:hidden;box-shadow:0 0 0 3px #E0A82E,0 0 28px rgba(243,210,122,.8)!important;animation:vgBump .5s cubic-bezier(.2,1.6,.4,1)}
#eaCard.vg-out .vg-new{opacity:0;transition:opacity .35s}
#eaCard .vg-new{z-index:3}
#eaCard.vg-got > :not(.vg-new){visibility:hidden}
#eaCard .vg-new .vg-nt{min-width:0;flex:1}
#eaCard .vg-new .vg-nt b{display:block;font:900 1.05rem/1.15 Fraunces,serif;color:#1F2A44}
#eaCard .vg-new .vg-nt b .pnm{color:#8E2530;font-style:italic}
#eaCard .vg-new .vg-nt small{display:block;margin-top:3px;font:800 .78rem 'Nunito Sans',sans-serif;color:#7A4E00}
#raid .rd-go.rp-free{font:900 1rem 'Nunito Sans',sans-serif!important;letter-spacing:.04em;background:#FFF6E3!important;color:#1F2A44!important;box-shadow:0 6px 0 #C9B48A,0 10px 22px rgba(0,0,0,.25)!important}
#raid .rp-coins.rp-48{display:flex;flex-direction:column;align-items:center;gap:4px;text-align:center}
#raid .rp-coins.rp-48 b{font:900 1.15rem Fraunces,serif;color:#F2CD6B}
#raid .rp-coins.rp-48 small{font:800 .85rem 'Nunito Sans',sans-serif;color:#fff;opacity:.9}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]

# --- RAID WON is the big moment: the photo you won fills the screen with a 48-hour clock (user chose "Bigger RAID WON") ---
JS2 = r"""
// ---- raid won: big reveal of the photo you won, with its 48-hour clock ----
(() => { const _rd3 = raidDone;
  raidDone = function (el, me, them, rv, won, m, t) { const r = _rd3.apply(this, arguments);
    if (!won || them.back) return r;
    try { const st = rdStage(el), box = st.querySelector('.rp-res'), go = st.querySelector('.rd-go'); if (!box) return r;
      const card = S.photos.filter(x => x.card && x.src === them.src).pop(), until = card ? card.card.until : Date.now() + RH_MS, rate = cardRate(them.sc), who = rv.n;
      const clk = () => { const ms = Math.max(0, until - Date.now()), h = Math.floor(ms / 36e5), mi = Math.floor(ms % 36e5 / 6e4), se = Math.floor(ms % 6e4 / 1e3); return `${String(h).padStart(2, '0')}:${String(mi).padStart(2, '0')}:${String(se).padStart(2, '0')}`; };
      box.classList.add('rh-won');
      box.innerHTML = `<div class="rp-big">RAID WON!</div><p class="rh-sub">Your ${m} beat ${esc(who)}’s ${t}</p>
        <div class="rh-rev"><span class="rh-fr"><img src="${them.src}" alt=""><i class="rh-sc">${t}</i></span><i class="rh-rib">📸 YOURS FOR 48 HOURS</i></div>
        <h2 class="rh-nm">${esc(them.nm)}</h2>
        <div class="rh-row"><div class="rh-clk"><b data-rhclk>${clk()}</b><small>left to keep it</small></div><div class="rh-earn"><b>+${rate} 🪙</b><small>every vote it gets</small></div></div>
        <div class="rp-acts"></div>`;
      if (go) box.querySelector('.rp-acts').appendChild(go);
      const iv = setInterval(() => { const c = box.querySelector('[data-rhclk]'); if (!c || !c.isConnected) { clearInterval(iv); return; } c.textContent = clk(); }, 1000);
      const f = box.querySelector('.rh-fr'); if (f) setTimeout(() => { try { const q = vfRel(f); vfPop(el, q.x + q.w / 2, q.y + q.h / 2, ['#F3D27A', '#fff', '#E0A82E'], 34); } catch (e) {} }, 500);
    } catch (e) {}
    return r; };
})();
"""
a = "// ---- no Improve / Touch up you can't afford ----"
R(a, JS2 + a)
CSS2 = r"""
#raid .rp-res.rh-won{display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 16px}
#raid .rh-won .rp-big{margin-top:14px}
#raid .rh-sub{margin:2px 0 12px;font:800 .95rem 'Nunito Sans',sans-serif;color:#fff;opacity:.9}
#raid .rh-rev{position:relative;width:min(72vw,280px);animation:rhIn .8s cubic-bezier(.2,1.5,.4,1) both}
@keyframes rhIn{0%{transform:scale(.3) rotate(-12deg);opacity:0}60%{transform:scale(1.06) rotate(2deg);opacity:1}100%{transform:none}}
#raid .rh-fr{position:relative;display:block;aspect-ratio:4/5;padding:10px;border-radius:18px;background:linear-gradient(135deg,#FFF1C2,#E0A82E 45%,#F7D27A 70%,#B9821C);box-shadow:0 0 0 3px #FFF6DC,0 0 40px rgba(243,210,122,.75),0 18px 40px rgba(0,0,0,.45)}
#raid .rh-fr img{display:block;width:100%;height:100%;object-fit:cover;border-radius:10px}
#raid .rh-sc{position:absolute;right:18px;bottom:18px;padding:2px 10px;border-radius:99px;background:#1F2A44;color:#fff;font:900 1rem 'Nunito Sans',sans-serif;font-style:normal}
#raid .rh-rib{position:absolute;left:50%;top:-14px;transform:translateX(-50%);white-space:nowrap;padding:6px 14px;border-radius:99px;background:linear-gradient(180deg,#FFE27A,#E0A82E);color:#3A2600;font:900 .82rem 'Nunito Sans',sans-serif;font-style:normal;letter-spacing:.04em;box-shadow:0 4px 12px rgba(0,0,0,.35)}
#raid .rh-nm{margin:12px 0 10px;font:900 italic 1.6rem Fraunces,serif;color:#F7D27A}
#raid .rh-row{display:flex;gap:10px;width:100%;max-width:340px;margin-bottom:14px}
#raid .rh-row>div{flex:1;padding:8px 6px;border-radius:14px;background:rgba(255,255,255,.1);box-shadow:inset 0 0 0 1.5px rgba(242,205,107,.6)}
#raid .rh-row b{display:block;font:900 1.35rem Fraunces,serif;color:#fff;font-variant-numeric:tabular-nums}
#raid .rh-row small{display:block;font:800 .72rem 'Nunito Sans',sans-serif;color:#F2CD6B}
#raid .rh-won .rp-acts{width:100%;max-width:340px}
#raid .rh-won .rd-go{width:100%}
"""
k = s.rfind('</style>'); s = s[:k] + CSS2 + s[k:]

# --- raid back: pay $1 and the raid succeeds straight away (user decision: not a duel). Same Photo Raid screens. ---
R("'Win back<small>$1</small>'", "'Raid back<small>$1</small>'")
R("<i>WIN BACK</i>", "<i>RAIDED</i>")
R("<span class=\"hs-go\">Win it back · $1</span>", "<span class=\"hs-go\">Raid back · $1</span>")
JS3 = r"""
// ---- raid back: $1, an instant successful raid that brings your photo home ----
(() => { const FEE = 1;
  function rhRaidBack(id) { const p = S.photos.find(x => x.id === id && x.heldBy); if (!p) return;
    try { closeSheet(); } catch (e) {} const co = $('#coach'); if (co && co.classList.contains('on')) { co.classList.remove('on', 'cr'); co.innerHTML = ''; }
    const h = p.heldBy, who = rvName(h), nm = alName(p), el = raidShell(), st = rdStage(el), close = () => { el.classList.remove('on'); setTimeout(() => el.remove(), 300); try { renderJudge(); renderStudio(); } catch (e) {} };
    el.classList.add('rp-duel');
    st.innerHTML = `<div class="rp rh-rb"><h1 class="rp-t">RAID BACK</h1>
      <div class="rp-rv"><span class="rp-av">${esc(who[0] || 'R')}</span><span class="rp-rn"><b>${esc(who)}’s gallery</b><small>@${esc(h)}</small></span></div>
      <p class="rh-sub">${esc(who)} has your photo</p>
      <div class="rh-rev rh-held"><span class="rh-fr"><img src="${p.src}" alt=""><i class="rh-sc">${p.s.total}</i></span><i class="rh-rib rh-red">RAIDED · back in ${rhLeft(p)}</i></div>
      <h2 class="rh-nm">${esc(nm)}</h2>
      <p class="rh-say">Raid ${esc(who)} back and <b>${esc(nm)}</b> comes home now.</p>
      <div class="rp-acts"><button class="rd-go rh-cash">Raid back · $${FEE}</button><button class="rd-back">Wait ${rhLeft(p).replace(/ \d+m$/, '')}</button></div></div>`;
    st.querySelector('.rd-back').onclick = close;
    st.querySelector('.rh-cash').onclick = () => { payCash(FEE, `Raid ${who} back`, () => win()); };
    function win() { if (!el.isConnected) { document.querySelector('#shell').appendChild(el); requestAnimationFrame(() => el.classList.add('on')); }
      const box = st.querySelector('.rh-rb'); box.classList.add('going'); const fr = box.querySelector('.rh-held'); if (fr) fr.classList.add('shake');
      setTimeout(() => { p.heldBy = null; p.heldAt = null; if (S.awayNews && S.awayNews.st && S.awayNews.st.pid === p.id) S.awayNews.st = null; save();
        const fl = el.querySelector('.rd-flash'); if (fl) { fl.classList.remove('go'); void fl.offsetWidth; fl.classList.add('go'); }
        el.classList.add('win');
        st.innerHTML = `<div class="rd-conf" aria-hidden="true">${[...Array(40)].map((_, i) => `<i style="left:${(i * 37) % 100}%;background:${['#FFC93C', '#FF6B6B', '#5B8DEF', '#3CCB8A', '#F59E0B', '#fff'][i % 6]};animation-delay:${(i * .05).toFixed(2)}s;animation-duration:${(1.8 + (i % 5) * .3).toFixed(2)}s"></i>`).join('')}</div>
          <div class="rp rp-res rh-won"><div class="rp-big">RAID WON!</div><p class="rh-sub">You raided ${esc(who)} back</p>
          <div class="rh-rev"><span class="rh-fr"><img src="${p.src}" alt=""><i class="rh-sc">${p.s.total}</i></span><i class="rh-rib">🏠 BACK IN YOUR GALLERY</i></div>
          <h2 class="rh-nm">${esc(nm)} is home!</h2>
          ${p.s.total < RH_SAFE ? `<div class="rh-prot"><b><i class="rh-shi"></i>Get it to 70 and it can’t be raided</b><div class="rh-bar"><i style="width:${Math.round(p.s.total / RH_SAFE * 100)}%"></i><span>${p.s.total} / 70</span></div></div>
          <div class="rp-acts"><button class="rd-go rp-gold rh-imp">✨ Improve ${esc(nm)}</button><button class="rd-back rh-lk">Back to voting</button></div>`
          : `<div class="rh-row"><div class="rh-earn"><b>+${cardRate(p.s.total)} 🪙</b><small>every vote it gets, from now</small></div></div><div class="rp-acts"><button class="rd-go rp-free">Back to voting</button></div>`}</div>`;
        st.querySelector('.rd-go').onclick = p.s.total < RH_SAFE ? () => { el.classList.remove('on'); setTimeout(() => el.remove(), 300); S.cur = p.id; try { TU_GAL = false; WALL = false; AL_OPEN = null; } catch (e) {} save(); go('studio'); try { renderStudio(); } catch (e) {} } : close;
        const lk = st.querySelector('.rh-lk'); if (lk) lk.onclick = close;
        const f2 = st.querySelector('.rh-fr'); if (f2) setTimeout(() => { try { const q = vfRel(f2); vfPop(el, q.x + q.w / 2, q.y + q.h / 2, ['#F3D27A', '#fff', '#E0A82E'], 34); } catch (e) {} }, 500);
      }, 1300); }
  }
  window.__hsBack = rhRaidBack; window.__rhRaidBack = rhRaidBack;
  const _ss2 = stealSheet; stealSheet = function (o = {}) { if (o && o.back && S.photos.some(x => x.id === o.back && x.heldBy)) return rhRaidBack(o.back); return _ss2.apply(this, arguments); };
})();
"""
a = "// ---- no Improve / Touch up you can't afford ----"
R(a, JS3 + a)
CSS3 = r"""
#raid .rh-rb{display:flex;flex-direction:column;align-items:center;text-align:center;padding:8px 16px 0}
#raid .rh-rb .rp-rv{justify-content:center}
#raid .rh-held .rh-fr{filter:grayscale(.85) brightness(.95)}
#raid .rh-held.shake{animation:rhShake .5s ease-in-out 2}
@keyframes rhShake{0%,100%{transform:none}25%{transform:translateX(-8px) rotate(-3deg)}75%{transform:translateX(8px) rotate(3deg)}}
#raid .rh-rib.rh-red{background:linear-gradient(180deg,#E8505B,#B8323C);color:#fff}
#raid .rh-say{margin:0 0 14px;font:800 1rem 'Nunito Sans',sans-serif;color:#fff}
#raid .rh-say b{color:#F7D27A;font-style:italic}
#raid .rh-rb .rp-acts{display:flex;flex-direction:column;align-items:center;gap:10px;width:100%;max-width:340px}
#raid .rd-go.rh-cash{width:100%;font:900 1.1rem 'Nunito Sans',sans-serif!important;color:#fff!important;background:linear-gradient(180deg,#3CB371,#22874F)!important;box-shadow:0 6px 0 #17663A,0 10px 22px rgba(0,0,0,.3)!important;border-radius:99px;padding:16px 0}
#raid .rh-rb .rd-back{background:none;border:0;color:#fff;font:800 .95rem 'Nunito Sans',sans-serif;text-decoration:underline}
#raid .rh-rb.going .rp-acts,#raid .rh-rb.going .rh-say{opacity:.35;pointer-events:none;transition:opacity .3s}
#raid .rh-won .rh-row{justify-content:center}
#raid .rh-prot{width:100%;max-width:340px;margin:0 0 14px;padding:10px 12px;border-radius:14px;background:rgba(255,255,255,.1);box-shadow:inset 0 0 0 1.5px rgba(242,205,107,.6)}
#raid .rh-prot b{display:block;margin-bottom:8px;font:900 .95rem 'Nunito Sans',sans-serif;color:#fff}
#raid .rh-bar{position:relative;height:22px;border-radius:99px;background:rgba(0,0,0,.3);overflow:hidden}
#raid .rh-bar i{position:absolute;left:0;top:0;bottom:0;border-radius:99px;background:linear-gradient(90deg,#F0A81C,#FFE27A)}
#raid .rh-bar span{position:relative;display:block;text-align:center;line-height:22px;font:900 .8rem 'Nunito Sans',sans-serif;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.5)}
#raid .rh-won .rp-acts{display:flex;flex-direction:column;align-items:center;gap:10px}
#raid .rd-go.rh-imp{width:100%;font:900 1.1rem 'Nunito Sans',sans-serif!important;color:#3A2600!important;background:linear-gradient(180deg,#FFE27A,#E0A82E)!important;box-shadow:0 6px 0 #A8741A,0 10px 22px rgba(0,0,0,.3)!important;border-radius:99px;padding:16px 0}
#raid .rh-won .rd-back{background:none;border:0;color:#fff;font:800 .95rem 'Nunito Sans',sans-serif;text-decoration:underline}
#raid .rh-won .rh-row>div{max-width:220px}
"""
k = s.rfind('</style>'); s = s[:k] + CSS3 + s[k:]

# --- shield icon: the original 🛡 emoji everywhere (user preference), smaller on gallery photos ---
CSS_SH = """
html body .rh-shi{display:inline-block;font-style:normal;font-size:.9em;margin-right:3px;vertical-align:0}
html body .rh-shi::before{content:'🛡'}
html body .a2-sl .sh-bdg{width:24px!important;height:24px!important;top:6px!important;left:6px!important;font-size:.72rem!important;background:#FFFCF4!important;box-shadow:inset 0 0 0 1.5px #E2C27A,0 2px 5px rgba(40,25,10,.35)!important}
"""
k = s.rfind('</style>'); s = s[:k] + CSS_SH + s[k:]

open(p, 'w').write(s); print('raidhold ok')
