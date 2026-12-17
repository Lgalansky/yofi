# Skill preview (Dec 17, user: "When a photo improved to 70 80 or 90, show congratulations pop").
#  - When the player keeps an improved photo ("Use improved photo" / "Enter improved photo") that crossed 70, 80
#    or 90, a celebration pop opens: confetti, the photo with its new score, a big level medal (🥇 Gold,
#    💎 Diamond, 👑 Elite), "<Milo> is Gold!" and one line with what it gets: "Now earns you 10 coins every vote"
#    (+ "· safe from raids" at 90). Navy "Back to voting", link "Keep improving" (not at Elite: nothing left to unlock).
#  - "Keep original" shows no pop. The pop waits until no other pop or sheet is open (e.g. the new-gallery pop
#    when 4 photos reach 70, or sign-up in the welcome flow).
#  - Level names match the rest of the app: the Improve screen said "Platinum" at 90, the Photo Bank and coin table
#    say "Elite"; Improve now says Elite too.
# Usage: python3 build-skill/lvpop.py in.html out.html   (preview: after raidlist.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* lvpop */' in s: sys.exit('lvpop already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:70])
    s = s.replace(a, b)
# hook the keep button of the glow-up result
R("st.querySelector('#i3Use').onclick = () => { if (IM3CTX) {",
  "st.querySelector('#i3Use').onclick = () => { if (up && window.__lvPop) window.__lvPop(p, v0, v1); if (IM3CTX) {")
# Elite, not Platinum, on the Improve screens
R("LV: { 70: 'Gold', 80: 'Diamond', 90: 'Platinum' } };", "LV: { 70: 'Gold', 80: 'Diamond', 90: 'Elite' } };")
R("${t1} unlocked!<i class=\"im3-st\">✦</i>` : next ? `${next - v1} point${next - v1 === 1 ? '' : 's'} to ${IM3.LV[next]}` : 'Platinum · top level';",
  "${t1 === 'Platinum' ? 'Elite' : t1} unlocked!<i class=\"im3-st\">✦</i>` : next ? `${next - v1} point${next - v1 === 1 ? '' : 's'} to ${IM3.LV[next]}` : 'Elite · top level';")
a = "  shownGems = S.gems;\n})();\n})();"
JS = r'''
/* lvpop: congratulations when a photo reaches Gold (70), Diamond (80) or Elite (90) */
(() => {
  const LV = v => v >= 90 ? ['Elite', '👑', 'elite'] : v >= 80 ? ['Diamond', '💎', 'diamond'] : v >= 70 ? ['Gold', '🥇', 'gold'] : null;
  const busy = () => $('#coach').classList.contains('on') || $('#sheet').classList.contains('on') || document.querySelector('.gm-pop') || (document.getElementById('fv') && document.getElementById('fv').offsetParent !== null);
  window.__lvPop = (p, v0, v1) => { const L = LV(v1); if (!L || (LV(v0) || [])[0] === L[0]) return; const id = p.id;
    const show = () => { if (busy()) { setTimeout(show, 600); return; } const q = (S.photos || []).find(x => x.id === id); if (!q || !q.s || q.s.total < v1) return;
      const per = GAL.BASE * galMult(q.s.total), nm = esc(alName(q));
      celebrate({ src: q.src, score: q.s.total, title: `<i class="lvp-nm">${nm}</i> is ${L[0]}!`, text: `Now earns you <b>${per} coins</b> every vote${q.s.total >= 90 ? ' · safe from raids' : ''}`,
        cta: 'Back to voting', onCta: () => { try { go('judge'); renderJudge(); } catch (e) {} }, later: q.s.total < 90 ? 'Keep improving' : null });
      try { const b = document.querySelector('#coach .crbox'); b.classList.add('lvp', 'lvp-' + L[2]); b.querySelector('.cr-crown').remove(); b.querySelector('.cr-photo').insertAdjacentHTML('beforeend', `<span class="lvp-md" aria-hidden="true">${L[1]}</span>`); b.querySelector('h2').insertAdjacentHTML('beforebegin', `<span class="lvp-k">${L[0]} unlocked</span>`); } catch (e) {} };
    setTimeout(show, 700); };
  window.__lvPopTest = (v0, v1) => { const p = (S.photos || []).find(x => x.s && !x.card); if (!p) return; p.s.total = v1; save(); window.__lvPop(p, v0, v1); }; // test hook
})();
'''
R(a, JS + a)
CSS = """<style>/* lvpop */
html body #coach .crbox.lvp .cr-photo{position:relative;overflow:visible}
html body #coach .crbox.lvp .lvp-md{position:absolute;left:-18px;bottom:-14px;width:64px;height:64px;border-radius:50%;display:grid;place-items:center;font-size:2.2rem;background:radial-gradient(circle at 35% 30%,#FFF6C8,#F2C14E 60%,#C98A12);box-shadow:0 0 0 4px #fff,0 6px 14px rgba(120,80,0,.35);animation:lvpIn .7s cubic-bezier(.3,1.7,.5,1) .2s both}
html body #coach .crbox.lvp-diamond .lvp-md{background:radial-gradient(circle at 35% 30%,#F1FBFF,#9FD8F2 60%,#4A9CC8)}
html body #coach .crbox.lvp-elite .lvp-md{background:radial-gradient(circle at 35% 30%,#F6EEFF,#C9A6F2 60%,#7B4FC4)}
@keyframes lvpIn{0%{transform:scale(0) rotate(-40deg)}100%{transform:scale(1) rotate(0)}}
html body #coach .crbox.lvp .lvp-k{display:inline-block;margin:14px auto 0;padding:4px 14px;border-radius:99px;background:#2D4E86;color:#fff;font:900 .85rem 'Nunito Sans',sans-serif;letter-spacing:.02em}
html body #coach .crbox.lvp h2{margin-top:6px!important}
html body #coach .crbox.lvp .lvp-nm{font-style:italic;color:#8E2530}
html body #coach .crbox.lvp .bt-cta{background:linear-gradient(180deg,#3E66B0,#2D4E86)!important;box-shadow:0 4px 0 #1C3563!important;color:#fff!important}
@media (prefers-reduced-motion:reduce){html body #coach .crbox.lvp .lvp-md{animation:none}}
</style>
"""
i = s.rfind('</body>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('lvpop ok')
