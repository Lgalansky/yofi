"""Photo before the voting screen (Dec 25, 23:17, user: "We need to get the user to upload a phot before they see this screen"). Runs last, after askphoto.py.
usage: python3 photogate.py in.html out.html
- After the five free votes, both "sign up" and "Keep voting without signing up" go to "Add your photo" while still on the welcome screen. The main Vote screen only shows once a photo is in.
- A guest who adds a photo gets the sign-up offer for that photo next, as in the photo-first route.
- The X is the only way past it; then askphoto.py asks again after five more votes."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* photogate */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("  function later() { S.fvStage = 'done';", """  /* photogate */
  function photoGate() { root.querySelectorAll('.fv-pop').forEach(x => x.remove()); const m = root.querySelector('.fv-vote'); if (m) m.classList.add('blur');
    window.__askPhoto(1, 15); /* a reload here asks straight away */ const skip = () => { window.__askPhoto(0, 15); close(); };
    try { if (window.__addGate(skip)) return; } catch (e) {} skip(); }
  function later() { S.fvStage = 'done';""")
R("window.__askPhoto(1, 10); close(); return; }", "photoGate(); return; }")
R("save(); window.__askPhoto(0, 15); close(); return; }", "save(); photoGate(); return; }")
R("  /* askphoto */\n", "  /* askphoto */\n  window.__addGate = keep => { const el = anyPop({ keep }), d = document.getElementById('dp'); if (!d) return false; d.classList.add('pgate'); const x = d.querySelector('.dpc-x'); x.onclick = () => { d.remove(); keep(); }; return true; };\n")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('photogate ok')
