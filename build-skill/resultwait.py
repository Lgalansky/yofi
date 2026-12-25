"""While a cash duel is out, the unlock card shows the duel, and the 10 votes start after its result (Dec 25, user: "Preview results coming in"). Runs last, after duelgap.py.
usage: python3 resultwait.py in.html out.html"""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* resultwait */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("/* duelgap */ const gap = (m, n, v) => m.gv == null ? v :", """/* resultwait */ const wd = () => { try { return window.__wait.Q().slice().sort((a, b) => a.t2 - b.t2)[0] || null; } catch (e) { return null; } };
    const wcard = e => { const st = window.__wait.state(e), n = st === 'vote' ? Math.min(14, 1 + Math.floor((Date.now() - e.t1) / (e.t2 - e.t1) * 15)) : 0, ph = e.kind === 'photo' || e.kind === 'jp';
      return st === 'ready' ? { t: 'Your result is in!', p: 100, s: 'Tap to see it' } : { t: 'Duel result coming', p: st === 'find' ? 4 : Math.max(8, Math.round(n / 15 * 100)), s: st === 'find' ? 'Finding your match' : ph ? `${n} of 15 votes in` : 'Your rival is playing' }; };
    /* duelgap */ const gap = (m, n, v) => wd() ? 0 : m.gv == null ? v :""")
R("const p = k.me && k.me(); h = `${tile(k)}<div class=\"mr-tx\">", "const p = k.me && k.me(), we = (k.fin || k.mid) && wd(), W = we && wcard(we); h = W ? `${tile(k)}<div class=\"mr-tx\"><h3>${W.t}</h3><span class=\"mr-bar\"><i style=\"width:${W.p}%\"></i></span><p>${W.s}</p></div>` : `${tile(k)}<div class=\"mr-tx\">")
R("</div><span class=\"mr-py\">${k.nx ?", "</div>`; h += `<span class=\"mr-py\">${k.nx ?")
R("w.onclick = e => { e.stopPropagation(); const q = cur();", "w.onclick = e => { e.stopPropagation(); const q = cur(), we = (q.k.fin || q.k.mid) && wd(); if (we && window.__wait.state(we) === 'ready') { window.__wait.reveal(we.id); return; }")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('resultwait ok')
