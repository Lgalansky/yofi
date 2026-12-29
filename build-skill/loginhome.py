"""Log in opens over the start page (Dec 30, 09:31, screenshot, "I clicked login and got this"). Runs last, after howstars.py.
usage: python3 loginhome.py in.html out.html
- "Log in" used to hide the start page and put a half-built Vote screen behind the box; closing the box left you stuck there. Now the start page stays (body.lgpeek shows only the box over it), closing the box returns to it, and the app opens only after logging in or creating an account. Sign-up from there is titled "Create your account" and lands on Vote, not the old 6-step tour."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* loginhome */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("$('#lOpen').onclick = () => { openApp(); if (!S.user) window.openLogin(); };", "$('#lOpen').onclick = () => { /* loginhome */ if (S.user) openApp(); else { document.body.classList.add('lgpeek'); window.openLogin(); } };")
R("const f = sheetAfter; sheetAfter = null; sheetLocked = false; if (f) f();\n}", "const f = sheetAfter; sheetAfter = null; sheetLocked = false; if (f) f();\n  if (document.body.classList.contains('lgpeek')) setTimeout(() => { if (!$('#sheet').classList.contains('on')) document.body.classList.remove('lgpeek'); }, 450);\n}")
R("function openApp() { $('#landing')", "function openApp() { document.body.classList.remove('lgpeek'); $('#landing')")
CSS = '''<style>/* loginhome: only the box shows over the start page */
html body.lgpeek{overflow:hidden!important}
html body.lgpeek #app#app{display:block!important;position:fixed!important;inset:0!important;z-index:2000!important;background:none!important;pointer-events:none!important}
html body.lgpeek #app#app #shell{background:none!important;box-shadow:none!important;height:100%!important}
html body.lgpeek #app#app #shell::before,html body.lgpeek #app#app #shell::after{display:none!important}
html body.lgpeek #app#app #shell>*:not(#sheet):not(#scrim){visibility:hidden!important}
html body.lgpeek #app#app #shell>*:not(#sheet):not(#scrim) *{visibility:hidden!important}
html body.lgpeek #app#app :is(#sheet,#scrim).on{pointer-events:auto!important}
</style>
'''
i = s.rfind('</body>'); assert i > 0; s = s[:i] + CSS + s[i:]
R("$('#lgNew').onclick = () => { closeSheet(); setTimeout(() => openSignup(() => {}, { locked: false }), 300); };", "const atHome = () => getComputedStyle($('#landing')).display !== 'none' && !$('#app').classList.contains('on');\n  $('#lgNew').onclick = () => { closeSheet(); const home = atHome(); setTimeout(() => { openSignup(() => { if (S.user && atHome()) { S.giftEn = true; S.giftAck = true; S.onboarded = true; S.tutDone = 1; save(); try { paintAvatar(); } catch (e) {} openApp(); go('judge'); } }, { locked: false }); const t = $('#sheetBody h2'); if (home && t && !S.photos.length) t.textContent = 'Create your account'; }, 300); };")
R("sheetLocked = false; closeSheet(); go('judge'); try { renderJudge(); } catch (e) {}\n    setTimeout(() => toast(`👋 Welcome back", "sheetLocked = false; closeSheet(); if (atHome()) openApp(); go('judge'); try { renderJudge(); } catch (e) {}\n    setTimeout(() => toast(`👋 Welcome back")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('loginhome ok')
