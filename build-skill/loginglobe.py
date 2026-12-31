"""The globe on every login (Dec 31, 14:16, Larry: "It should appear on login"). Runs after globefirst.py.
usage: python3 loginglobe.py in.html out.html
- Logging in (Apple, Google or email), creating an account from the Log in box, or tapping Log in on the start page while already signed in: the globe opens straight away, even if it already played that day. No voting screen in between.
- Opening the app while already signed in is still once a day. Nothing plays once the day's missions are complete."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* loginglobe */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("/* loginhome */ if (S.user) openApp();", "/* loginhome */ if (S.user) { openApp(); if (window.__jwKick) window.__jwKick(); }")
R("openApp(); go('judge'); try { renderJudge(); } catch (e) {}\n    setTimeout(() => toast(back ?", "openApp(); go('judge'); try { renderJudge(); } catch (e) {} /* loginglobe */ if (window.__jwKick) window.__jwKick();\n    setTimeout(() => toast(back ?")
R("if (S.user && S.jw !== DK() && !window.__qDemo) { const d = dy(), ok =", "if (S.user && (S.jw !== DK() || window.__jwNow) && !window.__qDemo) { const d = dy(), ok =")
R("if (Date.now() - jwC < (jwHad ? 300 : 700)) return; S.jw = DK();", "if (Date.now() - jwC < (window.__jwNow ? 0 : jwHad ? 300 : 700)) return; window.__jwNow = 0; S.jw = DK();")
R("    window.__jwIntro = go => {", "    window.__jwKick = () => { window.__jwNow = 1; jwC = 1; try { jwTick(); } catch (e) {} };\n    window.__jwIntro = go => {")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('loginglobe ok')
