"""The New Photo Daily Free Roll opens straight after registration (Dec 31, 12:05, Larry: "We need the daily free roll pop straight after reg"). Runs after everyday.py.
usage: python3 afterreg.py in.html out.html
- Someone who registers without a photo in today's Free Roll lands on voting with the Free Roll page open. Once, right after signing up; closing it goes on to voting. Not shown to people who skip signing up.
- If they close it, the mission asks at its normal time. The old asks in between stay gone."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* afterreg */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
R("function photoGate() {", "/* afterreg */ function photoGate(reg) {")
R("const skip = () => { window.__askPhoto(0, 15); close(); };", "const skip = () => { window.__askPhoto(0, 15); close(); if (reg) { let k = 0; const iv = setInterval(() => { try { if (++k > 40 || (window.__frIn && window.__frIn())) { clearInterval(iv); return; } if (document.querySelector('#fv, #dp, #coach.on, #sheet.on, #flow.on, .dlv-o') || !S.user || S.user.guest) return; clearInterval(iv); window.__frPage(); } catch (e) { clearInterval(iv); } }, 150); } };")
R("if (!P) { save(); try { paintAvatar(); } catch (e) {} photoGate(); return; }", "if (!P) { save(); try { paintAvatar(); } catch (e) {} photoGate(1); return; }")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('afterreg ok')
