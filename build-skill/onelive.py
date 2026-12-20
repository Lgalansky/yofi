# onelive (Dec 20, user: "We don't need 'Best friends in Family is live' as we had the pop before. We need to combine them"):
#  the opening's "<photo> is live!" pop (after sign-up) is replaced by the level pop in its place: "<photo> is Gold!"
#  with a "Gold · Live" chip, "Live in <Category> · earns you N coins every vote", Back to voting (under 70 it reads
#  "<photo> is live!"). The level pop no longer shows over the opening (it waits until the opening has closed) and
#  doesn't show again for a photo that just had the combined pop.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* onelive */' in s: sys.exit('onelive already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("    try { if (window.__msOwns && window.__msOwns(P)) { shut(); return; } } catch (e) {}\n    const nm = esc(P.nm || alName(P)), cn = CN(P.cat);",
  "    try { if (window.__msOwns && window.__msOwns(P)) { shut(); return; } } catch (e) {}\n    if (!solo && window.__lvCombo) { /* onelive */ const cn0 = CN(P.cat); shut(); setTimeout(() => { try { window.__lvCombo(P, cn0); } catch (e) {} }, 350); return; }\n    const nm = esc(P.nm || alName(P)), cn = CN(P.cat);")
R("const busy = () => $('#coach').classList.contains('on') || $('#sheet').classList.contains('on') || document.querySelector('.gm-pop') || (document.getElementById('fv') && document.getElementById('fv').offsetParent !== null);",
  "const busy = () => $('#coach').classList.contains('on') || $('#sheet').classList.contains('on') || document.querySelector('.gm-pop') || !!document.getElementById('fv'); /* onelive: wait while the opening is up at all */")
R("const q = (S.photos || []).find(x => x.id === id); if (!q || !q.s || q.s.total < v1) return; /* onepop */",
  "const q = (S.photos || []).find(x => x.id === id); if (!q || !q.s || q.s.total < v1) return; if ((window.__lvDone || {})[id] === L[0]) return; /* onelive */ /* onepop */")
R("  window.__lvPopTest = (v0, v1) =>",
  """  window.__lvCombo = (P, cn) => { /* onelive */ const q = (S.photos || []).find(x => x.id === P.id) || P; if (!q || !q.s) return; const L = LV(q.s.total), per = GAL.BASE * galMult(q.s.total), nm = esc(alName(q));
    window.__lvDone = window.__lvDone || {}; if (L) window.__lvDone[q.id] = L[0];
    const go2 = () => { try { go('judge'); renderJudge(); } catch (e) {} };
    celebrate({ src: q.src, score: q.s.total, title: L ? `${nm} is ${L[0]}!` : `${nm} is live!`, text: `Live in <b>${esc(String(cn || q.cat || ''))}</b> · earns you <b>${per} coins</b> every vote`, cta: 'Back to voting', onCta: go2, later: null });
    try { const b = document.querySelector('#coach .crbox'); b.classList.add('lvp', 'lvp-' + (L ? L[2] : 'gold')); const cr = b.querySelector('.cr-crown'); if (cr) cr.remove(); if (L) b.querySelector('.cr-photo').insertAdjacentHTML('beforeend', `<span class="lvp-md" aria-hidden="true">${L[1]}</span>`); b.querySelector('h2').insertAdjacentHTML('beforebegin', `<span class="lvp-k">${L ? L[0] + ' · Live' : 'Live'}</span>`); } catch (e) {} };
  window.__lvPopTest = (v0, v1) =>""")
open(p, 'w', encoding='utf-8').write(s); print('onelive ok')
