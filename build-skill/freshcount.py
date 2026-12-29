"""Accuracy counts from the first vote after a restart (Dec 29, 11:05, "I selected 20 wrong ones in a row and accuracy did not show again"; also 10:12). Runs last, after nostreak.py.
usage: python3 freshcount.py in.html out.html
- Inside the Claude app the page can't reload, so "Start again" resets in place. The accuracy counter kept the old player's vote total and ignored the new player's votes until they passed it. Special reel wins, the wait between pops and card packs had the same fault. All of them now start over when the total goes back.
- The meter could also stay invisible if accuracy fell again while it was fading out."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* freshcount */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("setInterval(() => { const n = S.eyeN || 0; if (n > JG_SEEN) {", "setInterval(() => { const n = S.eyeN || 0; /* freshcount */ if (n < JG_SEEN) { JG_SEEN = n; JG_OK = S.eyeOk || 0; } if (n > JG_SEEN) {")
R("setInterval(() => { try { const n = S.eyeN || 0; if (n <= VF_N) {", "setInterval(() => { try { const n = S.eyeN || 0; if (n < VF_N) { VF_N = n; VF_OK = S.eyeOk || 0; } if (S.vfRaidAt == null) S.vfRaidAt = n + 10 + Math.floor(Math.random() * 6); if (n <= VF_N) {")
R("const votes = () => S.eyeN || 0; let lastV = -99;", "const votes = () => { const v = S.eyeN || 0; if (v < lastV) lastV = -99; return v; }; let lastV = -99;")
R("welcome(); if (busyEl()) popV = S.votes || 0;", "welcome(); if ((S.votes || 0) < popV) popV = -9; if (busyEl()) popV = S.votes || 0;")
R("    if (low) { bye = 0; if (b.hidden) {", "    if (low) { bye = 0; b.classList.remove('up'); if (b.hidden) {")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('freshcount ok')
