# onboardcopy (Dec 19, user signed off the before/proposed boards, with the Free Roll won by the most-voted photos):
#  1. Website (the old "From camera roll to cash" steps are hidden too): headline "Vote on photos. Win real cash.", line "Add your photo: it earns you coins every time someone
#     votes for it.", and the jackpot strip is replaced by "How Yofi pays you" (1 Vote for free, 2 Add your photo,
#     3 Win cash), placed above "Today's jackpots" (kept, user: the home page must be fun). Update: a hero of two
#     sample photos head to head (VS, "🏆 $100 today", "Which is better?") sits above the main button; tapping it starts.
#  2. Photo prompt after the five opening votes: ribbon "Add your photo", "Your photo earns you coins every time someone
#     votes for it, and today's top photos win cash.", button "Add my photo"; the "stays on this device" note is gone.
#  3. "<Photo> is live!": How it works is open by default as "How <photo> earns for you" (coins per vote, grabs and
#     Guard Dogs, cash) instead of the coins-per-level table.
#  4. Mission card Free Roll line shows both steps: "📸 ✓ · 19/50 votes" (📸 + when no photo is entered today).
# Runs after frrules.py.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* onboardcopy */' in s: sys.exit('onboardcopy already applied')
R = [
 ("const t = 'Your first frame is open!';", "const t = 'Add your photo';"),
 ("<h2>Your first<br>frame is open!</h2>\n      <p>Choose a photo to see its score and try a touch-up.</p>", "<h2>Add your photo</h2>\n      <p>Your photo earns you coins every time someone votes for it, and today’s top photos win cash.</p>"),
 ("</svg> Choose a photo</button>\n      <button class=\"fv-sec\" id=\"fvMilo\">", "</svg> Add my photo</button>\n      <button class=\"fv-sec\" id=\"fvMilo\">"),
 ("<small>Your photos stay on this device.</small>`);", "`);"),
 ("Vote on photos. Win your share of $100 every day.", "Add your photo: it earns you coins every time someone votes for it."),
 ("window.__frlTest = () => vfTile('frl');", "window.__frlTest = () => vfTile('frl'); window.__frIn = () => !!(S && S.frEntry && S.frEntry.d === new Date().toDateString());"),
 ("t = ok ? 'Votes done ✓' : n + '/50 votes';", "t = (window.__frIn && window.__frIn() ? '📸 1/1 · ' : '📸 0/1 · ') + '🗳️ ' + n + '/50';"),
]
for a, b in R:
    assert s.count(a) >= 1, a[:60]; s = s.replace(a, b)
