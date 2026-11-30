# Skill preview: the live games move from Vote into Games, as the big headline section (user idea).
#  - Vote: the "Live games" row under the vote photos is gone (the Games button holds them; voting gets the room).
#  - Games: a "⚡ Live now" section at the very top, with big swipeable cards: Photo Duel (rival vs your photo),
#    Judge Duel (judge avatars; after 20 votes), Challenge a friend; each with a pulsing LIVE tag, the prize in big
#    gold, one line and a green Play button. It replaces the small "Quick games" row at the bottom.
# Usage: python3 build-skill/livenow.py in.html out.html  (run after gamesbtn.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:60], s.count(a)); s = s.replace(a, b)
OLD = """      t.insertAdjacentHTML('beforeend', `<h3 class="c2-h">⚡ Quick games</h3><div class="cq-row">
        <button class="cq" data-c2r="${best ? 'h2h' : 'need'}"><span>⚔️</span><b>Photo Duel</b><small>from $1</small></button>
        <button class="cq" data-c2r="qs"><span>🎯</span><b>Judge Duel</b><small>from $2</small></button>
        ${best ? `<button class="cq" data-c2r="friend"><span>🤝</span><b>Friend</b><small>from $1</small></button>` : ''}</div>`);"""
NEW = """      const ln = (() => { try { const cat = best ? (best.cat || 'any') : 'any', rv = best ? c2NotMine(battleRival(cat).src, cat) : '', w = `$${(2 * (1 - KING_FEE)).toFixed(2)}`;
          const av = (() => { try { return [AV_RIVAL, (S.user && S.user.pic) || AV_YOU]; } catch (e) { return null; } })(), jd = typeof jgN !== 'function' || jgN() >= JG_MIN;
          const card = (id, ph, nm, prize, line, go) => `<button class="ln-c" data-c2r="${id}"><span class="ln-ph">${ph}<i class="ln-live"><b></b>LIVE</i></span><span class="ln-tx"><small>${nm}</small><b>Win ${prize}</b><em>${line}</em></span><span class="ln-go">${go}</span></button>`;
          const pair = (a, b2) => `<span class="ln-pair"><img src="${a}" alt=""><i class="ln-vs">VS</i><img src="${b2}" alt=""></span>`;
          const cards = [];
          if (best) cards.push(card('h2h', pair(rv, best.src), '⚔️ Photo Duel', w, `${esc(alName(best))} vs a rival · voters pick`, 'Play · $1'));
          else cards.push(card('need', `<span class="ln-one">⚔️</span>`, '⚔️ Photo Duel', w, `Get a photo to ${CFG.QUALIFY} to play`, 'Get ready'));
          if (jd && av) cards.push(card('qs', `<span class="ln-pair ln-av"><img src="${av[0]}" alt=""><i class="ln-vs">VS</i><img src="${av[1]}" alt=""></span>`, '🎯 Judge Duel', qsM(qsPay(2)[0]), 'Your eye vs another judge', 'Play · $2'));
          if (best) cards.push(card('friend', `<span class="ln-pair"><img src="${best.src}" alt=""><i class="ln-vs">🤝</i><span class="ln-q">?</span></span>`, '🤝 Challenge a friend', w, `Send ${esc(alName(best))} to a friend`, 'Play · $1'));
          return `<h3 class="c2-h ln-h"><span class="ln-dot"></span>Live now <small>Results in minutes</small></h3><div class="ln-row">${cards.join('')}</div>`; } catch (e) { return ''; } })();
      const bar = t.querySelector('.c2-bar'); if (bar) bar.insertAdjacentHTML('afterend', ln); else t.insertAdjacentHTML('afterbegin', ln);"""
R(OLD, NEW)
CSS = r'''
html body #judge .lgx-wrap{display:none!important}
.ln-h{display:flex;align-items:center;gap:8px}.ln-h small{margin-left:auto;font:800 .78rem 'Nunito Sans',sans-serif;color:#8A6410}
.ln-dot{width:10px;height:10px;border-radius:50%;background:#E23B3B;box-shadow:0 0 0 0 rgba(226,59,59,.6);animation:lnPulse 1.4s ease-out infinite}
@keyframes lnPulse{0%{box-shadow:0 0 0 0 rgba(226,59,59,.6)}100%{box-shadow:0 0 0 10px rgba(226,59,59,0)}}
.ln-row{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 14px 14px;scrollbar-width:none}
.ln-row::-webkit-scrollbar{display:none}
html body #gallery .ln-row .ln-c{background:linear-gradient(160deg,#24407A,#14254A)!important;background-image:linear-gradient(160deg,#24407A,#14254A)!important;color:#fff!important}
.ln-c{flex:none;width:78%;max-width:300px;scroll-snap-align:start;display:flex;flex-direction:column;border:0;padding:0;border-radius:22px;overflow:hidden;text-align:left;cursor:pointer;
  background:linear-gradient(160deg,#24407A,#14254A);box-shadow:0 0 0 2px #E2BE6E,0 14px 26px -14px rgba(0,0,0,.6);color:#fff}
.ln-ph{position:relative;display:block;height:150px;background:#0E1A35}
.ln-pair{display:flex;height:100%;position:relative}
.ln-pair img{flex:1;width:50%;height:100%;object-fit:cover;display:block}
.ln-av{align-items:center;justify-content:space-around;padding:0 14px;background:radial-gradient(circle at 50% 40%,#2F5BD8,#14254A)}
.ln-av img{flex:none;width:96px;height:96px;border-radius:50%;box-shadow:0 0 0 4px #F3D27A}
.ln-vs{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:42px;height:42px;border-radius:50%;display:grid;place-items:center;background:#2D4E86;color:#fff;font:900 .9rem Fraunces,serif;font-style:normal;box-shadow:0 0 0 3px #F3D27A}
.ln-q{flex:1;display:grid;place-items:center;font:900 3rem Fraunces,serif;color:#F3D27A;background:repeating-linear-gradient(45deg,#1B2F5C 0 10px,#203767 10px 20px)}
.ln-one{display:grid;place-items:center;height:100%;font-size:3.4rem}
.ln-live{position:absolute;left:10px;top:10px;display:flex;align-items:center;gap:5px;padding:3px 9px;border-radius:99px;background:#E23B3B;color:#fff;font:900 .68rem 'Nunito Sans',sans-serif;font-style:normal;letter-spacing:.06em}
.ln-live b{width:7px;height:7px;border-radius:50%;background:#fff;animation:lnBlink 1s steps(2) infinite}
@keyframes lnBlink{50%{opacity:.2}}
.ln-tx{display:flex;flex-direction:column;padding:12px 14px 6px}
.ln-tx small{font:800 .82rem 'Nunito Sans',sans-serif;color:#C9D6EE}
.ln-tx b{font:800 1.75rem/1.05 Fraunces,serif;color:#F3D27A;margin:2px 0 4px}
.ln-tx em{font:700 .84rem 'Nunito Sans',sans-serif;font-style:normal;color:#E6ECF7}
.ln-go{margin:8px 14px 14px;padding:11px 0;border-radius:12px;background:#2E6B42;color:#EBF9F3;font:900 1rem 'Nunito Sans',sans-serif;text-align:center;box-shadow:0 6px 14px -8px rgba(0,0,0,.6)}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('livenow ok')
