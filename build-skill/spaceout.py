"""Rewards no longer pile up after a place is finished (Dec 30, 11:28 "I got a photo duel mission, I entered it disappeared. Then I got a daily free roll it disappeared then I got a cards rip"). Runs last, after nosharp.py.
usage: python3 spaceout.py in.html out.html
- The next place's first mission starts at 0 (it started full, because the 10 unlock votes counted twice), so the card pack comes after 10 real votes, and never within 5 votes of another pop-up.
- The daily Free Roll tile waits: at least 10 votes into the mission, 5 after a duel result or card pack, 4 before the next reward, never while a card pack is the next reward, and not at all once you're in today's Free Roll."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* spaceout */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("      if (head != null) m.v0 = head; ownT = Date.now();", "      /* spaceout */ ownT = Date.now();")
R("since = 0; window.__dlvGo = 0; c.m.pkd = 1;", "since = 0; window.__dlvGo = 0; c.m.pkd = 1; c.m.pkv = S.votes || 0;")
R("      if (onV && !inP && dv >= 10 && S.frReveal !== td && !VF_BUSY &&", """      const room = () => { try { if ((window.__frIn && window.__frIn()) || (S.frEntry && S.frEntry.d === td)) { S.frReveal = S.frQual = td; save(); return false; } const P = window.__mrPack && window.__mrPack(); if (P && P.n != null) return false; const m = S.mr || {}, v = S.votes || 0, d = window.__mrDlv && window.__mrDlv(); if (v - (m.v0 || 0) < 10 && !(v - (m.v0 || 0) < 0)) return false; if (v - Math.max(m.gv || 0, m.pkv || 0, window.__popSeen || 0) < 5) return false; return !d || (!d.gift && d.left >= 4); } catch (e) { return true; } };
      if (S.frReveal !== td && !room()) return;
      if (onV && !inP && dv >= 10 && S.frReveal !== td && !VF_BUSY &&""")
# five votes after any pop-up or page before the Free Roll tile or a card pack (packs were 3)
R("Math.max(half(k) - (k.v(m) || 0), 3 - ((S.votes || 0) - popV))", "Math.max(half(k) - (k.v(m) || 0), 5 - ((S.votes || 0) - popV))")
R("if ((S.votes || 0) - popV < 3 || (window.__popWait && window.__popWait('pack'))) return; since = 0;", "if ((S.votes || 0) - popV < 5 || (window.__popWait && window.__popWait('pack'))) return; since = 0;")
R("if (pk(k) && ((S.votes || 0) - popV < 3 ||", "if (pk(k) && ((S.votes || 0) - popV < 5 ||")
R("if (busyEl()) popV = S.votes || 0;", "if (busyEl()) { popV = S.votes || 0; window.__popSeen = popV; }")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('spaceout ok')
