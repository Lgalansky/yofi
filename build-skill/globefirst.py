"""Start page to globe (Dec 31, 13:42, Larry: "Why am I still opening on the voting screen from start page"). Runs after blueback.py.
usage: python3 globefirst.py in.html out.html
- A new visitor who taps "Vote for free" gets the globe first: it zooms into Paris, the "You" marker drives to mission 1, and Continue starts the voting. It then does not play again after signing up that day.
- Someone who starts with "Add a new photo" still gets it once they are in, as before.
- Returning players: the globe follows "While you were away" sooner (0.3 s, was 0.7 s).
- How: the globe and road are drawn in their own layer (#jwDay0) over the start page, because the app itself is not open yet."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* globefirst */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
assert 'jwDay0' not in s
R("S.fvStage = 0; save(); start(); return; } close(); };", "S.fvStage = 0; save(); /* globefirst */ if (S.fvV || !(window.__jwIntro && window.__jwIntro(start))) start(); return; } close(); };")
R("function world(md) { const d = dy(), sh = document.getElementById('shell');", "function world(md, host) { const d = dy(), sh = host || document.getElementById('shell');")
R("if (Date.now() - jwC < 700) return;", "if (Date.now() - jwC < (jwHad ? 300 : 700)) return;")
R("let b = document.getElementById('jwGo');", "let b = document.querySelector('#shell #jwGo');")
R("const pane = m.closest('.pane'), y =", "const pane = m.closest('.pane') || m.closest('.jwDay0-r'), y =")
R("    setInterval(() => { try { jwTick(); } catch (e) {} }, 120);", r"""    window.__jwIntro = go => { try { if (S.user || S.jw === DK() || document.getElementById('jwDay0') || window.__qDemo) return false; const d = dy(); if (d.fin) return false;
        const o = document.createElement('div'); o.id = 'jwDay0'; o.setAttribute('role', 'dialog'); o.setAttribute('aria-modal', 'true'); o.setAttribute('aria-label', 'Your journey'); o.innerHTML = `<div class="jwDay0-r">${road()}</div>`; document.body.appendChild(o); S.jw = DK(); d.gi = 1; save();
        o.querySelectorAll('.gb-bt').forEach(e => e.remove()); const me = o.querySelector('.jn-me'); me.style.visibility = 'hidden'; world('in', o);
        const t = setInterval(() => { if (!o.isConnected) { clearInterval(t); return; } const g = document.getElementById('gbm'); if (g && !g.classList.contains('zoom')) return; clearInterval(t);
          setTimeout(() => { me.style.visibility = ''; jwGo(me); }, g ? 950 : 0); setTimeout(() => { const J = jwAt(), b = document.createElement('button'); b.type = 'button'; b.id = 'jwGo'; b.innerHTML = `<b>Continue</b><small>Mission 1 of ${J.T} · ${J.nm}</small>`; b.onclick = () => { b.disabled = true; try { go(); } finally { setTimeout(() => o.remove(), 420); } }; o.appendChild(b); try { b.focus({ preventScroll: true }); } catch (e) {} }, g ? 1500 : 300); }, 60); return true; } catch (e) { const o = document.getElementById('jwDay0'); if (o) o.remove(); return false; } };
    setInterval(() => { try { jwTick(); } catch (e) {} }, 120);""")
n = s.count("html body #studio#studio .mr.jn"); assert n >= 6, n
s = s.replace("html body #studio#studio .mr.jn", "html body :is(#studio#studio,#jwDay0#jwDay0) .mr.jn")
n = s.count("html body #shell#shell #jwGo"); assert n >= 3, n
s = s.replace("html body #shell#shell #jwGo", "html body :is(#shell#shell,#jwDay0#jwDay0) #jwGo")
i = s.rindex('</body>'); s = s[:i] + '''<style>/* globefirst */#jwDay0{position:fixed;inset:0;z-index:2147482990;overflow:hidden;background:#8CC4F4;font-family:"Nunito Sans",sans-serif}#jwDay0 .jwDay0-r{position:absolute;inset:0;overflow:hidden auto;pointer-events:none}html body #jwDay0#jwDay0 .jwDay0-r>.mr{min-height:100%;margin:0!important;padding:0!important;width:100%!important;max-width:none!important}html body #jwDay0#jwDay0 .mr-sc{min-height:100vh;box-sizing:border-box;border-radius:0!important;margin:0!important}html body #jwDay0#jwDay0 #jwGo{bottom:max(26px,env(safe-area-inset-bottom))}@media(max-height:790px){html body #jwDay0#jwDay0 #gbm#gbm.in .gb-win{display:none!important}}html body #jwDay0#jwDay0 .dy-s{visibility:hidden}@media(min-width:560px){#jwDay0{left:50%;right:auto;width:470px;margin-left:-235px}}</style>
''' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('globefirst ok')
