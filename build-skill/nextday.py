"""A link that plays like a brand new player, with a "Next day" button (Dec 30, 19:07, Larry: "When will I see the daily quiz ... I need a link to next day"). Demo only, never part of preview.html.
usage: python3 nextday.py preview.html demo.html   (then split.py and update "Yofi - Next day demo")
Every open starts as a new visitor: sign up, welcome bonus, first votes. "Next day" sets the app's clock to 8:05 the next morning and reopens it, so everything overnight is the app's own (coins, rivals, quiz, streak). Tap it again for the day after. Nothing is faked except the clock."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:100]); s = s.replace(a, b)
seed = """<script>/* nextday */(() => { const K = 'yofi.nextday', RD = Date; let o = null; try { o = JSON.parse(sessionStorage[K] || 'null'); } catch (e) {}
  if (!o || !o.go) { o = { off: 0, n: 1 }; try { localStorage.removeItem('yofi.proto.v1'); } catch (e) {} }
  // before 8:05 the quiz is closed, so day 1 never starts earlier than that
  const n0 = new RD(), a8 = new RD(n0.getFullYear(), n0.getMonth(), n0.getDate(), 8, 5); if (!o.off && n0 < a8) o.off = a8 - n0;
  o.go = 0; try { sessionStorage[K] = JSON.stringify(o); } catch (e) {}
  const OFF = o.off; window.Date = class Date extends RD { constructor(...a) { if (a.length) super(...a); else super(RD.now() + OFF); } static now() { return RD.now() + OFF; } };
  window.__ndDay = o.n; window.__ndNext = () => { const n = new Date(), t = new RD(n.getFullYear(), n.getMonth(), n.getDate() + 1, 8, 5); o.off = t.getTime() - RD.now(); o.n++; o.go = 1; try { sessionStorage[K] = JSON.stringify(o); } catch (e) {} location.reload(); };
})();</script>"""
i = s.index('<head>') + 6; s = s[:i] + seed + s[i:]
R("/* shieldcoin */ const HIT_MAX = 2000;", """/* nextday */ { let b = null; setInterval(() => { try { const at = document.getElementById('panes'), sh = document.getElementById('shell'); if (!sh) return;
  if (!b) { b = document.createElement('button'); b.type = 'button'; b.innerHTML = `Day ${window.__ndDay}<br>Next ›`; b.setAttribute('aria-label', 'Test: go to the next day'); b.style.cssText = 'position:absolute;left:92px;top:7px;z-index:60;padding:3px 8px 4px;border:2px dashed #2D4E86;border-radius:12px;background:#fff;font:900 13px/1.15 "Nunito Sans",sans-serif;color:#2D4E86;white-space:nowrap'; b.onclick = () => { b.innerHTML = 'Wait<br>…'; save(); window.__ndNext(); }; sh.appendChild(b); }
  b.style.display = S && S.user && at && at.dataset.at === 'judge' && !document.querySelector('#dp, #coach.on, #sheet.on, #flow.on, #d10, #fv') ? '' : 'none'; } catch (e) {} }, 250); }
/* shieldcoin */ const HIT_MAX = 2000;""")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nextday ok')
