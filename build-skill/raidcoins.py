# Skill preview: raids take coins, never photos (user decision A, Coin Master pattern).
#  - The raid wall: "RAID! · Leo's gallery · 840 🪙 · up to 150 to take". Pick the photo you think scores lowest; beat its
#    score and you take 10–20% of the rival's coins (max 150). Their photos stay theirs. Lose: nothing lost.
#  - Getting raided (while away 2h+): a rival takes 10–20% of your coins (max 150), never a photo. A shield blocks it
#    (one shield used). The card above the vote turns pink: "@leo_snaps raided you · took 40 🪙", with a green
#    "Get it back · $1" = a Photo Duel against the raider: win $1.70 and your coins back; lose and they keep them.
#  - Player-facing words: "steal"/"capture" now read "raid". Photos you had captured return to their owners, and
#    photos of yours that were held come back to you.
#  - The raid tile art reads RAID (assets/raid.jpg).
#  - Tutorial card 5 becomes "Raid a rival's coins!".
#  SIMULATED: rivals' coin balances and the revenge duel's votes.
# Usage: python3 build-skill/raidcoins.py in.html out.html  (run after collboard.py)
import sys, re
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)

# --- the raid tile art reads RAID (assets/raid.jpg, relettered from capture.jpg) ---
import os, base64
_A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
_b = lambda f: 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(_A, f), 'rb').read()).decode()
_cap = _b('capture.jpg'); assert s.count(_cap) >= 1, 'capture art not found'; s = s.replace(_cap, _b('raid.jpg'))

# --- the raid wall and fight ---
R("<div class=\"rd-ban\">STEAL!</div><p class=\"rd-who\"><span class=\"rd-av\">${rv.n[0]}</span>${rv.n}’s gallery · <b>steal one photo</b></p>",
  "<div class=\"rd-ban\">RAID!</div><p class=\"rd-who\"><span class=\"rd-av\">${rv.n[0]}</span>${rv.n}’s gallery</p><p class=\"rd-jar\">🪙 ${rdBal(rv).toLocaleString()} · up to <b>${rdCap(rv)}</b> to take</p>")
R("👆 Pick the photo you think scores lowest · your best photo scores ${me.s.total} · nothing to lose",
  "👆 Pick the photo you think scores lowest · beat it with your ${me.s.total} to raid · nothing to lose")
R("<div class=\"rd-ban sm\">STEAL</div><p class=\"rd-who\" id=\"rdSay\">Match or beat their score to steal it</p>",
  "<div class=\"rd-ban sm\">RAID</div><p class=\"rd-who\" id=\"rdSay\">Match or beat their score to raid their coins</p>")
R("else if (won) { S.photos.push({ id: uid(), src: them.src, orig: them.src, cat: them.cat, nm: them.nm, nmAsk: 1, enh: 0, at: Date.now(), card: { from: rv.h }, s: { light: them.sc, comp: them.sc, colour: them.sc, tech: them.sc, total: them.sc } }); S.stlTaken = (S.stlTaken || []).concat(them.key); save(); }",
  "else if (won) { const a = rdTake(rv); window.__rdAmt = a; S.gems = (S.gems || 0) + a; S.stlTaken = (S.stlTaken || []).concat(them.key); save(); setTimeout(() => { try { paintGems(); } catch (e) {} }, 900); }")
R("${won ? (them.back ? 'WON BACK!' : 'STOLEN!') : 'So close!'}", "${won ? (them.back ? 'WON BACK!' : 'RAIDED!') : 'So close!'}")
R("'<i class=\"rd-new\">✨ NEW CARD ✨</i>'", "`<i class=\"rd-new\">+${window.__rdAmt} 🪙</i>`")
R("`${esc(them.nm)} is yours!`", "`+${window.__rdAmt} coins from ${rv.n}`")
R("`It earns you <b>${cardRate(them.sc)} 🟡 a vote</b> from now on · ${m} vs ${t}`", "`${m} ${m === t ? 'matches' : 'beats'} ${t} · ${rv.n}’s photos stay theirs`")

