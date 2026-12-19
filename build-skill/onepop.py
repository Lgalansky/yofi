# onepop (Dec 19, user screenshots: "3 pops all saying same. Need to consolidate"): when the Level 1 photo mission's
#  photo reaches 70 the player saw "<photo> is live!", then "<photo> is Gold!", then "Mission complete!".
#  Now there is one pop, in the Gold pop's style: "<photo> is Gold!" with a "Free Roll unlocked" label,
#  "Now earns you 10 coins every vote, and it's in tonight's $100 Free Roll. Vote 50 times today to qualify.",
#  blue See the Free Roll + Keep voting. With the Yofi demo photo: "Mission complete" label, "...Add your own <category>
#  photo to enter tonight's $100 Free Roll." + Add my photo.
#  The separate Gold pop and the "is live!" screen are skipped for that photo only; every other photo keeps them.
#  Also: missions complete on the Vote screen; the coin-milestone pop waits until Level 2; fix: pops no longer
#  stall forever after visiting the Gallery (the grab guard counted an off-screen grab screen).
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* onepop */' in s: sys.exit('onepop already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
# the Gold pop and the live screen step aside for the mission photo
R("    const show = () => { if (busy()) { setTimeout(show, 600); return; } const q = (S.photos || []).find(x => x.id === id); if (!q || !q.s || q.s.total < v1) return;",
  "    const show = () => { if (busy()) { setTimeout(show, 600); return; } const q = (S.photos || []).find(x => x.id === id); if (!q || !q.s || q.s.total < v1) return; /* onepop */ try { if (window.__msOwns && window.__msOwns(q)) return; } catch (e) {}")
R("    const shut = () => { if (solo) { if (root) root.remove(); root = null; } else close(); };",
  "    const shut = () => { if (solo) { if (root) root.remove(); root = null; } else close(); };\n    try { if (window.__msOwns && window.__msOwns(P)) { shut(); return; } } catch (e) {}")
# the mission photo: is this the photo the Level 1 photo mission is about (or just finished with)?
R("    const bestFit = () => fitPh().reduce((a, p) => (!a || p.s.total > a.s.total ? p : a), null);",
  """    const bestFit = () => fitPh().reduce((a, p) => (!a || p.s.total > a.s.total ? p : a), null);
    window.__msOwns = q0 => { try { const m = M(), q = (q0 && (S.photos || []).find(x => x.id === q0.id)) || q0; if (!q || !q.s || q.s.total < 70 || m.lv !== 1) return false; if (m.i === 1) return fitPh().some(x => x.id === q.id); return m.i === 2 && m.p2 === q.id && Date.now() - (m.p2t || 0) < 120000; } catch (e) { return false; } };
    const goldPop = (p, kicker, o) => { const v = p.s.total, per = v >= 90 ? 20 : v >= 80 ? 15 : v >= 70 ? 10 : 5; cel(Object.assign({ src: p.src, score: p.s.total, title: `${esc(p.nm || alName(p))} is Gold!` }, o(per)));
      try { const b = document.querySelector('#coach .crbox'); b.classList.add('lvp', 'lvp-gold'); const cr = b.querySelector('.cr-crown'); if (cr) cr.remove(); b.querySelector('.cr-photo').insertAdjacentHTML('beforeend', '<span class="lvp-md" aria-hidden="true">🥇</span>'); b.querySelector('h2').insertAdjacentHTML('beforebegin', `<span class="lvp-k">${kicker}</span>`); } catch (e) {} };""")
R("""        win: () => { const p = fitPh().filter(q => q.s.total >= 70).sort((a, b) => b.s.total - a.s.total)[0]; const m = M(); m.frOn = 1; m.frDay0 = td();
          if (p && !p.demo) { S.frEntry = { d: td(), id: p.id }; save();
            cel({ src: p.src, score: p.s.total, title: 'Free Roll unlocked!', text: `<b>${esc(p.nm || alName(p))}</b> is in tonight’s <b>$100 Free Roll</b>. Vote 50 times today to qualify.`,""",
  """        win: () => { const p = fitPh().filter(q => q.s.total >= 70).sort((a, b) => b.s.total - a.s.total)[0]; const m = M(); m.frOn = 1; m.frDay0 = td(); if (p) { m.p2 = p.id; m.p2t = Date.now(); }
          if (p && !p.demo) { S.frEntry = { d: td(), id: p.id }; save(); goldPop(p, 'Free Roll unlocked', per => ({ text: `Now earns you <b>${per} coins</b> every vote, and it’s in tonight’s <b>$100 Free Roll</b>. Vote 50 times today to qualify.`, cta: 'See the Free Roll', onCta: () => { if (window.__frPage) window.__frPage(); }, later: 'Keep voting', onLater: () => {} })); }
          else if (p) goldPop(p, 'Mission complete', per => ({ text: `Now earns you <b>${per} coins</b> every vote. Add your own ${frC().toLowerCase()} photo to enter tonight’s <b>$100 Free Roll</b>.`, cta: 'Add my photo', onCta: addPhoto, later: 'Keep voting', onLater: () => {} })); },
        winOld: () => { const p = null; if (p) {
            cel({ src: p.src, score: p.s.total, title: 'Free Roll unlocked!', text: `<b>${esc(p.nm || alName(p))}</b> is in tonight’s <b>$100 Free Roll</b>. Vote 50 times today to qualify.`,""")
# a mission completes (and its pop shows) once the player is back on the Vote screen, not under another screen
R("      if (Date.now() - T0 < 4000 || busy()) return; const c = cur(); if (!c) return;",
  "      if (Date.now() - T0 < 4000 || busy() || ((document.getElementById('panes') || {}).dataset || {}).at !== 'judge') return; const c = cur(); if (!c) return;")
# fix: the "no pops during a grab" guard counted the Gallery's grab screen even when it was off screen, so any pop
# after visiting the Gallery waited forever. Only an on-screen grab screen holds pops now.
R("  window.__rgBusy = () => !!document.querySelector('#panes [data-tk], #panes [data-start], #panes [data-me], .rv-fun, #raid');",
  "  window.__rgBusy = () => [...document.querySelectorAll('#panes [data-tk], #panes [data-start], #panes [data-me], .rv-fun, #raid')].some(e => { const r = e.getBoundingClientRect(); return r.width && r.height && r.right > 1 && r.left < innerWidth - 1 && getComputedStyle(e).visibility !== 'hidden'; });")
# Level 1: the "You've got N coins, improve <photo>" milestone pop steps aside; the missions say what coins are for
R("function coinMoment() { if (COIN_POPPED || !S.user || $('#panes').dataset.at !== 'judge') return;",
  "function coinMoment() { if (COIN_POPPED || !S.user || $('#panes').dataset.at !== 'judge') return; if (window.__msL1 && window.__msL1()) return;")
open(p, 'w', encoding='utf-8').write(s); print('onepop ok')
