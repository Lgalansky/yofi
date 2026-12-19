# Skill preview (Dec 19, user: "I suggest a reveal tile in voting"): the Daily Free Roll no longer opens by itself
# once a day (it popped too early, right after a first upload). Instead, after your 10th vote of the day, one of the two
# vote photos becomes a SPECIAL reveal tile; cracking it open shows "Daily Free Roll · $100 · Free entry" and then opens
# the Free Roll. It opens once by itself again when you reach 100 votes that day (you qualified).
# Usage: python3 build-skill/frtile.py in.html out.html   (preview: after crpop.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* frtile */' in s: sys.exit('frtile already applied')
a = "    if (!S || !S.user || S.frIntro === new Date().toDateString()) return;"
assert s.count(a) == 1
s = s.replace(a, """    /* frtile */ if (!S || !S.user) return;
    { const td = new Date().toDateString(); if (!S.dt || S.dt.d !== td) { S.dt = { d: td, b: S.votes || 0 }; save(); }
      const dv = Math.max(0, (S.votes || 0) - S.dt.b), N = 100, ok = dv >= N, pn0 = document.getElementById('panes'), onV = pn0 && pn0.dataset.at === 'judge';
      if (onV && dv >= 10 && S.frReveal !== td && !VF_BUSY && !document.querySelector('#vfTile, #coach.on, #sheet.on, #flow.on, .jb-pop, .gm-pop, #fv, #dp') && document.querySelectorAll('#jcard button.tot-c').length >= 2) { S.frReveal = td; save(); vfTile('frl'); }
      if (ok && S.frQual !== td && onV && !document.querySelector('#coach.on, #sheet.on, #flow.on, .jb-pop, .gm-pop, #fv, #dp')) { S.frQual = td; save(); if (window.__frPage) window.__frPage(); }
      return; }
    if (S.frIntro === new Date().toDateString()) return;""")
CSS = """<style>/* frtile */ html body .vf-face.front.frl{background:radial-gradient(circle at 50% 40%,#FFE88A,#F2B530 60%,#C47E0C)!important;color:#14213D} html body .vf-face.front.frl h3{font:900 22px Fraunces,Georgia,serif} html body .vf-face.front.frl .vf-amt{display:block;font:900 44px Fraunces,Georgia,serif;color:#fff;text-shadow:0 3px 0 #B87808}</style>\n"""
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
A = "else if (kind === 'jpd') {"
assert s.count(A) == 1
s = s.replace(A, "else if (kind === 'frl') { const r = vfRel(fr); vfPop(sh, r.x + r.w / 2, r.y + r.h / 2, ['#F3D27A', '#E0A82E', '#5B8DEF', '#fff'], 48); setTimeout(() => { el.remove(); VF_BUSY = 0; if (window.__frPage) window.__frPage(); }, 1700); }\n      " + A)
B = "kind === 'coins' ? { ic: '🃏'"
assert s.count(B) == 1
s = s.replace(B, "kind === 'frl' ? { ic: '🏆', t: 'Daily Free Roll', s: '<b class=\"vf-amt\">$100</b> Free entry today' } : " + B)
C = "kind === 'x2' || kind === 'jpd' || kind === 'x2p' ? 'gold'"
assert s.count(C) == 1
s = s.replace(C, "kind === 'x2' || kind === 'jpd' || kind === 'x2p' || kind === 'frl' ? 'gold'")
s = s.replace("function vfTile(kind) {", "window.__frlTest = () => vfTile('frl');\nfunction vfTile(kind) {", 1)
open(p, 'w', encoding='utf-8').write(s); print('frtile ok')