# --- getting raided while away: coins, not a photo ---
R("""  if (!held && cards.length >= 1) { const p = cards.slice().sort((a, b) => hsh(a.id + todayKey()) - hsh(b.id + todayKey()))[0], r = RIVALS[hsh(p.id + now) % RIVALS.length];
    if (p.card) { S.photos = S.photos.filter(x => x !== p); } else { p.heldBy = r.h; p.heldAt = now; }
    st = { pid: p.id, nm: alName(p), src: p.src, h: r.h, score: '5–' + (2 + hsh(p.id) % 3), earned: p.gl || 0 }; save(); }""",
"""  if ((S.gems || 0) >= 20 && S.photos.some(x => x.s)) { const r = RIVALS[hsh(String(now)) % RIVALS.length], shp = S.photos.find(x => x.shield);
    if ((S.shields || 0) > 0 || shp) { if ((S.shields || 0) > 0) S.shields--; else shp.shield = 0; st = { blocked: 1, h: r.h }; }
    else { const a = Math.min(150, Math.max(5, Math.round(S.gems * (.1 + Math.random() * .1)))); S.gems -= a; S.raided = { h: r.h, amt: a, at: now }; st = { raid: 1, h: r.h, amt: a }; }
    save(); }""")

# --- player-facing words: steal / capture read "raid" ---
i = s.index("const RN = [[/\\bSTOLEN\\b/g"); j = s.index("const KEEP", i)
seg = s[i:j]
for a, b in [("'CAPTURED'", "'RAIDED'"), ("'CAPTURING'", "'RAIDING'"), ("'CAPTURE'", "'RAID'"), ("'Capturing'", "'Raiding'"), ("'capturing'", "'raiding'"),
             ("'Captures'", "'Raids'"), ("'captures'", "'raids'"), ("'Capture'", "'Raid'"), ("'capture'", "'raid'"), ("'Captured'", "'Raided'"), ("'captured'", "'raided'"), ("'📸'", "'💰'")]:
    seg = seg.replace(a, b)
seg = seg.replace("[/🦝/g,", "[/\\bCaptured\\b/g, 'Raided'], [/\\bcaptured\\b/g, 'raided'], [/\\bCapture\\b/g, 'Raid'], [/\\bcapture\\b/g, 'raid'], [/\\bcaptures\\b/g, 'raids'], [/🦝/g,")
s = s[:i] + seg + s[j:]
R("const KEEP = /stolen or copied/i, HIT = /steal|stole|🦝/i;", "const KEEP = /stolen or copied/i, HIT = /steal|stole|🦝|captur/i;")

# --- tutorial card 5 ---
k1 = s.index("{ t: 'You captured Maya’s photo!'"); k2 = s.index("{ t: 'Win cash in Games'", k1)
s = s[:k1] + """{ t: 'Raid a rival’s coins!', s: 'Beat their photo’s score to take up to 150.',
      sc: `<div class="tq8"><span class="tq8-rv"><i>M</i><b>Maya</b><small>840 ${C}</small></span>
        <svg class="tq8-arw" viewBox="0 0 90 40" aria-hidden="true"><path d="M6 20 H 76" fill="none" stroke="#E0A82E" stroke-width="7" stroke-linecap="round"/><path d="M64 8 L 80 20 L 64 32" fill="none" stroke="#E0A82E" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <span class="tq8-pz">+120 ${C}</span><span class="tq8-ln">🛡 Shields block raids · photos are never taken</span></div>` },
    """ + s[k2:]

