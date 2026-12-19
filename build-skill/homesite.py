# homesite (Dec 19, user: "we used to start at the 'website', the homemade one; use that" and "lead from the website to the
# initial pop with the $100 Free Roll"): new players open on the landing page again instead of straight into voting.
# Its main button is "Win $100 free today": it opens the Free Roll pop ("Vote 100 times today for your free entry"),
# whose blue "Start voting" starts the opening's five votes. "Choose your photo" stays as the second option.
# The pop no longer opens by itself for new players; links ending #freeroll still open it straight away.
# Runs after frwelcome.py.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* homesite */' in s: sys.exit('homesite already applied')
A = "  if (isNew()) start(); else"
assert s.count(A) == 1
s = s.replace(A, "  window.__fvEarn = () => earn(); /* homesite: new players start on the landing page */ if (false && isNew()) start(); else", 1)
# frwelcome: only from the button or a #freeroll link; new wording; Start voting starts the opening
F0 = "  if (!hash && (seen || !fresh)) return;"
assert s.count(F0) == 1
s = s.replace(F0, "", 1)
F3 = "  setTimeout(show, 900);\n})();\n</script>\n<style>/* frwelcome */"
assert s.count(F3) == 1
s = s.replace(F3, "  window.__frWelcome = () => { tries = 0; show(); };\n  if (hash) setTimeout(show, 900);\n})();\n</script>\n<style>/* frwelcome */", 1)
F1 = "text: 'Every day <b>$100 cash</b> goes to the best voters. Voting is free, so start now and earn your free entry.',\n      cta: 'Start voting', onCta: () => {} });"
assert s.count(F1) == 1
s = s.replace(F1, "text: 'Every day <b>$100 cash</b> goes to the best voters. Vote 100 times today for your free entry.',\n      cta: 'Start voting', onCta: () => { try { if (document.getElementById('landing') && getComputedStyle(document.getElementById('landing')).display !== 'none' && window.__fvEarn) window.__fvEarn(); } catch (e) {} } });", 1)
F2 = "    if (document.getElementById('fv')) { document.body.appendChild(cc); cc.classList.add('frw-top'); }"
assert s.count(F2) == 1
s = s.replace(F2, "    document.body.appendChild(cc); cc.classList.add('frw-top');", 1)
# move "let tries" above the helper (it is declared before show already); landing button
JS = r"""<script>/* homesite */
setInterval(() => { try { const l = document.getElementById('landing'); if (!l || getComputedStyle(l).display === 'none') return;
  const b = l.querySelector('#fvEarn'); if (!b || b.dataset.hs) return; b.dataset.hs = 1;
  b.innerHTML = '<span aria-hidden="true">🏆</span> Win $100 free today';
  b.onclick = e => { e.preventDefault(); if (window.__frWelcome) window.__frWelcome(); }; } catch (e) {} }, 300);
</script>
"""
k = s.rfind('</body>'); s = s[:k] + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('homesite ok')
