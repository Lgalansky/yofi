# Skill preview (user on a call, Dec 22): the Free Roll is the second stop in Paris, so it has to work for a player on day one.
#  - 20 votes qualify on the first day, 50 after that (`__frN` in roadmap.js) in every place the count shows.
#  - The page says "You've qualified!" once the votes are in, names your photo ("Enter Milo?"), asks "Got a kitchen photo?" when nothing fits
#    today's category, shows your entry once it's in, and during the mission offers "Not today, next mission".
#  - In Paris the page no longer opens by itself mid-vote and the Free Roll reveal tile waits: the mission does that job.
#  - The free round of Pairs ends with today's best scores (simulated) and, during its mission, goes back to voting instead of Games.
#  Usage: python3 build-skill/frfirst.py build-skill/preview.html   (run after coinany.py)
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
FN = "(window.__frN ? window.__frN() : 50)"
R("S.dt.b), DTN = 50,", "S.dt.b), DTN = " + FN + ",")
R("S.dt.b), N = 50, ok = dv >= N,", "S.dt.b), N = " + FN + ", inP = !!(S.mr && S.mr.lv === 1), ok = dv >= N && !inP,")
R("if (onV && dv >= 10 && S.frReveal", "if (onV && !inP && dv >= 10 && S.frReveal")
R("S.dt.b), N = 50, c = $('#coach');", "S.dt.b), N = " + FN + ", c = $('#coach');")
R("  const N = 50, SPLIT =", "  let N = 50; const SPLIT =")
R("  window.__frPage = () => {\n", "  window.__frInfo = () => { const e = entry(); return { signed: !!(S.user && !S.user.guest), nm: id => { const p = S.photos.find(x => x.id === id); return p ? esc(alName(p)) : ''; }, entry: e ? { nm: esc(alName(e)), src: e.src, sc: e.s ? e.s.total : 0 } : null }; }; /* frfirst: the restyled page lives in another script */\n" + "  window.__frPage = () => { N = " + FN + ";\n")
R("toast('Entered! Now cast your 50 votes')", "toast(today() >= N ? 'You’re in! Winners at 8 PM' : `Entered! Now cast your ${N} votes`)")
R("'Enter today’s photo + cast 50 votes'", "`Enter today’s photo + cast ${DTN} votes`")
R("const n = Math.min(50, window.__frDV()), ok = n >= 50;", "const T = " + FN + ", n = Math.min(T, window.__frDV()), ok = n >= T;")
R(".style.width = (n * 2) + '%';", ".style.width = (n / T * 100) + '%';")
R("'🗳️ ' + n + '/50'", "'🗳️ ' + n + '/' + T")
# the page itself
R("    const card = document.createElement('div'); card.className = 'sf-card'; head.after(card);\n",
  "    const card = document.createElement('div'); card.className = 'sf-card'; head.after(card);\n    const FN = window.__frN ? window.__frN() : 50, FI = window.__frInfo ? window.__frInfo() : { nm: () => '' }, signed = !!FI.signed, inn = ent.classList.contains('ok'), okv = votes ? ((votes.querySelector('em') || {}).textContent || '').split('/').map(x => +x.trim()) : [0, FN], qual = okv[0] >= okv[1]; /* frfirst */\n")
R("""card.insertAdjacentHTML('beforeend', `<h3 class="sf-h">Choose a ${sing || 'photo'} photo</h3>`);""",
  """const pk = th ? th.querySelectorAll('button') : [], one = pk.length === 1 && signed ? FI.nm(pk[0].dataset.frpick) : '', inP = inn ? FI.entry : null, bi = x => `<i class="pnm">${x}</i>`;
    if (inP) card.insertAdjacentHTML('beforeend', `<div class="frp-th"><button class="on" disabled><img src="${inP.src}" alt="">${MED(inP.sc)}</button></div>`);
    card.insertAdjacentHTML('beforeend', `<h3 class="sf-h">${inP ? `${bi(inP.nm)} is in!` : one ? `Enter ${bi(one)}?` : !th && signed ? `Got a ${sing || 'photo'} photo?` : `Choose a ${sing || 'photo'} photo`}</h3>`);""")
