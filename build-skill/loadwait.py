# loadwait (Dec 20, user's iPhone debug strip: "Can't find variable: yWL"): the main app script takes a few seconds to
#  load on a phone; tapping a category tile (or the Free Roll button) before then did nothing and threw an error.
#  Until the app is ready those taps show a small "One moment, Yofi is loading…" note; the app's own yWL replaces the stub.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* loadwait */' in s: sys.exit('loadwait already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("window.__caKeep = 1;\n", """window.__caKeep = 1;
/* loadwait */ window.__ldWait = () => { let n = document.getElementById('ldWait'); if (!n) { n = document.createElement('div'); n.id = 'ldWait'; n.textContent = 'One moment, Yofi is loading…'; n.style.cssText = 'position:fixed;left:50%;bottom:28px;transform:translateX(-50%);z-index:2147483000;background:#14213D;color:#fff;font:800 16px/1.2 Nunito Sans,sans-serif;padding:12px 18px;border-radius:999px;box-shadow:0 8px 20px rgba(0,0,0,.3);white-space:nowrap'; document.body.appendChild(n); } clearTimeout(n._t); n.style.display = 'block'; n._t = setTimeout(() => { n.style.display = 'none'; }, 2200); };
if (!window.yWL) window.yWL = () => window.__ldWait();
""")
R("go.onclick = () => { try { if (window.__frFunnel) window.__frFunnel(true); else if (window.__fvEarn) window.__fvEarn(); } catch (e) {} };",
  "go.onclick = () => { try { if (window.__frFunnel) window.__frFunnel(true); else if (window.__fvEarn) window.__fvEarn(); else window.__ldWait(); } catch (e) {} };")
open(p, 'w', encoding='utf-8').write(s); print('loadwait ok')
