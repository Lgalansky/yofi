# missionflow (Dec 19, user on a call: "simplify what a new player is told"; agreed plan):
#  One mission at a time on the Vote screen's mission card, each with its own reward, then the next slides in.
#   Level 1: 1) Vote 20 times -> 100 coins.  2) Get a photo to 70 (the upload ask, right when the coins arrive)
#            -> the photo enters tonight's $100 Free Roll.  3) Challenge a friend -> Level 2 opens.
#   Level 2: 1) Try a photo grab -> 50 coins.  2) Play your first duel (cash entry, from $1) -> 50 coins.  3) Get a 2nd photo to 70 -> Level 3.
#   Level 3+: get N photos to 70 -> the next level (one more photo each level).
#   From day two the day's first mission is the Free Roll (vote 50 times today), then the level mission comes back.
#  Levels now open from missions (the old "4 photos at 70 per room" still opens them too, for older saves).
#  First run: the website's "Win $100 free today" goes straight into voting (no Free Roll page, no photo ask). The
#  opening's gift pop after 5 votes becomes "Your first mission" with Keep voting. The Free Roll page no longer opens
#  by itself before mission 2 is done. Until Level 2: no special tiles (Free Roll, Pairs, friend challenge), no cash
#  balance, no Games badge; during mission 1 no Photo Bank upload ask.
#  Fix: the sign-up pop said "Milo in Pets" for any photo with a two-word name (name regex).
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* missions-v2 */' in s: sys.exit('missionflow already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)

# levels open from missions as well as from photos
R("while (open < G.length - 1 && rows[open].opens) open++;",
  "while (open < G.length - 1 && rows[open].opens) open++; try { const ml = Math.min(G.length - 1, Math.max(0, ((S.ms && S.ms.lv) || 1) - 1)); if (ml > open) open = ml; } catch (e) {}")
R("All four photos in ${G[i - 1].nm} reached 70. ", "You finished your Level ${i} missions. ")
R("toast(`Duels open at ${window.__GM.G[1].nm}: get 2 ${window.__GM.G[0].nm} photos to 70`)", "toast('Duels open at Level 2: finish your Level 1 missions')")
# the opening's photo flow (Meet / score / improve / sign-up / live) can run on its own, for the mission's photo ask
R("function fromImg(img, cat, nm) {", "function fromImg(img, cat, nm) { if (!root) shell();")
# sending a friend challenge counts for the "Challenge a friend" mission
R("openInvite({ th: cat, stake, photo: me }); } });", "try { window.__msFriend && window.__msFriend(); } catch (e) {} openInvite({ th: cat, stake, photo: me }); } });")
# a hook to show a given special tile (the grab mission)
R("window.__frlTest = () => vfTile('frl');", "window.__frlTest = () => vfTile('frl'); window.__vfTile = k => vfTile(k);")
# special reveal tiles wait for Level 2
R("function vfTile(kind) { const sh = $('#shell')", "function vfTile(kind) { if (window.__msL1 && window.__msL1()) return; const sh = $('#shell')")
# sign-up pop: take the photo's real name (two-word names fell back to "Milo in Pets")
R("nm=(c.querySelector('p')||{}).textContent.match(/enter (\\S+) in (\\S+)/)||[];",
  "nm=(c.querySelector('p')||{}).textContent.match(/enter (.+?) in (.+?) and see/)||[];")

