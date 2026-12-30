"""TEST LINK, TAKE OUT BEFORE A PUSH TO LIVE (skip this script). "Test: next day" on the start page (Dec 30, 19:30, Larry: "I need that link on the starting page somewhere"). Runs last, after quizfirst.py.
usage: python3 nextstart.py in.html out.html
- Start page: a dashed "Test: next day" between the logo and Log in. It makes a player who signed up yesterday, sets the app's clock to 8:05 tomorrow morning and opens it: "While you were away", then the quiz.
- After that "Day 2 Next ›" sits by the logo on Vote and goes on a day at a time.
- Only the clock is changed, and only until the page is closed: the save from before is kept in yofi.nd.bak and put back on the next normal open."""
import sys, os, json
s = open(sys.argv[1], encoding='utf8').read()
if '/* nextstart */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
sv = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quiz-art', 'demo-save.json'), encoding='utf8'))
for k in ('d10', 'dayPop', 'awayNews', 'tnPop', 'wk', 'qm', 'stl'): sv.pop(k, None)
sv['votes'] = 6; sv['gems'] = 80; sv['mr'] = {'lv': 1, 'i': 0, 'v0': 0, 'g0': 0, 'ev': {}, 'open': 0, 'wl': 4, 'p0': 0, 'am': 1}; sv['photos'] = sv['photos'][:1]; sv['photos'][0]['nm'] = 'Lake'
head = """<script>/* nextstart */(() => { const K = 'yofi.nextday', P = 'yofi.proto.v1', B = 'yofi.nd.bak', RD = Date; let o = null; try { o = JSON.parse(sessionStorage[K] || 'null'); } catch (e) {}
  if (!o) { try { const b = localStorage[B]; if (b != null) { if (b) localStorage[P] = b; else localStorage.removeItem(P); localStorage.removeItem(B); } } catch (e) {} o = { off: 0, n: 1 }; }
  const OFF = o.off; if (OFF) window.Date = class Date extends RD { constructor(...a) { if (a.length) super(...a); else super(RD.now() + OFF); } static now() { return RD.now() + OFF; } };
  window.__ndDay = o.n; window.__ndNext = () => { try { if (localStorage[B] == null) localStorage[B] = localStorage[P] || ''; } catch (e) {} const n = new Date(), t = new RD(n.getFullYear(), n.getMonth(), n.getDate() + 1, 8, 5); o.off = t.getTime() - RD.now(); o.n++; try { sessionStorage[K] = JSON.stringify(o); } catch (e) {} location.reload(); };
})();</script>"""
i = s.index('<head>') + 6; s = s[:i] + head + s[i:]
R("/* shieldcoin */ const HIT_MAX = 2000;", """/* nextstart */ { const CS = 'position:absolute;z-index:60;border:2px dashed #2D4E86;border-radius:12px;background:#fff;font:900 13px/1.15 "Nunito Sans",sans-serif;color:#2D4E86;white-space:nowrap;'; let b = null, a = null;
  const nxt = () => { b.innerHTML = 'Wait<br>…'; save(); window.__ndNext(); };
  setInterval(() => { try { const pn = document.getElementById('panes'), sh = document.getElementById('shell'), ld = document.getElementById('landing');
    if (sh && (window.__ndDay > 1 || window.__ndAll)) { if (!b) { b = document.createElement('button'); b.type = 'button'; b.innerHTML = `Day ${window.__ndDay}<br>Next ›`; b.setAttribute('aria-label', 'Test: go to the next day'); b.style.cssText = CS + 'left:92px;top:7px;padding:3px 8px 4px'; b.onclick = nxt; sh.appendChild(b); }
      b.style.display = S && S.user && pn && pn.dataset.at === 'judge' && !document.querySelector('#dp, #coach.on, #sheet.on, #flow.on, #d10, #fv') ? '' : 'none'; }
    const lg = ld && ld.querySelector('.ca-log'); if (lg && !a) { a = document.createElement('button'); a.type = 'button'; a.id = 'ndGo'; a.textContent = 'Test: next day'; a.style.cssText = CS + 'position:static;margin:0 10px 0 auto;padding:9px 11px 10px'; a.onclick = e => { e.stopPropagation(); a.textContent = 'Opening…'; const v = window.__ndSave(); v.lastSeen = Date.now(); v.dayPop = new Date().toDateString(); v.photos.forEach(p => { p.at = Date.now() - 36e5; }); try { if (localStorage['yofi.nd.bak'] == null) localStorage['yofi.nd.bak'] = localStorage['yofi.proto.v1'] || ''; } catch (er) {} S = v; save(); window.__ndNext(); }; lg.parentNode.insertBefore(a, lg); } } catch (e) {} }, 250); }
window.__ndSave = () => (""" + json.dumps(sv, ensure_ascii=False).replace('</', '<\\/') + """);
/* shieldcoin */ const HIT_MAX = 2000;""")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nextstart ok')