R("panel.innerHTML = `<h4>Cast 50 votes to qualify</h4>`;", "panel.innerHTML = `<h4>${qual ? 'You’ve qualified! ✓' : `Cast ${FN} votes to qualify`}</h4>`;")
R("if (eb) { eb.textContent = 'Enter photo for free'; card.appendChild(eb); }",
  """if (eb) { eb.textContent = one ? `Enter ${one} · Free` : !th && signed ? `Add a ${sing || 'photo'} photo` : 'Enter photo for free'; card.appendChild(eb); }
    if (!inP && window.__mrOn && window.__mrOn('fr')) { const no = document.createElement('button'); no.type = 'button'; no.className = 'sf-no'; no.textContent = 'Not today, next mission'; no.onclick = () => { window.__mrEv('fr'); const x = document.querySelector('#sheet.on [data-shclose]'); if (x) x.click(); }; card.appendChild(no); }""")
R("<li><i>🗳️</i>Cast 50 votes today to qualify</li>", "<li><i>🗳️</i>Cast ${FN} votes today to qualify</li>")
# Pairs: today's best, and back to the road
R("""          <button class="pp-btn ${win ? 'gold' : 'green'}" data-a ${!win && window.__GM""", """          ${best(me)}
          <button class="pp-btn ${win ? 'gold' : 'green'}" data-a ${!win && window.__GM""")
R("""data-back>Back to games</button></div>`);
      d.querySelector('[data-back]').onclick = () => { close(); goGames(); };
      d.querySelector('[data-a]')""", """data-back>${MIS ? 'Keep voting' : 'Back to games'}</button></div>`);
      const goGames = () => { try { go(MIS ? 'judge' : 'gallery'); } catch (e) {} };
      d.querySelector('[data-back]').onclick = () => { close(); goGames(); };
      d.querySelector('[data-a]')""")
R("if (o.mode === 'coin') { const win = me.p === o.pairs,", """if (o.mode === 'coin') { const MIS = !!(window.__mrOn && window.__mrOn('sp')), best = y => { const k = new Date().getDate() % 2, L = [['maya', 6, 7], ['james', 6, 8 + k], ['sophie', 5, 9]].map(([h, p, t]) => ({ h, p, t })).concat([{ me: 1, p: y.p, t: y.t }]).sort((a, b) => b.p - a.p || a.t - b.t || (a.me ? -1 : 1)); /* simulated */
        return `<div class="pp-top"><h4>Today’s best</h4>${L.map((x, i) => `<div class="${x.me ? 'me' : ''}"><i>${i + 1}</i><b>${x.me ? 'You' : esc(rvName(x.h))}</b><span>${x.p} pairs · ${x.t} turns</span></div>`).join('')}</div>`; };
      const win = me.p === o.pairs,""")
CSS = """<style>/* frfirst */
.sf-no{display:block;margin:12px auto 4px;padding:6px 12px;border:0;background:none;font:800 16px 'Nunito Sans',sans-serif;color:#2558D8;text-decoration:underline;text-underline-offset:3px}
.pp-top{margin:12px 0 4px;text-align:left}.pp-top h4{margin:0 0 6px;text-align:center;font:900 17px Fraunces,Georgia,serif;color:#14213D}
.pp-top div{display:flex;align-items:center;gap:10px;padding:7px 12px;border-radius:12px;font:800 15px 'Nunito Sans',sans-serif;color:#14213D}.pp-top div.me{background:#FFE9A8;box-shadow:inset 0 0 0 2px #F2B82E}
.pp-top i{font:900 16px Fraunces,Georgia,serif;width:18px;color:#B07A12}.pp-top span{margin-left:auto;font-weight:700}
</style>
"""
k = s.rindex('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('frfirst ok')
