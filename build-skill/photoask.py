# photoask (Dec 20, user: "We need to get prompted to enter a photo after the initial welcome bonus, as well as register.
#  We lost that too"): with the missions off (mission4), the opening's gift pop after the 5 welcome votes is the original
#  "Add your photo" again (+50 coins, Add my photo, Use a Yofi demo photo, Keep voting), which runs the photo flow
#  (Meet / score / improve) and then sign-up. Undoes nomisspop's hiding and missionflow's "Your first mission" restyle
#  of that pop while __msOff is set. After the welcome Improve a guest's main button reads "Enter my photo" and opens
#  sign-up ("Ready to compete!", 18+ tick, Apple/Google/email, Maybe later) instead of going straight back to voting.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* photoask */' in s: sys.exit('photoask already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("  setInterval(() => { try { const gp = [...document.querySelectorAll('#fv .fv-pop')].find(x => x.querySelector('#fvAdd') && !x.dataset.ms); if (!gp) return; gp.dataset.ms = 1;",
  "  setInterval(() => { try { if (window.__msOff) return; /* photoask */ const gp = [...document.querySelectorAll('#fv .fv-pop')].find(x => x.querySelector('#fvAdd') && !x.dataset.ms); if (!gp) return; gp.dataset.ms = 1;")
R("#fv .fv-pop:has(#fvAdd){visibility:hidden!important}", "html.ms-gifthide #fv .fv-pop:has(#fvAdd){visibility:hidden!important}")
# after the welcome Improve, a guest's main button is "Enter my photo" and opens sign-up (was "Back to voting", no sign-up)
A = "onUse: () => { /* backvote */ try { close(); }"
assert s.count(A) == 2; s = s.replace(A, "onUse: () => { /* photoask */ if (!S.user || S.user.guest) { signPop(); return; } try { close(); }")
B = "skipLabel: 'Enter original for free', useLabel: 'Back to voting' }"
assert s.count(B) == 2; s = s.replace(B, "skipLabel: 'Enter original for free', useLabel: (S.user && !S.user.guest) ? 'Back to voting' : 'Enter my photo' }")
open(p, 'w', encoding='utf-8').write(s); print('photoask ok')