JS = r'''
// ---- raids take coins: rival balances, getting raided, revenge ----
const rdBal = rv => 400 + hsh(rv.h + todayKey()) % 900, rdCap = rv => Math.min(150, Math.round(rdBal(rv) * .2));
const rdTake = rv => Math.min(rdCap(rv), Math.max(10, Math.round(rdBal(rv) * (.1 + Math.random() * .1))));
(() => {
  // captured photos go back to their owners; held photos come back
  try { let ch = 0; S.photos.forEach(x => { if (x.heldBy) { x.heldBy = null; x.heldAt = null; ch = 1; } }); const n0 = S.photos.length; S.photos = S.photos.filter(x => !x.card);
    if (S.awayNews && S.awayNews.st && S.awayNews.st.pid) S.awayNews.st = null; if (ch || S.photos.length !== n0) save(); } catch (e) {}
  // revenge: a $1 Photo Duel against the raider
  window.__rvRaid = function () { const Rd = S.raided; if (!Rd) return; const me = (typeof fighters === 'function' && fighters()[0]) || S.photos.filter(x => x.s).sort((a, b) => b.s.total - a.s.total)[0];
    if (!me) { try { addCatPhoto('pets'); } catch (e) {} return; }
    const mine = new Set(S.photos.flatMap(x => [x.src, x.orig, x.seedSrc])), pool = SEED.filter(x => x.src && x.cat === BATTLE_POOL[me.cat] && !mine.has(x.src)), rx = pool[hsh(Rd.h) % Math.max(1, pool.length)] || SEED.find(x => x.src), rsc = Math.max(62, Math.min(92, me.s.total - 3 + hsh(Rd.h) % 7)), WIN = 1.7, who = rvName(Rd.h);
    gameSheet({ ic: '⚔️', nm: 'Get it back', what: `Win a Photo Duel against ${esc(who)} · your ${Rd.amt} 🪙 come back`, pl: 'Winner takes', prize: `$${WIN.toFixed(2)} + ${Rd.amt} 🪙`, chip: '⚡ Result in about a minute',
      left: gsPh(rx.src, rsc), lcap: `${esc(who)}<small>Raided you</small>`, right: gsPh(me.src, me.s.total), rcap: `You<small>${esc(alName(me))}</small>`,
      fixed: '$1', fixedSub: `win $${WIN.toFixed(2)} + ${Rd.amt} 🪙`, go: 'Get it back · $1',
      onGo: () => { closeSheet(); payCash(1, 'Get it back', () => { const pw = Math.max(.3, Math.min(.75, .5 + (me.s.total - rsc) * .02)), won = Math.random() < pw;
        const a = won ? 8 + Math.floor(Math.random() * 4) : 5 + Math.floor(Math.random() * 3), b = won ? a - 1 - Math.floor(Math.random() * 3) : a + 1 + Math.floor(Math.random() * 3);
        toast('🗳 Voters are picking…');
        setTimeout(() => { Rd.done = 1;
          if (won) { S.cash = +((S.cash || 0) + WIN).toFixed(2); S.gems = (S.gems || 0) + Rd.amt; save(); try { paintWallet(); paintGems(); } catch (e) {}
            celebrate({ src: me.src, score: '🏆', title: 'You got it back!', text: `You beat <b>${esc(who)}</b> ${a}–${b}. <b>+$${WIN.toFixed(2)}</b> to your cash and your <b>${Rd.amt} 🪙</b> are back.`, cta: 'Back to voting', onCta: () => {} }); }
          else { save(); celebrate({ src: me.src, score: '😤', title: 'So close!', text: `<b>${esc(who)}</b> won ${b}–${a} and keeps the ${Rd.amt} 🪙. Collect shields while you vote to block the next raid.`, cta: 'Back to voting', onCta: () => {} }); } }, 2600); }); } }); };
  // coming back: the raid (or the block) in the "while you were away" pop
  const _ap = awayPop;
  awayPop = function () { const N = S.awayNews, st = N && N.st;
    if (!st || (!st.raid && !st.blocked) || N.shown || !S.user || $('#panes').dataset.at !== 'judge' || $('#coach').classList.contains('on') || $('#sheet').classList.contains('on') || $('#flow').classList.contains('on')) return _ap.apply(this, arguments);
    N.shown = 1; save(); try { paintGems(); } catch (e) {} const coins = Math.floor(S.vgJar || 0); if (coins) { try { jarCollect(); } catch (e) {} } const who = rvName(st.h), me = S.photos.filter(x => x.s).sort((a, b) => b.s.total - a.s.total)[0];
    if (st.blocked) celebrate({ src: (me || {}).src, score: '🛡', title: 'Raid blocked!', text: `While you were away <b>${esc(who)}</b> tried to raid you. Your shield stopped it${coins ? `, and your photos earned <b>+${coins} 🪙</b>` : ''}.`, cta: 'Back to voting', onCta: () => {} });
    else celebrate({ src: (me || {}).src, score: '💰', title: `${who} raided you!`, text: `While you were away <b>${esc(who)}</b> took <b>${st.amt} 🪙</b> from your coins. Your photos are safe${coins ? `, and they earned <b>+${coins} 🪙</b>` : ''}.<br><br><span class="aw-prot">🛡 Shields block raids · win them from ✨ tiles while you vote</span>`,
      cta: 'Get it back · $1', onCta: () => window.__rvRaid(), later: 'Back to voting' });
    setTimeout(() => { const b = document.querySelector('#coach.on #crGo, #coach.on .bt-cta'); if (b && st.raid) b.classList.add('aw-cash'); }, 30); };
  // a shield blocks the raid (older code hides the shield count during a raid, so check it first)
  const _sa2 = stealAway;
  stealAway = function (force) { if (!S.user) return; const now = Date.now(), away = now - (S.lastSeen || now);
    if ((force || away >= 2 * 36e5) && (S.shields || 0) > 0 && (S.gems || 0) >= 20 && S.photos.some(x => x.s)) { const r = RIVALS[hsh(String(now)) % RIVALS.length];
      S.shields--; S.lastSeen = now; S.awayNews = { coins: Math.floor(S.vgJar || 0), st: { blocked: 1, h: r.h }, at: now }; save(); try { vfShPaint(); } catch (e) {} return; }
    return _sa2.apply(this, arguments); };
  window.__raidAway = () => { try { stealAway(true); awayPop(); } catch (e) { return e.message; } };
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)

# --- the card above the vote: "@leo raided you" ---
R("    if (held) { const can = earners.length > 0,",
  "    const RD = S.raided; if (RD && !RD.done && Date.now() - RD.at < 864e5) return { k: 'raid', cls: 'rose', fan: fan.slice(0, 3), t: `${esc(rvName(RD.h))} raided you`, s: `took <em>${RD.amt} ${C()}</em>`, go: 'Get it back<small>$1</small>', gc: 'green', act: () => { try { window.__rvRaid(); } catch (e) {} } };\n    if (held) { const can = earners.length > 0,")

CSS = r'''
#raid .rd-jar{display:inline-block;margin:6px auto 0;padding:5px 14px;border-radius:99px;background:rgba(255,255,255,.1);box-shadow:inset 0 0 0 1.5px #F2CD6B;font-weight:900;color:#fff}
#raid .rd-jar b{color:#F2CD6B}
#raid .rd-new{font:900 1.3rem Fraunces,serif!important}
#tut .tq8{display:flex;flex-direction:column;align-items:center;gap:10px;padding-top:6px}
#tut .tq8-rv{display:flex;align-items:center;gap:10px;background:#FFFCF4;border-radius:99px;padding:6px 16px 6px 6px;box-shadow:0 0 0 2px #E2C27A}
#tut .tq8-rv i{width:40px;height:40px;border-radius:50%;background:#E86A8E;color:#fff;display:grid;place-items:center;font:900 18px 'Nunito Sans',sans-serif;font-style:normal}
#tut .tq8-rv b{font:900 18px Fraunces,serif;color:#1F2A44}#tut .tq8-rv small{font-weight:900;color:#7A4E00;font-size:15px}
#tut .tq8-arw{width:90px;height:40px;transform:rotate(90deg)}
#tut .tq8-pz{font:900 38px Fraunces,serif;color:#1F6B3E;background:linear-gradient(#FFF6DC,#F4DFA3);border-radius:18px;padding:6px 22px;box-shadow:0 0 0 3px #E2B33C}
#tut .tu-sl.play .tq8-pz{animation:tuPop .5s .4s cubic-bezier(.3,1.8,.5,1) both}
#tut .tq8-ln{font-weight:800;color:#5A4B3D;font-size:14px;text-align:center}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('raidcoins ok')
