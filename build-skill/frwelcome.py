# frwelcome (Dec 19, user: "lead from the website to an initial pop with the $100 Free Roll" so new players have a goal):
# a brand-new player (or anyone arriving with #freeroll in the link, for the website's Free Roll button) first sees a
# prize pop: ribbon "Win $100 free today", the Free Roll tile art, one line, one blue "Start voting" button (free).
# Shown once per browser (localStorage yofi.frw.v1), except that #freeroll always shows it.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* frwelcome */' in s: sys.exit('frwelcome already applied')
A = "window.__crTest = () =>"
assert s.count(A) == 1
s = s.replace(A, "window.__celebrate = o => celebrate(o); " + A, 1)
B = "window.__frlTest = () => vfTile('frl');"
assert s.count(B) == 1
s = s.replace(B, B + " window.__FRL_IMG = () => FRL_IMG;", 1)
JS = r"""<script>/* frwelcome */
(() => {
  const K = 'yofi.frw.v1', hash = /#freeroll\b/i.test(location.hash);
  let seen = 0; try { seen = localStorage.getItem(K); } catch (e) {}
  let fresh = 0; try { const st = JSON.parse(localStorage.getItem('yofi.proto.v1') || 'null'); fresh = !st || !st.user; } catch (e) { fresh = 1; }
  if (!hash && (seen || !fresh)) return;
  let tries = 0;
  const show = () => { if (!window.__celebrate || !window.__FRL_IMG || !window.__FRL_IMG()) { if (tries++ < 40) setTimeout(show, 250); return; }
    const c = document.getElementById('coach'); if (c && c.classList.contains('on')) { if (tries++ < 40) setTimeout(show, 400); return; }
    try { localStorage.setItem(K, '1'); } catch (e) {}
    window.__celebrate({ src: window.__FRL_IMG(), score: '$100', title: 'Win $100 free today',
      text: 'Every day <b>$100 cash</b> goes to the best voters. Voting is free, so start now and earn your free entry.',
      cta: 'Start voting', onCta: () => {} });
    const fix = () => { try { const b = document.querySelector('#coach .crbox'); b.classList.add('frw'); const g = b.querySelector('#crGo'); if (g) { g.classList.remove('green', 'gold'); g.classList.add('blue'); } } catch (e) {} };
    fix(); [60, 250, 600].forEach(t => setTimeout(fix, t));  // free action: blue, even though the title says $100
    // the opening (#fv) sits above the app: lift the pop above it while it is open, then put it back
    const cc = document.getElementById('coach'), home = cc.parentElement, nx = cc.nextSibling;
    if (document.getElementById('fv')) { document.body.appendChild(cc); cc.classList.add('frw-top'); }
    const off = setInterval(() => { if (!cc.classList.contains('on')) { clearInterval(off); cc.classList.remove('frw-top'); if (cc.parentElement !== home) home.insertBefore(cc, nx); } }, 200);
    if (hash) try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {} };
  setTimeout(show, 900);
})();
</script>
<style>/* frwelcome */
#coach.frw-top{position:fixed!important;inset:0!important;z-index:2147483600!important}
#coach .crbox.frw .cr-score{display:none!important}
#coach .crbox.frw img{object-fit:contain!important;background:#0B1A48!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('frwelcome ok')
