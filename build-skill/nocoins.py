# nocoins (Jan 2 2027, 17:21, Larry: "This needs text. Not enough coins" and "I am clicking it and it taking me back to first photo I upload"). Runs after autopair.py.
#  The coins pop-up is titled "Not enough coins"; "25 coins to go" sits under the bar (the "0 / 25 coins" line said the same thing twice).
#  "Keep voting" and the first-photo steps: those steps (#fv) are a layer over the app, and the button only changed the page underneath, so the Improve screen stayed. It now closes them too; the photo is kept in the gallery.
#  Photo Bank bar with no photos: tapping anywhere on "Add your first photo" adds one (it opened an empty jar with no button). Puppy picture: brown smudges beside the ears removed (togo-art/pup2.webp).
#  usage: python3 nocoins.py in.html out.html
import sys, os, base64, re
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("""<h2 id="cpxT">${n ? `<b class="${n > 9999 ? 'xl' : ''}">${F(n)}</b> coin${n === 1 ? '' : 's'} to go!` : 'Need more coins?'}</h2>""", """<h2 id="cpxT">${n ? 'Not enough coins' : 'Need more coins?'}</h2>""")
R("""<p class="ctg-n">${F(have)} / ${F(tot)} coins</p>""", """<p class="ctg-n"><b>${F(n)}</b> coin${n === 1 ? '' : 's'} to go</p>""")
R("$('#cpxGo').onclick = () => { close();", "$('#cpxGo').onclick = () => { close(); try { if (window.__fvOut) window.__fvOut(); } catch (e) {}")
R("const keep = () => { S.fvStage = S.fvStage === 'done' ? 'done' : 'gift'; save(); close(); };", "const keep = () => { S.fvStage = S.fvStage === 'done' ? 'done' : 'gift'; save(); close(); }; /* nocoins */ window.__fvOut = () => { if (!root || !document.getElementById('fv')) return; if (window.__im3Out) window.__im3Out(); S.wkHold = (S.votes || 0) + 25; if (P && (S.photos || []).includes(P)) P.w25 = 1; else if ((S.photos || []).length === 1) S.photos[0].w25 = 1; if (S.user && !S.user.guest) later(); else keep(); };")
# no pop after pop: "1 day done!" waits until 5 votes after "Ready to improve!" (25 votes at most)
R("if (!w.q.length || document.querySelector('#fv .fv-pop')", "if (!w.q.length || (S.votes || 0) < (S.wkHold || 0) || document.querySelector('#fv .fv-pop')")
# the price you were shown stays: the first photo's welcome price (25) holds until it reaches 70, also after you leave to earn the coins (it jumped to 50)
R("/* shieldprice */ v >= 70 ? 500 : 50; };", "/* shieldprice */ v >= 70 ? 500 : p.w25 ? 25 : 50; };")
R("const jwDay = () => {", "const jwDay = () => { if ((S.votes || 0) < (S.wkHold || 0)) return true;")
R("function vgGoal() {", """document.addEventListener('click', e => { if (!e.isTrusted || !S || !S.user || (S.photos || []).length || !e.target.closest || e.target.closest('button, a, [role=button]') && /^\\s*Add\\s*$/.test(e.target.closest('button, a, [role=button]').textContent)) return; let x = e.target; for (let i = 0; x && i < 7; i++, x = x.parentElement) { const t = x.textContent || ''; if (t.length > 140) return; if (/Add your first photo/.test(t)) { const b = [...x.querySelectorAll('*')].reverse().find(y => /^\\s*Add\\s*$/.test(y.textContent)); if (b) { e.preventDefault(); e.stopImmediatePropagation(); b.click(); return; } } } }, true);
  function vgGoal() {""")
i = s.index('function enhanceReadyPop('); i = s.index('{', i) + 1; s = s[:i] + ' if (S.wkHold || (S.wk && S.wk.q && S.wk.q.length)) S.wkHold = (S.votes || 0) + 5; ' + s[i:]  # "Ready to improve!" gets its own space too
# and its Improve button opens the Improve screen (it stopped at the gallery, where you had to tap Improve again)
i = s.index('function enhanceReadyPop('); a = "S.cur = p.id; WALL = false; save(); go('studio'); renderStudio();"; j = s.index(a, i); assert j - i < 3000
s = s[:j] + 'window.__toImp(p);' + s[j + len(a):]
R("const toImprove = p => { closeSheet(); S.cur = p.id; TU_GAL = false; save(); try { go('studio'); } catch (e) {} };", "const toImprove = p => { closeSheet(); S.cur = p.id; TU_GAL = false; try { AL_OPEN = null; } catch (e) {} save(); try { go('studio'); TU_GAL = false; renderStudio(); $('#studio').scrollTop = 0; } catch (e) {} }; window.__toImp = toImprove;")
# the Improve screen was still tied to the closed steps, so every later Improve button drew into nothing
R("window.__im3Open = o => {", "window.__im3Out = () => { IM3CTX = null; IM3RES = null; IM2PID = null; }; window.__im3Open = o => {")
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'togo-art'); rd = lambda f: 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(D, f), 'rb').read()).decode()
R(rd('pup.webp'), rd('pup2.webp'))
C = "html:is(#cgA,#cgB,#cgC,#cgD,#cgE,#cgF,#cgG,#cgH,#cgQ,#cgR,#cgT,html) body:is(#cgI,#cgJ,#cgK,#cgL,#cgM,#cgN,#cgO,#cgP,#cgS,body) #coach "
i = s.rfind('</body>'); s = s[:i] + '<style>/* nocoins css */' + C + ".ctg h2{font-size:calc(var(--u)*84)!important;padding:calc(var(--u)*8) 0 calc(var(--u)*6)!important}" + C + ".ctg-n{font-size:calc(var(--u)*50)!important}" + C + ".ctg-n b{color:#0B35C9;font:inherit;font-size:1.25em}</style>" + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nocoins ok')