JS = r"""<script>/* onboardcopy */
setInterval(() => { try {
  const l = document.getElementById('landing');
  if (l && getComputedStyle(l).display !== 'none') {
    const h = l.querySelector('h1'); if (h && !h.dataset.oc) { h.dataset.oc = 1; h.innerHTML = 'Vote on photos.<br>Win real cash.'; }
    const w = l.querySelector('.ca-win');
    if (w && !l.querySelector('.oc-pay')) {
      const st = [['🗳️', 'Vote for free', 'Earn coins on every vote.'], ['📸', 'Add your photo', 'It earns you coins every time someone votes for it.'], ['💵', 'Win cash', 'Today’s top photos share $100 at 8 PM. Gold photos unlock cash duels and jackpots.']];
      const d = document.createElement('div'); d.className = 'oc-pay';
      d.innerHTML = '<h2 class="oc-h">How Yofi pays you</h2>' + st.map((r, i) => `<div class="oc-st"><span class="oc-ic">${r[0]}</span><div><b>${i + 1}. ${r[1]}</b><span>${r[2]}</span></div></div>`).join('');
      w.before(d); }
    // hero: two photos head to head, like the vote screen, with the $100 badge (fun first look)
    const go = l.querySelector('#fvEarn'), sm = [...l.querySelectorAll('.ob-smp img')].map(i => i.src).filter(Boolean);
    if (go && sm.length >= 2 && !l.querySelector('.oc-hero')) { const hz = document.createElement('div'); hz.className = 'oc-hero';
      hz.innerHTML = `<span class="oc-ph a"><img src="${sm[0]}" alt=""></span><span class="oc-vs">VS</span><span class="oc-ph b"><img src="${sm[1]}" alt=""></span><span class="oc-bdg">🏆 $100 today</span><span class="oc-tap">Which is better?</span>`;
      hz.onclick = () => go.click(); go.before(hz); }
    [...l.querySelectorAll('h2')].forEach(h2 => { if (/From camera roll to cash/.test(h2.textContent)) { const sec = h2.closest('.cs') || h2.parentElement; if (sec && !sec.contains(w)) sec.style.display = 'none'; } }); }
  document.querySelectorAll('.stl-how:not([data-oc])').forEach(hw => { hw.dataset.oc = 1;
    let box = hw.parentElement, nm = ''; while (box && !nm) { const m = (box.textContent || '').match(/(\S[^\n]*?) is live!/); if (m) nm = m[1].trim(); box = box.parentElement; } nm = nm || 'Your photo';
    hw.innerHTML = `<div class="oc-how"><b class="oc-ht">How ${nm} earns for you</b>${[['🪙', `<b>Every vote ${nm} gets earns you coins</b>: 5 now, 10 at Gold (70).`], ['🐾', `<b>Rivals can grab ${nm}</b> for 48 hours and take its coins. A Guard Dog chases them off.`], ['💵', '<b>Win cash</b>: today’s top photos share $100 at 8 PM, and Gold photos unlock cash duels.']].map(r => `<div class="oc-hr"><span>${r[0]}</span><span>${r[1]}</span></div>`).join('')}</div>`; });
} catch (e) {} }, 300);
</script>
<style>/* onboardcopy */
#landing .oc-pay .oc-h{font:900 26px Fraunces,serif;color:#14213D;text-align:center;margin:18px 0 12px}
#landing .oc-pay .oc-st{display:flex;gap:12px;align-items:center;background:#FFFCF4;border-radius:18px;padding:12px 14px;margin:0 16px 10px;box-shadow:inset 0 0 0 2px #EFE2C6;text-align:left}
#landing .oc-pay .oc-ic{flex:none;width:44px;height:44px;border-radius:50%;background:#2D4E86;display:grid;place-items:center;font-size:22px}
#landing .oc-pay .oc-st b{display:block;font:900 18px Fraunces,serif;color:#14213D}
#landing .oc-pay .oc-st span{font:700 14px/1.35 'Nunito Sans',sans-serif;color:#3B3330}
.stl-how .oc-how{text-align:left;background:#FFFCF4;border-radius:18px;padding:12px 14px;box-shadow:inset 0 0 0 2px #EFE2C6;margin-top:4px}
.stl-how .oc-ht{display:block;text-align:center;font:900 18px Fraunces,serif;color:#14213D;margin-bottom:6px}
.stl-how .oc-hr{display:flex;gap:10px;align-items:flex-start;padding:6px 0;border-top:1px solid #EFE2C6;font:700 14px/1.35 'Nunito Sans',sans-serif;color:#3B3330}
.stl-how .oc-hr > span:first-child{font-size:20px;line-height:1.1}
#coach .crbox:has(.oc-how) .stl-ph img, #coach .crbox:has(.oc-how) .cr-ph img{max-height:150px}
#landing .oc-hero{position:relative;display:flex;justify-content:center;align-items:center;gap:0;margin:14px auto 6px;height:210px;cursor:pointer}
#landing .oc-ph{width:150px;height:190px;border-radius:18px;padding:5px;background:#fff;box-shadow:0 12px 24px -10px rgba(20,33,61,.45);overflow:hidden}
#landing .oc-ph img{width:100%;height:100%;object-fit:cover;border-radius:14px;display:block}
#landing .oc-ph.a{transform:rotate(-6deg) translateX(10px)}
#landing .oc-ph.b{transform:rotate(5deg) translateX(-10px)}
#landing .oc-vs{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:50px;height:50px;border-radius:50%;background:#EE5A45;color:#fff;display:grid;place-items:center;font:900 italic 18px 'Nunito Sans',sans-serif;box-shadow:0 0 0 4px #fff,0 6px 14px rgba(0,0,0,.25);z-index:2}
#landing .oc-bdg{position:absolute;top:-6px;right:14px;padding:6px 12px;border-radius:999px;background:linear-gradient(#FFE38A,#E9B23A);color:#3A2400;font:900 14px 'Nunito Sans',sans-serif;box-shadow:0 4px 10px rgba(0,0,0,.2);transform:rotate(6deg);z-index:3}
#landing .oc-tap{position:absolute;bottom:-4px;left:50%;transform:translateX(-50%);padding:6px 14px;border-radius:999px;background:#fff;color:#14213D;font:900 14px 'Nunito Sans',sans-serif;box-shadow:0 4px 12px rgba(0,0,0,.18);white-space:nowrap;z-index:3}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('onboardcopy ok')