CORE = r"""
  // ---------- missions (missionflow.py) ----------
  /* missions-v2 */
  (() => {
    const td = () => new Date().toDateString();
    const COIN = '<i class="gm-coin" aria-hidden="true"></i>';
    const mine = () => (S.photos || []).filter(p => p.s && !p.card);
    const best = () => mine().reduce((a, p) => (!a || p.s.total > a.s.total ? p : a), null);
    const at70 = () => mine().filter(p => p.s.total >= 70).length;
    const grabs = () => (S.stlTaken || []).length;
    const dayVotes = () => { const d = td(); if (!S.dt || S.dt.d !== d) { S.dt = { d, b: S.votes || 0 }; save(); } return Math.max(0, (S.votes || 0) - S.dt.b); };
    const M = () => { if (!S.ms || typeof S.ms !== 'object') S.ms = { lv: 1, i: 0, d1: td(), v0: 0, g0: grabs(), duel: 0, fch: 0 }; const m = S.ms; if (m.v0 == null) base(m); return m; };
    function base(m) { m.v0 = S.votes || 0; m.g0 = grabs(); m.duel = 0; m.fch = 0; m.grab = 0; }
    const lvOpen = () => { try { return window.__GM.state().open + 1; } catch (e) { return M().lv; } };
    const goVote = () => { try { go('judge'); } catch (e) {} };
    const tab = id => { const b = document.getElementById(id); if (b) b.click(); };
    const DEMO = { Landscapes: ['cove', 'travel'], Pets: ['goldie', 'pets'], Food: ['feast', 'food'], Travel: ['city', 'travel'], Night: ['city', 'night'], Style: ['disco', 'style'], People: ['hugs', 'portrait'] };
    function addPhoto() { goVote(); setTimeout(() => { try { window.__fvPick(); } catch (e) { try { pickPhoto(false); } catch (e2) {} } }, 250); }
    function demoPhoto() { let z = null, d = DEMO.Pets; try { d = DEMO[window.__frCat ? window.__frCat() : 'Pets'] || DEMO.Pets; z = SEED.find(q => q.id === d[0]) || SEED.find(q => q.id === 'goldie'); } catch (e) {}
      if (!z) return; window.__msDemoAt = Date.now(); window.__frWant = 0; goVote(); setTimeout(() => { try { window.__fvDemo(z.src, d[1], z.title); } catch (e) {} }, 250); }
    function improve() { const p = best(); if (!p) { addPhoto(); return; } S.cur = p.id; save(); try { go('studio'); } catch (e) {} }
    function friend() { try { S.frSt = 'gem'; S.frGemAmt = 25; save(); window.__dxFriend && window.__dxFriend('gems', 25); } catch (e) {} }
    function grab() { goVote(); setTimeout(() => { try { const t = document.getElementById('vfTile'); if (t) t.remove(); window.__vfTile('steal'); } catch (e) {} }, 400); }
    function duel() { tab('segGallery'); }
    const cel = o => { celebrate(o); if (o.score == null) { const x = document.querySelector('#coach .cr-score'); if (x) x.remove(); } };
    const coins = n => { S.gems = (S.gems || 0) + n; save(); try { paintGems(); } catch (e) {} };

    // ---- the missions ----
    const L1 = [
      { ic: '🗳️', t: 'Vote 20 times', n: 20, p: m => (S.votes || 0) - m.v0, rw: 100, tap: () => { goVote(); toast('Tap a photo to vote'); }, nx: 'Next: unlock the $100 Free Roll',
        win: () => { coins(100); cel({ title: 'Mission complete!', text: `<b>+100 coins.</b> ${best() ? 'Spend them on your photo to get it to 70' : 'Add a photo to spend them'} and unlock tonight’s <b>$100 Free Roll</b>.`,
          cta: best() ? 'Improve my photo' : 'Add my photo', onCta: () => best() ? improve() : addPhoto(), later: best() ? 'Keep voting' : 'Use a Yofi demo photo', onLater: () => { if (!best()) demoPhoto(); } }); } },
      { ic: '📸', t: () => best() ? 'Get your photo to 70' : 'Add a photo, get it to 70', n: 70, p: () => (best() ? best().s.total : 0), lab: v => best() ? `${v}/70` : 'No photo yet', fr: 1, tap: improve, nx: 'Reward: your photo in the $100 Free Roll',
        win: () => { const p = mine().filter(q => q.s.total >= 70).sort((a, b) => b.s.total - a.s.total)[0]; const m = M(); m.frOn = 1; m.frDay0 = td();
          if (p && !p.demo) { S.frEntry = { d: td(), id: p.id }; save();
            cel({ src: p.src, score: p.s.total, title: 'Free Roll unlocked!', text: `<b>${esc(p.nm || alName(p))}</b> is in tonight’s <b>$100 Free Roll</b>. Vote 50 times today to qualify.`, cta: 'See the Free Roll', onCta: () => { if (window.__frPage) window.__frPage(); }, later: 'Keep voting', onLater: () => {} }); }
          else cel({ src: p ? p.src : null, score: p ? p.s.total : null, title: 'Mission complete!', text: 'Your demo photo hit 70. Add your own photo to enter tonight’s <b>$100 Free Roll</b>.', cta: 'Add my photo', onCta: addPhoto, later: 'Keep voting', onLater: () => {} }); } },
      { ic: '🤝', t: 'Challenge a friend', n: 1, p: m => m.fch ? 1 : 0, lab: v => v ? 'Sent' : 'Not sent yet', tap: friend, nx: 'Reward: Level 2 opens',
        win: () => { M().lv = 2; } }];
    const L2 = [
      { ic: '🦝', t: 'Try a photo grab', n: 1, p: m => (m.grab || grabs() - m.g0 > 0) ? 1 : 0, lab: v => v ? 'Done' : 'Not yet', rw: 50, tap: grab,
        win: () => { coins(50); cel({ title: 'Mission complete!', text: '<b>+50 coins.</b> Next mission: play your first duel.', cta: 'Next mission', onCta: () => {}, later: '', onLater: null }); } },
      { ic: '⚔️', t: 'Play your first duel', n: 1, p: m => m.duel ? 1 : 0, lab: v => v ? 'Done' : 'Photo Duel from $1', rw: 50, tap: duel,
        win: () => { coins(50); cel({ title: 'Mission complete!', text: '<b>+50 coins.</b> Next mission: get a second photo to 70.', cta: 'Next mission', onCta: () => {}, later: '', onLater: null }); } },
      { ic: '📸', t: 'Get a 2nd photo to 70', n: 2, p: () => at70(), lab: v => `${v}/2 photos`, tap: () => (mine().length < 2 ? addPhoto() : improve()), nx: 'Reward: Level 3 opens', win: () => { M().lv = 3; } }];
    const LN = lv => [{ ic: '📸', t: `Get ${lv} photos to 70`, n: lv, p: () => at70(), lab: v => `${v}/${lv} photos`, tap: () => (mine().length < lv ? addPhoto() : improve()), nx: `Reward: Level ${lv + 1} opens`, win: () => { M().lv = lv + 1; } }];
    const FR = { ic: '🏆', t: 'Today’s $100 Free Roll', n: 50, p: () => dayVotes(), lab: v => `${v}/50 votes`, tap: () => { if (window.__frPage) window.__frPage(); }, nx: 'Winners at 8 PM', daily: 1 };
    const list = lv => (lv === 1 ? L1 : lv === 2 ? L2 : lv < 5 ? LN(lv) : []);
    const frToday = () => { const m = M(); return m.frOn && m.frDay0 !== td() && m.frDone !== td(); };
    function cur() { const m = M(); if (frToday()) return { k: FR, lv: m.lv, i: -1, of: 0 }; const L = list(m.lv); if (!L.length) return null; return { k: L[Math.min(m.i, L.length - 1)], lv: m.lv, i: m.i, of: L.length }; }
    const val = (k, m) => Math.max(0, k.p(m) || 0);
    const busy = () => [...document.querySelectorAll('#coach.on, #sheet.on, #flow.on, .jb-pop, .gm-pop, #fv, #dp, #vfTile, .rv-fun, #pp')].some(e => { const r = e.getBoundingClientRect(); return r.width && r.right > 1 && r.left < innerWidth - 1 && getComputedStyle(e).visibility !== 'hidden'; });

    // ---- mission card (inside the existing #gmV card) ----
    function paint() { const el = document.getElementById('gmV'); if (!el || el.style.display === 'none') return; const c = cur(); el.classList.toggle('ms-on', !!c); if (!c) return;
      const m = M(), k = c.k, v = Math.min(val(k, m), k.n), pct = Math.max(4, Math.round(v / k.n * 100)), t = typeof k.t === 'function' ? k.t() : k.t;
      const lab = k.lab ? k.lab(v) : `${v}/${k.n}`, tag = k.daily ? 'Daily mission' : `Level ${c.lv} · Mission ${c.i + 1} of ${c.of}`;
      const rw = k.rw ? `<span class="ms-rw">${COIN}<b>+${k.rw}</b></span>` : k.fr || k.daily ? '<span class="ms-rw ms-frc">🏆<b>$100</b></span>' : '<span class="ms-rw ms-lvc">🔓<b>Level ' + (c.lv + 1) + '</b></span>';
      const html = `<span class="ms-ic" aria-hidden="true">${k.ic}</span><div class="ms-tx"><small>${tag}</small><b>${t}</b><span class="ms-bar"><i style="width:${pct}%"></i></span><em>${lab}${k.nx ? ' · ' + k.nx : ''}</em></div>${rw}`;
      let w = el.querySelector('.ms-in'); if (!w) { w = document.createElement('div'); w.className = 'ms-in'; w.setAttribute('role', 'button'); w.tabIndex = 0;
        w.addEventListener('click', e => { e.stopPropagation(); const q = cur(); if (q) q.k.tap(); }); el.appendChild(w); }
      if (w.dataset.h !== html) { w.dataset.h = html; w.innerHTML = html; w.setAttribute('aria-label', `${tag}: ${t}, ${lab}`); } }

    // ---- progress, rewards, level gating ----
    const T0 = Date.now();
    function tick() { if (!S || !S.user) return; const m = M();
      const o = lvOpen(); if (o > m.lv) { m.lv = o; m.i = 0; base(m); save(); }           // older saves that opened levels by photos
      const L1now = m.lv < 2; const h = document.documentElement;
      const m1 = L1now && m.i === 0 && !mine().length; h.classList.toggle('ms-l1', L1now); h.classList.toggle('ms-m1', m1);
      const ea = document.getElementById('eaCard'); if (ea) { if (m1) { ea.style.setProperty('display', 'none', 'important'); ea.dataset.msHid = 1; } else if (ea.dataset.msHid) { ea.style.removeProperty('display'); delete ea.dataset.msHid; } }
      if (L1now && m.i < 2) S.frIntro = td();                                             // no Free Roll page by itself before mission 2
      // the photo that came from "Use a Yofi demo photo" is marked as a demo (not a Free Roll entry)
      if (window.__msDemoAt && Date.now() - window.__msDemoAt < 60000) { const p = (S.photos || []).find(q => (q.at || 0) >= window.__msDemoAt - 2000 && !q.demo); if (p) { p.demo = 1; window.__msDemoAt = 0; save(); } }
      const cs = +(S.cash || 0); if (m.cl != null && cs < m.cl - 0.001) m.duel = 1; m.cl = cs;   // a cash entry spent counts as playing
      paint();
      if (Date.now() - T0 < 4000 || busy()) return; const c = cur(); if (!c) return;
      if (c.k.daily) { if (val(c.k, m) >= c.k.n) { m.frDone = td(); save(); toast('🏆 You’re in tonight’s $100 Free Roll'); } return; }
      if (val(c.k, m) < c.k.n) return;
      const k = c.k, lv0 = m.lv; m.i++; base(m); save(); try { k.win(); } catch (e) {} if (m.lv !== lv0) { m.i = 0; base(m); } save(); paint(); }
    tick(); setInterval(() => { try { tick(); } catch (e) {} }, 700);

    // ---- hooks: special tiles wait for Level 2, friend invite and duel count for missions ----
    window.__msL1 = () => { try { return !!(S.user && M().lv < 2); } catch (e) { return false; } };
    document.addEventListener('click', e => { try { const a = e.target.closest && e.target.closest('a, button'); if (a && /Invite on WhatsApp/.test(a.textContent || '')) { M().fch = 1; save(); } if (a && /Start grab/.test(a.textContent || '')) { M().grab = 1; save(); } } catch (err) {} }, true);
    window.__msFriend = () => { try { M().fch = 1; save(); } catch (e) {} };
    window.__msDuel = () => { try { M().duel = 1; save(); } catch (e) {} };
    window.__msTest = { S: () => S, save: () => save(), M, cur, next: () => { const m = M(); m.i++; base(m); save(); } };
  })();
"""
ANCHOR = """  shownGems = S.gems;
})();
})();


// if the photo picker never opens"""
R(ANCHOR, ANCHOR.replace("})();\n})();", "})();\n" + CORE + "})();", 1))

