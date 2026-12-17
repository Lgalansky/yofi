# Skill preview: voting after sign-up as smooth as before it (Dec 17, user: "why is voting pre sign-up smoother?").
# Cause: an observer on the whole app re-measured and re-sized every photo on the page (getComputedStyle +
# style writes = forced layout) on EVERY change anywhere in the app: each vote, each coin flying, each timer
# tick on the Photo Bank. Before sign-up the voting screen sits outside the app, so it never ran.
# In a profile of 8 votes this took ~3.7 s of main-thread time and caused 50-200 ms freezes on each vote.
#  - The observer now runs at most once per animation frame (batched), not once per change.
#  - A photo already fitted for its current picture is skipped (refitted only when its picture changes or the
#    window is resized).
#  - The coin counter "bumps" on every 4th flying coin and the last one (was every coin, each forcing a layout).
#  - The coin counter text is written once per frame while coins land (was once per coin).
#  - The special photo tile only moves its overlay when the photo moved (was 4 style writes every frame).
#  - (Photo Bank bar: the title width is measured once per change, and the Vote tab style is no longer rewritten
#    every 200 ms; those fixes live in photobank.py.)
# Still heavy: the page carries ~1.7 MB of CSS (~17,800 rules, 79 :has() selectors) from earlier prototype
# versions, so every style recalc is slow. A dead-CSS cleanup would be the next big win.
# Usage: python3 build-skill/smooth.py in.html out.html   (preview: after levelgate.py)
import sys
src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* smooth */' in s: sys.exit('smooth already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a)); s = s.replace(a, b)
R("new MutationObserver(() => { fitPhotos(); syncSwp(); paintReady(); }).observe(document.getElementById('app'), { childList: true, subtree: true });",
  "/* smooth */ let FIT_RAF = 0; new MutationObserver(() => { if (FIT_RAF) return; FIT_RAF = requestAnimationFrame(() => { FIT_RAF = 0; fitPhotos(); syncSwp(); paintReady(); }); }).observe(document.getElementById('app'), { childList: true, subtree: true });\n"
  "addEventListener('resize', () => { document.querySelectorAll('.hero-photo > img[data-fitd]').forEach(im => { delete im.dataset.fitd; const b = im.parentElement; if (b) delete b.dataset.h; }); fitPhotos(); });")
R("(root || document).querySelectorAll('.hero-photo > img:not(.fitbg)').forEach(im => {\n    const box = im.parentElement;\n    const shape = () => { if (!im.naturalWidth) return;",
  "(root || document).querySelectorAll('.hero-photo > img:not(.fitbg)').forEach(im => {\n    const box = im.parentElement; if (im.dataset.fitd && im.dataset.fitd === im.src.slice(-64) && im.classList.contains('fitfg')) return;\n    const shape = () => { if (!im.naturalWidth) return; im.dataset.fitd = im.src.slice(-64);")
R("pill.classList.remove('bump'); void pill.offsetWidth; pill.classList.add('bump');",
  "if (arrived % 4 === 0 || arrived >= count) { pill.classList.remove('bump'); void pill.offsetWidth; pill.classList.add('bump'); }", 2)
# special photo tile: only move the overlay when the photo actually moved (it rewrote 4 styles every frame)
R("put = (n, r) => { n.style.left = r.x + 'px'; n.style.top = r.y + 'px'; n.style.width = r.w + 'px'; n.style.height = r.h + 'px'; };",
  "put = (n, r) => { const k = r.x + ',' + r.y + ',' + r.w + ',' + r.h; if (n.dataset.pk === k) return; n.dataset.pk = k; n.style.left = r.x + 'px'; n.style.top = r.y + 'px'; n.style.width = r.w + 'px'; n.style.height = r.h + 'px'; };")
# coin counter: write the number once per frame while coins land (was once per coin, each a full style recalc)
R("shownGems = v; $('#gemNum').textContent = v.toLocaleString(); $('#gemNum2').textContent = v.toLocaleString();",
  "shownGems = v; window.__gnV = v; if (!window.__gnR) window.__gnR = requestAnimationFrame(() => { window.__gnR = 0; const t = window.__gnV.toLocaleString(); const a = $('#gemNum'), b = $('#gemNum2'); if (a && a.textContent !== t) a.textContent = t; if (b && b.textContent !== t) b.textContent = t; });")
R("num.textContent = fmt(arrived >= count ? end : base + amt * arrived / count);",
  "{ const nv = fmt(arrived >= count ? end : base + amt * arrived / count); num.__nv = nv; if (!num.__nr) num.__nr = requestAnimationFrame(() => { num.__nr = 0; if (num.textContent !== num.__nv) num.textContent = num.__nv; }); }")
open(out, 'w').write(s); print('smooth applied ->', out)
