# shieldquiet (Jan 2 2027, 08:25, Larry, screenshot of "You got a shield!": "This popped up late and after I got another pop"). Runs after bankcalm.py.
#  Cause: a random shield from the reels, 5 votes after the Shield mission. Its pop waits for whatever is open (raidguard.py), so it came late and on top of another one.
#  - A shield from the reels has no pop. The three shields and the label over the reels say it: "Shield won! 2 of 3".
#  - No random shield within 30 votes of the last one (mission or reels), when the Shield mission is next, or with 3 already (`S.shAt`).
#  Landing three guard dogs with a photo to protect still opens Guard, as designed.
#  usage: python3 shieldquiet.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
a = s.index("window.__spPay = (kind, n) => {"); a = s.index("setTimeout(() => { t.remove(); try { const m = Math.min(VF_MAXSH", a); z = s.index("}, 1400);", a) + len("}, 1400);"); assert z - a < 1100 and 'You got a shield!' in s[a:z]
s = s[:a] + "/* shieldquiet */ setTimeout(() => t.remove(), 1400);" + s[z:]
i = s.index("window.__spPay = (kind, n) => {"); k = "S.shields = Math.min(VF_MAXSH, (S.shields || 0) + 1); save();"; j = s.index(k, i); assert j - i < 2500
s = s[:j] + "S.shAt = S.votes || 0; " + s[j:]
R("shield: 'Shield!', steal: 'Photo Grab!' }[sp.k]", "shield: `Shield won! ${Math.min(3, (S.shields || 0) + (S.photos || []).filter(p => p.shield).length + 1)} of 3`, steal: 'Photo Grab!' }[sp.k]")
R("window.__shWonTest = () => { S.shields = (S.shields || 0) + 1;", "window.__shWonTest = () => { S.shAt = S.votes || 0; S.shields = (S.shields || 0) + 1;")
R("S.vfLastN = vn; S.rlSp = { k: kind,", "if (kind === 'shield' && !window.__vfForce) { const d = S.mr && S.mr.dy, n = (S.shields || 0) + (S.photos || []).filter(p => p.shield).length; if (n >= VF_MAXSH || (S.shAt != null && (S.votes || 0) - S.shAt < 30) || (d && !d.fin && d.L && d.L[d.i] === 'shield')) return; } S.vfLastN = vn; S.rlSp = { k: kind,")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('shieldquiet ok')
