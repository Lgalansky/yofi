# onboardcopy (Dec 19, user signed off the before/proposed boards, with the Free Roll won by the most-voted photos):
#  1. Website (the old "From camera roll to cash" steps are hidden too): headline "Vote on photos. Win real cash.", line "Add your photo: it earns you coins every time someone
#     votes for it.", and the jackpot strip is replaced by "How Yofi pays you" (1 Vote for free, 2 Add your photo,
#     3 Win cash).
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
    const w = l.querySelector('.ca-win'); if (w && !w.querySelector('.oc-h')) {
      const st = [['🗳️', 'Vote for free', 'Earn coins on every vote.'], ['📸', 'Add your photo', 'It earns you coins every time someone votes for it.'], ['💵', 'Win cash', 'Today’s top photos share $100 at 8 PM. Gold photos unlock cash duels.']];
      w.innerHTML = '<h2 class="oc-h">How Yofi pays you</h2>' + st.map((r, i) => `<div class="oc-st"><span class="oc-ic">${r[0]}</span><div><b>${i + 1}. ${r[1]}</b><span>${r[2]}</span></div></div>`).join('');
      [...w.parentElement.children].forEach(x => { if (x !== w && /jackpot|Jackpot|Pays at midnight/.test(x.textContent || '')) x.style.display = 'none'; }); }
    [...l.querySelectorAll('h2')].forEach(h2 => { if (/From camera roll to cash/.test(h2.textContent)) { const sec = h2.closest('.cs') || h2.parentElement; if (sec && !sec.contains(w)) sec.style.display = 'none'; } }); }
  document.querySelectorAll('.stl-how:not([data-oc])').forEach(hw => { hw.dataset.oc = 1;
    let box = hw.parentElement, nm = ''; while (box && !nm) { const m = (box.textContent || '').match(/(\S[^\n]*?) is live!/); if (m) nm = m[1].trim(); box = box.parentElement; } nm = nm || 'Your photo';
    hw.innerHTML = `<div class="oc-how"><b class="oc-ht">How ${nm} earns for you</b>${[['🪙', `<b>Every vote ${nm} gets earns you coins</b>: 5 now, 10 at Gold (70).`], ['🐾', `<b>Rivals can grab ${nm}</b> for 48 hours and take its coins. A Guard Dog chases them off.`], ['💵', '<b>Win cash</b>: today’s top photos share $100 at 8 PM, and Gold photos unlock cash duels.']].map(r => `<div class="oc-hr"><span>${r[0]}</span><span>${r[1]}</span></div>`).join('')}</div>`; });
} catch (e) {} }, 300);
</script>
<style>/* onboardcopy */
#landing .ca-win .oc-h{font:900 26px Fraunces,serif;color:#14213D;text-align:center;margin:18px 0 12px}
#landing .ca-win .oc-st{display:flex;gap:12px;align-items:center;background:#FFFCF4;border-radius:18px;padding:12px 14px;margin:0 16px 10px;box-shadow:inset 0 0 0 2px #EFE2C6;text-align:left}
#landing .ca-win .oc-ic{flex:none;width:44px;height:44px;border-radius:50%;background:#2D4E86;display:grid;place-items:center;font-size:22px}
#landing .ca-win .oc-st b{display:block;font:900 18px Fraunces,serif;color:#14213D}
#landing .ca-win .oc-st span{font:700 14px/1.35 'Nunito Sans',sans-serif;color:#3B3330}
.stl-how .oc-how{text-align:left;background:#FFFCF4;border-radius:18px;padding:12px 14px;box-shadow:inset 0 0 0 2px #EFE2C6;margin-top:4px}
.stl-how .oc-ht{display:block;text-align:center;font:900 18px Fraunces,serif;color:#14213D;margin-bottom:6px}
.stl-how .oc-hr{display:flex;gap:10px;align-items:flex-start;padding:6px 0;border-top:1px solid #EFE2C6;font:700 14px/1.35 'Nunito Sans',sans-serif;color:#3B3330}
.stl-how .oc-hr > span:first-child{font-size:20px;line-height:1.1}
#coach .crbox:has(.oc-how) .stl-ph img, #coach .crbox:has(.oc-how) .cr-ph img{max-height:150px}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('onboardcopy ok')
