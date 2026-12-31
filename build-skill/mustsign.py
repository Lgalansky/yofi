"""Signing up is required after the 5 free votes (Dec 31, 22:45, Larry: "Remove that", the guest skip). Runs after globeafter.py.
usage: python3 mustsign.py in.html out.html
- The sign-up screen has no "Keep voting as a guest" / "without signing up" link and no X.
- No way round it: closing a photo page, reloading, or a guest saved from before all lead back to it. Someone who has not used their 5 free votes gets those first.
- A photo already scored is kept: the screen says "Enter <photo> for free".
- The welcome gift is paid once, also for people who start with a photo and then choose "Vote first instead"."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* mustsign */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("""      <button type="button" class="lk" id="fvLater">${V ? 'Keep voting as a guest' : 'Keep voting without signing up'}</button><small""", "      <small")
i = s.index("function signPop() {"); x = '      <button type="button" class="x" data-x aria-label="Close">✕</button>\n'; j = s.index(x, i); assert j - i < 1500, j - i; s = s[:j] + s[j + len(x):]
R("    d.querySelector('[data-x]').onclick = () => later();\n    d.querySelectorAll('.fv-sso')", "    d.querySelectorAll('.fv-sso')")
R("    d.querySelector('#fvLater').onclick = later;\n", "")
R("  function close(toVote) {\n    if (root) root.remove(); root = null; document.documentElement.classList.remove('fv-on');\n", """  /* mustsign */ const signed = () => !!(S.user && !S.user.guest);
  function gate() { const ph = (S.photos || []).find(x => x.s && !x.card) || null, free = !ph && (S.fvV || 0) < GOAL && (S.votes || 0) < GOAL; start(); if (!free) { P = ph; signPop(); } }
  setInterval(() => { try { if (signed() || root) return; const l = document.getElementById('landing'), a = document.getElementById('app'); if (!a || !a.classList.contains('on') || (l && l.getClientRects().length) || document.querySelector('#flow.on, #sheet.on, #coach.on')) return; gate(); } catch (e) {} }, 150);
  function close(toVote) {
    if (root) root.remove(); root = null; document.documentElement.classList.remove('fv-on'); if (!signed()) { gate(); return; }
""")
R("busy = true; S.gems = (S.gems || 0) + GIFT; S.fvStage = 'gift';", "busy = true; if (!S.fvGift) S.gems = (S.gems || 0) + GIFT; S.fvGift = 1; S.fvStage = 'gift';")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('mustsign ok')
