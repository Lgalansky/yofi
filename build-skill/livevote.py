"""After a photo goes live, go to voting (Dec 24, user: "You don't need to see the week again at the end. Rather go to voting"). Runs after firstadd.py.
usage: python3 livevote.py in.html out.html"""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* livevote */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# first photo
R("cta: 'See my week', onCta: () => { try { window.__rvOpen('week'); } catch (e) { go2(); } }, later: 'Keep voting', onLater: go2 });", "/* livevote */ cta: 'Start voting', onCta: go2, later: null, onLater: go2 });")
# later photos: one button, to voting
R("d.querySelector('#fvGoV').onclick = () => { shut(); setTimeout(() => { try { window.__rvOpen('week'); } catch (e) {} }, 320); };", "d.querySelector('#fvGoV').onclick = () => { shut(); try { go('judge'); } catch (e) {} };")
R("if (go) go.textContent = 'See my week';\n    const gl = c.querySelector('#fvGal'); if (gl) gl.textContent = 'Keep voting';", "if (go) go.textContent = 'Keep voting';\n    const gl = c.querySelector('#fvGal'); if (gl) gl.style.setProperty('display', 'none', 'important');")
# the 3 and 5 day reward pops already show the week
R("cta: 'Keep voting', go: goVote, link: 'See my week', onLink: () => weekPage() }); }", "cta: 'Keep voting', go: goVote }); }")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('livevote ok')
