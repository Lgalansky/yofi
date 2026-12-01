# Skill preview: a real "Log in" screen (user report: logging in "was not loading properly").
#  Before: "Log in" on the landing page, for a browser with no saved player, opened the sign-up form titled "Save your
#  photo and coins" (with no photo yet), and its "Later" left a guest on Vote.
#  Now it opens "Welcome back": one field (username or email) and a navy "Log in" button, plus "New here? Create
#  account" (the usual sign-up). Logging in drops you on Vote with your name in the avatar.
#  SIMULATED: the prototype has no server, so there is no password check and a player's photos and coins live in the
#  browser they played in (and the test page and live link keep separate saves). Logging in on a new browser starts
#  with an empty collection under that name.
# Usage: python3 build-skill/login.py in.html out.html  (run after landjp.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("$('#lOpen').onclick = () => { openApp(); if (!S.user) openSignup(() => {}, { locked: false }); };",
  "$('#lOpen').onclick = () => { openApp(); if (!S.user) window.openLogin(); };")
JS = r'''
// ---- "Log in": welcome back, one field ----
window.openLogin = function () {
  openSheet(`<div class="lgn"><h2>Welcome back</h2><p class="sub">Log in to carry on voting.</p>
    <label class="field">Username or email<input id="lgId" autocomplete="username" placeholder="e.g. goldenhourgreg" maxlength="60"></label><p class="err" id="lgErr"></p>
    <button class="btn block" id="lgGo">Log in</button>
    <div style="text-align:center"><button class="link" id="lgNew">New here? Create account</button></div></div>`, { locked: false });
  setTimeout(() => $('#lgId') && $('#lgId').focus({ preventScroll: true }), 350);
  $('#lgNew').onclick = () => { closeSheet(); setTimeout(() => openSignup(() => {}, { locked: false }), 300); };
  $('#lgGo').onclick = () => { const v = $('#lgId').value.trim().replace(/^@/, ''), mail = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
    const h = mail ? v.split('@')[0].replace(/[^a-zA-Z0-9._]/g, '').slice(0, 24) : v;
    if (!mail && !/^[a-zA-Z0-9._]{3,24}$/.test(v)) { $('#lgErr').textContent = 'Enter your username or the email you signed up with.'; return; }
    if (h.length < 3) { $('#lgErr').textContent = 'Enter your username or the email you signed up with.'; return; }
    S.user = { h, em: mail ? v : '' }; S.giftEn = true; S.giftAck = true; S.onboarded = true; S.tutDone = 1; save();
    try { paintAvatar(); } catch (e) {} sheetLocked = false; closeSheet(); go('judge'); try { renderJudge(); } catch (e) {}
    setTimeout(() => toast(`👋 Welcome back, @${h}`), 350); };
  $('#lgId').addEventListener('keydown', e => { if (e.key === 'Enter') $('#lgGo').click(); });
};
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
.lgn h2{margin-bottom:4px}.lgn .sub{margin-bottom:14px}
.lgn #lgGo{background:#2D4E86}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('login ok')