TAIL = r"""<script>/* missions-v2 tail */
(() => {
  // website "Win $100 free today" starts voting; the Free Roll page is the prize, not the first screen
  const wire = () => { window.__frFunnel = fromSite => { try { if (fromSite && window.__fvEarn) { window.__fvEarn(); return; } } catch (e) {} if (window.__frPage) window.__frPage(); }; };
  wire(); setTimeout(wire, 500);
  // a duel opened counts for the "Play a duel" mission
  setTimeout(() => { try { const d = window.__dxPairs; if (d && !d.__ms) { window.__dxPairs = function () { try { window.__msDuel && window.__msDuel(); } catch (e) {} return d.apply(this, arguments); }; window.__dxPairs.__ms = 1; } } catch (e) {} }, 300);
  // the opening's gift pop after 5 votes: "Your first mission", one button
  setInterval(() => { try { const gp = [...document.querySelectorAll('#fv .fv-pop')].find(x => x.querySelector('#fvAdd') && !x.dataset.ms); if (!gp) return; gp.dataset.ms = 1;
    const h = gp.querySelector('h2'), p = gp.querySelector('h2 + p'), add = gp.querySelector('#fvAdd'), demo = gp.querySelector('#fvMilo'), k = gp.querySelector('[data-keep]');
    if (h) h.textContent = 'Your first mission'; if (p) p.innerHTML = 'Vote <b>20 times</b> to earn <b>100 coins</b>, then use them on your photo to unlock tonight’s <b>$100 Free Roll</b>.';
    if (demo) demo.remove(); if (k) k.style.display = 'none';
    gp.querySelectorAll('textPath').forEach(t => { if (/Add your photo/.test(t.textContent)) t.textContent = 'Your first mission'; });
    if (add) { add.innerHTML = 'Keep voting'; add.dataset.ms = 1; add.onclick = e => { e.preventDefault(); if (k) k.click(); }; }
  } catch (e) {} }, 200);
})();
</script>
<style>/* missions-v2 */
html:is(#mcA,#mcB,#mcC,#mcD,#mcE,#mcK,html) body:is(#mcF,#mcG,#mcH,#mcI,#mcJ,#mcL,body) #shell #gmV.gm-v.ms-on > :not(.ms-in){display:none!important}
html:is(#mcA,#mcB,#mcC,#mcD,#mcE,#mcK,html) body:is(#mcF,#mcG,#mcH,#mcI,#mcJ,#mcL,body) #shell #gmV.gm-v.ms-on:not([style*="display: none"]):not([style*="display:none"]){display:block!important;padding:12px 14px!important}
#gmV .ms-in{display:grid;grid-template-columns:44px 1fr auto;align-items:center;gap:10px;cursor:pointer;text-align:left}
#gmV .ms-ic{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;font-size:24px;background:#EEF3FF;box-shadow:inset 0 0 0 2px #D5E1FA}
#gmV .ms-tx{min-width:0;display:flex;flex-direction:column;gap:3px}
#gmV .ms-tx small{font:900 11px/1 'Nunito Sans',sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#2F6FE4}
#gmV .ms-tx b{font:900 18px/1.1 'Fraunces',serif;color:#14213D}
#gmV .ms-bar{display:block;height:10px;border-radius:6px;background:#E9E1CF;overflow:hidden;margin-top:2px}
#gmV .ms-bar i{display:block;height:100%;border-radius:6px;background:linear-gradient(90deg,#4C86F5,#2A5FDC);transition:width .5s}
#gmV .ms-tx em{font:800 13px/1.2 'Nunito Sans',sans-serif;font-style:normal;color:#5A6478}
#gmV .ms-rw{display:flex;flex-direction:column;align-items:center;gap:2px;min-width:52px;padding:6px 8px;border-radius:14px;background:linear-gradient(#FFF6DA,#FBE7A6);box-shadow:inset 0 0 0 2px #EBCB6A;font-size:20px;line-height:1}
#gmV .ms-rw b{font:900 14px/1 'Nunito Sans',sans-serif;color:#7A4F00}
#gmV .ms-rw .gm-coin{width:22px;height:22px}
#gmV .ms-rw.ms-lvc{background:#EEF3FF;box-shadow:inset 0 0 0 2px #D5E1FA}
#gmV .ms-rw.ms-lvc b{color:#2D4E86}
html.ms-l1 #wCash,html.ms-l1 #segGallery .pp-badge,html.ms-l1 #segGallery .gb-n,html.ms-m1 #eaCard{display:none!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + TAIL + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('missionflow ok')
