"""The Daily Quiz (Dec 30, 16:19, Larry: "Preview it", from the "Daily Quiz show" drawing and his own idea: a host opens the show, one photo, A B C, a few seconds, then what the crowd chose). Replaces the Daily 10. Runs last, after dayscore.py. (daily5.py is parked and not needed.)
usage: python3 dailyquiz.py in.html out.html
- 10 photos a day, the same for everyone, 8 AM to midnight, one try. The host asks, the answers pop in, then 6 seconds to tap. The clock stops if the player closes the game or leaves the app.
- Two kinds of question. "f" (fact): only the right answer counts. "c" (crowd): the most popular answer is the right one. Every answer shows how many people chose it. A wrong pick never pays, even if most people picked it.
- "3 in a row" builds with each right answer and goes back to 0 on a wrong one. The best run ever is kept in S.qzB.
- Finish: 8/10, "Top 8% today" with a chart, 10 coins a right answer, then an offer to be told at 8 AM. The final rank is ready at 8 AM and leads into the new quiz.
- 30 questions in QS = 3 days, then they come round again. Order inside a day is easy to hard. Photos of children are never used. Facts were checked by hand: check every new one before adding it.
- The host is an original character made for Yofi (quiz-art/, Canva AI image, sharpened). He speaks in bubbles; no voice yet.
- Simulated: how many people chose each answer, the number of players, everyone's scores.
- The pairs kept back for the Daily 10 go back into normal voting.
- Test: profile > Settings > "Test: Daily Quiz, next morning"."""
import sys, os, base64, json
s = open(sys.argv[1], encoding='utf8').read()
if '/* dailyquiz */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert '/* dayscore */' in s
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quiz-art')
def art(n): return 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(A, n + '.webp'), 'rb').read()).decode()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# photo, kind, question, [answers], right one, [chosen by %], what the host says after, where to centre the photo (% down)
QS = [
 # day 1
 ['x-dayeiffel', 'f', 'Which city is this?', ['Rome', 'Paris', 'London'], 1, [3, 94, 3], 'Paris, in spring.', 6],
 ['x-biscuit', 'f', 'What kind of dog is this?', ['Beagle', 'Husky', 'Corgi'], 2, [13, 6, 81], 'He’s a corgi.', 30],
 ['x-coco', 'c', 'What did the crowd name this dog?', ['Waffles', 'Teddy', 'Sir Fluff'], 1, [23, 61, 16], 'Teddy won it easily.', 35],
 ['x-lava', 'f', 'What is this cake called?', ['Lava cake', 'Brownie', 'Cheesecake'], 0, [77, 19, 4], 'Lava cake. Now I’m hungry.', 50],
 ['cove', 'c', 'What would the crowd do here first?', ['Have a nap', 'Take a photo', 'Jump in'], 2, [21, 27, 52], 'Straight in the water!', 60],
 ['x-waffle', 'f', 'Which country are thick waffles like these from?', ['Belgium', 'Austria', 'France'], 0, [68, 9, 23], 'They’re from Belgium.', 50],
 ['x-daylove', 'c', 'How long together? Guess what the crowd said.', ['3 months', '2 years', '20 years'], 0, [47, 41, 12], 'Three months, they said.', 40],
 ['x-snowy', 'f', 'What kind of dog is this?', ['Husky', 'Samoyed', 'Pomeranian'], 1, [48, 34, 18], 'It’s a Samoyed.', 40],
 ['almond', 'f', 'What kind of trees are these?', ['Olive', 'Lemon', 'Almond'], 2, [31, 28, 41], 'Almond trees in blossom.', 50],
 ['x-tilekit', 'f', 'What is a group of kittens called?', ['A gaggle', 'A kindle', 'A pack'], 1, [36, 27, 37], 'It really is a kindle.', 40],
 # day 2
 ['x-buddy', 'f', 'What kind of dog is this?', ['Beagle', 'Boxer', 'Poodle'], 0, [83, 14, 3], 'He’s a beagle.', 18],
 ['x-donut', 'c', 'What flavour does the crowd think this is?', ['Cherry', 'Strawberry', 'Bubblegum'], 1, [15, 71, 14], 'Strawberry it is.', 50],
 ['x-daybauble', 'f', 'How many arms does a real snowflake have?', ['4', '6', '10'], 1, [11, 67, 22], 'Always six.', 50],
 ['x-tilecoast', 'c', 'Where does the crowd think this is?', ['Italy', 'Spain', 'Croatia'], 0, [66, 13, 21], 'Italy, they said.', 45],
 ['goldie', 'c', 'What is this dog thinking? Match the crowd.', ['Is it dinner?', 'Best day ever', 'Throw the ball!'], 2, [18, 35, 47], 'Throw the ball!', 48],
 ['x-daypan', 'f', 'Where is most maple syrup made?', ['Quebec', 'Vermont', 'Sweden'], 0, [57, 37, 6], 'Quebec, in Canada.', 45],
 ['x-finn', 'f', 'What kind of dog is this?', ['Cocker Spaniel', 'Papillon', 'Cavalier Spaniel'], 2, [39, 12, 49], 'A Cavalier Spaniel.', 35],
 ['palms', 'c', 'One night here. What would the crowd pay?', ['$150', '$400', '$1,000'], 1, [29, 53, 18], 'Four hundred dollars!', 45],
 ['x-daypup', 'f', 'Where do Golden Retrievers come from?', ['Canada', 'Scotland', 'Germany'], 1, [42, 32, 26], 'Scotland. Like my grandad.', 35],
 ['x-rollbauble', 'f', 'Which country started Christmas trees?', ['Germany', 'England', 'Norway'], 0, [30, 21, 49], 'It was Germany.', 50],
 # day 3
 ['x-tileheart', 'f', 'How many times does your heart beat in a day?', ['1,000', '100,000', '10 million'], 1, [14, 72, 14], 'About 100,000.', 45],
 ['x-jet', 'f', 'What kind of dog is this?', ['Chihuahua', 'Pug', 'Pomeranian'], 2, [21, 4, 75], 'A Pomeranian.', 40],
 ['x-rollcake', 'c', 'Would the crowd share this cake?', ['One bite only', 'Of course', 'Never'], 2, [36, 15, 49], 'Never! Fair enough.', 50],
 ['sunburst', 'f', 'How long does sunlight take to reach us?', ['8 seconds', '8 minutes', '8 hours'], 1, [24, 64, 12], 'About 8 minutes.', 58],
 ['shades', 'c', 'What did the crowd name this dog?', ['Sandy', 'Max', 'Buddy'], 0, [58, 17, 25], 'Sandy. On the sand.', 40],
 ['x-teddy', 'f', 'How long can a puppy sleep in a day?', ['8 hours', '12 hours', '18 hours'], 2, [9, 39, 52], 'Up to 18 hours.', 35],
 ['x-daylake', 'c', 'What would the crowd do here?', ['Go hiking', 'Swim', 'Go fishing'], 0, [51, 20, 29], 'Boots on, they said.', 45],
 ['x-sky', 'f', 'What were Labradors first bred to do?', ['Herd sheep', 'Help fishermen', 'Guard homes'], 1, [38, 44, 18], 'Help fishermen.', 35],
 ['infinity', 'c', 'Which title did the crowd pick?', ['Pool with a view', 'Last swim', 'Hello, sunshine'], 0, [45, 19, 36], 'Pool with a view.', 55],
 ['x-cloud', 'f', 'Which queen made this dog famous?', ['Elizabeth II', 'Marie Antoinette', 'Victoria'], 2, [47, 24, 29], 'Queen Victoria.', 40]]
assert len(QS) == 30 and all(sum(q[5]) == 100 for q in QS) and all(q[1] == 'f' or max(q[5]) == q[5][q[4]] for q in QS)
for d in range(3): assert len({q[0] for q in QS[d * 10:d * 10 + 10]}) == 10
JS = r"""/* dailyquiz */
(() => {
  const NAME = 'Daily Quiz', N = 10, SECS = 6, COIN = 10, OPEN = 8, HOST = '@@HOST@@', HEAD = '@@HEAD@@', QS = @@QS@@;
  const $d = d => `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`, today = () => $d(new Date()), hr = () => new Date().getHours(), dayN = k => { const [y, m, d] = k.split('-').map(Number); return Math.round(Date.UTC(y, m - 1, d) / 864e5); }, num = n => n.toLocaleString('en-US'), nth = n => num(n) + (n % 100 > 10 && n % 100 < 14 ? 'th' : ['th', 'st', 'nd', 'rd'][n % 10] || 'th'), hs = t => window.__fd.hs(t);
  // S.d10 = { z: 1, d: day, q: question numbers, p: picks (-1 = no tap), left: seconds, got: coins paid, f: final rank seen, l: votes when "Later" was tapped }
  const D = () => { const g = S.d10; if (!g || typeof g !== 'object' || (g.q && !g.z)) S.d10 = { l: g && g.l }; return S.d10; }, done = () => (D().p || []).length >= N, mine = () => D().d === today();
  const ready = () => done() && !D().f && !mine() && (hr() >= OPEN || dayN(today()) - dayN(D().d) > 1), canPlay = () => hr() >= OPEN && (!mine() || !done()) && !ready();
  const deal = k => { const n = ((dayN(k) - 20817 + (S.d10o || 0)) % 3 + 3) % 3; return Array.from({ length: N }, (_, i) => n * N + i); };
  const hits = () => (D().p || []).map((a, i) => a === QS[D().q[i]][4]), wins = () => hits().filter(Boolean).length, run = () => { let n = 0; hits().forEach(x => { n = x ? n + 1 : 0; }); return n; }, best = () => { let n = 0, b = 0; hits().forEach(x => { n = x ? n + 1 : 0; b = Math.max(b, n); }); return b; };
  const crowdN = k => 900 + hs('n' + k) % 900, played = () => Math.round(crowdN(today()) * Math.min(1, .15 + (hr() - OPEN) / 16 * .85));
  // everyone else's scores: each simulated player gets each question right as often as the crowd did
  const stand = fin => { const g = D(), me = wins(); let H = [1]; g.q.forEach(q => { const p = QS[q][5][QS[q][4]] / 100, h = Array(H.length + 1).fill(0); H.forEach((v, k) => { h[k] += v * (1 - p); h[k + 1] += v * p; }); H = h; }); let up = H.slice(me + 1).reduce((a, b) => a + b, 0) + H[me] / 2;
    if (!fin) up = Math.min(.99, Math.max(up * .6, up + (hs('w' + g.d) % 7 - 3) / 100)); const n = fin ? crowdN(g.d) : Math.max(played(), 60), rank = Math.min(n, 1 + Math.round(up * n)), top = Math.max(1, Math.ceil(rank / n * 100)); return { me, n, rank, top, H, say: top <= 50 ? `Top ${top}%` : top < 96 ? `You beat ${100 - top}%` : 'A tough one' }; };
@@HIST@@@@PAGE@@  const ph = id => (window.__fd.feed().find(x => x.id === id) || {}).src || HEAD, says = t => `<div class="qz-r"><span><img src="${HEAD}" alt=""></span><div class="qz-b lf" aria-live="polite">${t}</div></div>`;
  function start() { const g = D(); if (mine() && g.q) { done() ? finish() : play(); return; }
    const d = page('qw', `${RB(NAME)}<div class="qz-b dn">Welcome to your ${NAME}!<br>${N} photos. ${SECS} seconds each.</div><img class="qz-h" src="${HOST}" alt="Your host, a golden retriever in a sparkly suit"><span class="dt-ch">${PPL}${num(played())} played today</span><button type="button" class="dt-b">Play Free</button><button type="button" class="dt-l">Later</button>`);
    snd('fan', 0); on(d, '.dt-l', () => { D().l = S.votes || 0; save(); shut(); }); on(d, '.dt-b', () => { S.d10 = { z: 1, d: today(), q: deal(today()), p: [], left: SECS }; save(); snd('pop'); play(); }); }
  function play() { const g = D(), i = g.p.length; if (i >= N) { finish(1); return; } const [id, kind, ask, A, ok, pc, line, y] = QS[g.q[i]], had = run(), fire = n => n > 1 ? `🔥 ${n} in a row` : `${i + 1} of ${N}`; let lock = 0, live = 0;
    const d = page('qp', `<div class="dt-top"><b>${NAME}</b><span class="qz-n">${fire(had)}</span><button type="button" class="dt-x" aria-label="Close">✕</button></div><div class="dt-dots">${g.q.map((_, k) => `<i class="${k < i ? (hits()[k] ? 'on' : 'no') : k === i ? 'now' : ''}"></i>`).join('')}</div>${says(ask)}<div class="qz-p"><img src="${ph(id)}" alt="" style="object-position:50% ${y}%"><span class="qz-t" role="timer" aria-label="Seconds left"><b></b></span></div><div class="qz-a">${A.map((t, k) => `<button type="button" data-k="${k}" style="--n:${k}"><u></u><b>${'ABC'[k]}</b><em>${esc(t)}</em><i>${pc[k]}%</i></button>`).join('')}</div><div class="qz-f" aria-live="polite"></div>`);
    const T = d.querySelector('.qz-t'), show = () => { T.style.setProperty('--t', g.left / SECS); T.firstChild.textContent = Math.ceil(g.left); T.classList.toggle('low', g.left <= 3); }; if (!(g.left > 0)) g.left = SECS; show();
    const B = [...d.querySelectorAll('.qz-a button')], go1 = () => { if (!T.isConnected) return; d.querySelector('.qz-a').classList.add('in'); snd('pop', 0); live = 1; let was = performance.now(); clock = setInterval(() => { const now = performance.now(), dt = Math.min(1, (now - was) / 1000); was = now; if (document.hidden || lock || !T.isConnected) return; const b = Math.ceil(g.left); g.left = Math.max(0, g.left - dt); if (Math.ceil(g.left) !== b) { save(); if (g.left > 0) snd('tick', Math.max(0, 3 - Math.ceil(g.left))); } show(); if (g.left <= 0) tap(-1); }, 100); };
    // the host gets a moment to ask before the answers and the clock start
    snd('fly'); setTimeout(go1, g.left < SECS || calm() ? 60 : 1100);
    on(d, '.dt-x', () => { save(); shut(); if (!lock) toast('Saved. Finish it before midnight.'); }); B.forEach((b, k) => { b.onclick = () => tap(k); });
    function tap(k) { if (lock || !live) return; lock = 1; stop(); const hit = k === ok; g.p.push(k); g.left = SECS; const r = run(); S.qzB = Math.max(S.qzB || 0, r); save(); try { navigator.vibrate && navigator.vibrate(12); } catch (e) {} T.style.visibility = 'hidden'; B.forEach(b => { b.disabled = true; }); if (k >= 0) { B[k].classList.add('me'); snd('pop', 1); }
      setTimeout(() => { if (!d.isConnected || !B[0].isConnected) return; d.querySelector('.qz-a').classList.add('out'); B.forEach((b, j) => { b.querySelector('u').style.width = pc[j] + '%'; }); B[ok].classList.add('y'); B[ok].querySelector('b').textContent = '✓'; if (k >= 0 && !hit) { B[k].classList.add('x'); B[k].querySelector('b').textContent = '✕'; }
        snd(hit ? 'fan' : 'land', 0); d.querySelector('.dt-dots').children[i].className = hit ? 'on' : 'no'; d.querySelector('.qz-n').textContent = fire(r); d.querySelector('.qz-b').textContent = (k < 0 ? 'Time’s up! ' : hit ? ['Yes! ', 'Got it! ', 'Correct! ', 'Well done! '][i % 4] : ['Not quite. ', 'Ooh, no. ', 'Good try. '][i % 3]) + line;
        const p = pc[ok], h = hit ? (r > 1 ? `${r} in a row!` : i ? 'Nice one!' : 'Good start!') : had > 1 ? `Your run ends at ${had}` : 'On to the next one', sub = kind === 'c' ? `${p}% of the crowd said that` : p < 50 ? `Only ${p}% got this one` : `${p}% got this one`;
        const f = d.querySelector('.qz-f'); f.innerHTML = `<div class="qz-s${hit ? '' : ' n'}">${h}<small>${sub}</small></div><button type="button" class="dt-b">${i === N - 1 ? 'See my rank' : 'Next'}</button>`; on(f, '.dt-b', () => { snd('pop'); play(); }); }, calm() ? 0 : 480); } }
  const chart = m => `<div class="q5-hb" role="img" aria-label="Everyone’s scores. You are in the marked bar.">${m.H.map((v, i) => `<i class="${i === m.me ? 'me' : ''}" style="height:${Math.max(3, v / Math.max(...m.H) * 100)}%"></i>`).join('')}</div><div class="q5-x">${m.H.map((_, i) => `<span>${i}</span>`).join('')}</div>`;
  const bye = m => { const b = best(); return m.me === N ? 'Perfect! Are you after my job?' : b >= 3 && b >= (S.qzB || 0) ? `${b} in a row is your best yet. See you tomorrow!` : b >= 3 ? `${b} in a row today. Your best is ${S.qzB}.` : 'Thanks for playing. New photos tomorrow!'; };
  function finish(now) { const g = D(), m = stand(), c = wins() * COIN, owe = c && !g.got, d = page('qf', `${RB('What a show!')}<div class="q5-b"><span>${m.me}</span>/${N}</div><div class="q5-c"><h3>${m.say} today</h3><p>${nth(m.rank)} of ${num(m.n)} players so far</p>${chart(m)}</div>${says(bye(m))}<p class="q5-8">Your final rank is ready at 8 AM</p><button type="button" class="dt-b"></button><button type="button" class="dt-l"></button>`), B = d.querySelector('.dt-b'), K = d.querySelector('.dt-l');
    const pay = () => { if (g.got) return; g.got = 1; save(); if (c) { S.gems = (S.gems || 0) + c; save(); snd('coins'); try { gemExplosion(c, { mid: 1, from: B }); } catch (e) { try { paintGems(); } catch (e2) {} } } };
    // after the coins: ask once about the 8 AM rank, on the same screen
    const after = () => { if (S.gaOn) { B.textContent = 'Keep voting'; B.onclick = vote; K.textContent = 'Share my score'; K.onclick = () => share(m); } else { B.textContent = 'Tell me at 8 AM'; B.onclick = () => { window.__gaSet(1); snd('shine', 0); vote(); setTimeout(() => toast('We’ll tell you at 8 AM'), 400); }; K.textContent = 'Keep voting'; K.onclick = vote; } };
    if (owe) { B.textContent = `Collect ${c} coins`; B.onclick = () => { B.disabled = true; pay(); setTimeout(() => { B.disabled = false; after(); }, 900); }; K.textContent = 'Share my score'; K.onclick = () => { pay(); share(m); }; } else { g.got = 1; save(); after(); }
    if (now) { const E = d.querySelector('.q5-b span'); if (calm() || !m.me) snd('land', 0); else { let z = 0; const st = () => { if (!E.isConnected) return; E.textContent = ++z; snd('tick', z); if (z < m.me) setTimeout(st, 150); else { E.parentElement.classList.add('hop'); snd(m.top <= 25 ? 'fan' : 'land', 0); } }; E.textContent = 0; setTimeout(st, 400); } } }
  function final() { const g = D(), m = stand(1), c = g.got ? 0 : wins() * COIN, open = hr() >= OPEN; g.f = 1; if (c) { S.gems = (S.gems || 0) + c; try { paintGems(); } catch (e) {} } g.got = 1; save();
    const d = page('qf', `${RB('Your final rank!')}<div class="q5-b t">${m.say.replace('You beat', 'Beat')}</div><p class="q5-o">${nth(m.rank)} of ${num(m.n)} players</p><div class="q5-c"><h3>${m.me} out of ${N}</h3>${c ? `<p>${c} coins added to your balance</p>` : ''}${chart(m)}</div>${says(open ? 'Good morning! Ready for ten new photos?' : 'Nice playing. The next show is at 8 AM.')}<button type="button" class="dt-b">${open ? 'Play today’s quiz' : 'Keep voting'}</button><button type="button" class="dt-l">Share my score</button>`); snd(m.top <= 25 ? 'fan' : 'land', 0); on(d, '.dt-b', () => { if (open) start(); else vote(); }); on(d, '.dt-l', () => share(m)); }
  function share(m) { const [y, mo, dd] = D().d.split('-').map(Number), when = new Date(y, mo - 1, dd).toLocaleDateString([], { day: 'numeric', month: 'long' }), H = hits(), rk = m.top <= 50 ? ` · ${m.say}` : '', row = a => a.map(x => x ? '🟨' : '⬛').join(''), txt = `Yofi ${NAME} · ${when}\n${row(H.slice(0, 5))}\n${row(H.slice(5))}\n${m.me} out of ${N}${rk}\nCan you beat me?`;
    const d = page('sh', `<div class="dt-c big"><span class="dt-wm">Yofi</span><p>${NAME} · ${when}</p><div class="dt-g">${H.map(x => `<i class="${x ? 'y' : 'n'} up">${x ? '✓' : '✕'}</i>`).join('')}</div><b>${m.me} out of ${N}</b>${rk ? `<p class="q5-r">${m.say}</p>` : ''}<p>Can you beat me?</p></div><button type="button" class="dt-b">Send to a friend</button><button type="button" class="dt-l">Back to voting</button>`);
    const copy = async () => { try { await navigator.clipboard.writeText(txt); toast('Score copied. Paste it to a friend.'); } catch (e) { toast('Take a screenshot to share it'); } };
    on(d, '.dt-l', vote); on(d, '.dt-b', async () => { try { if (navigator.share) { await navigator.share({ text: txt }); return; } } catch (e) { if (e && e.name === 'AbortError') return; } copy(); }); }
  window.__d10 = { start, finish, final, deal, stand, QS, ready, canPlay, day: n => { S.d10o = n; S.d10 = { z: 1, d: today(), q: deal(today()), p: [], left: SECS }; play(); } };
  // ---- its place on Vote: over the mission card ----
  function tick() { const old = document.getElementById('d10Bar'), off = () => { if (old) old.remove(); }; if (!S || !S.user || !window.__fd) return off(); const m = S.mr || {}, v = S.votes || 0, g = D(), pn = document.getElementById('panes'), c = document.getElementById('gmV'), sh = document.getElementById('shell');
    const st = ready() ? 'rank' : mine() && done() && !g.got ? 'done' : canPlay() && (m.lv > 1 || m.i >= 1) && !(g.l != null && v - g.l < 20 && v >= g.l) ? (mine() && g.q ? 'on' : 'new') : '';
    if (!st || !pn || pn.dataset.at !== 'judge' || !c || !c.getBoundingClientRect().height || document.querySelector('#coach.on, #sheet.on, #flow.on, #dp, #fv, #raid, #pp, #alp, .gm-pop, .jb-pop, #gaLock, #gaBar, #d10')) return off();
    let b = old; const n = st === 'on' ? g.p.length : 0; if (b && b.dataset.s !== st + n) { b.remove(); b = null; }
    if (!b) { b = document.createElement('button'); b.type = 'button'; b.id = 'd10Bar'; b.dataset.s = st + n; b.innerHTML = `<span class="db-tab">${st === 'rank' ? 'Good morning' : st === 'done' ? 'All done' : 'New today'}</span><span class="db-hd"><img src="${HEAD}" alt=""></span><span class="db-tx"><b>${st === 'rank' ? 'Final rank is in!' : NAME}</b><u>${st === 'rank' || st === 'done' ? 'See my rank' : st === 'on' ? `Finish · ${N - n} left` : 'Play free'}</u></span>${st === 'rank' ? '' : `<span class="db-c"><i class="mr-coin" aria-hidden="true">★</i><small>${st === 'done' ? 'Collect' : 'Up to ' + N * COIN}</small></span>`}`; b.onclick = () => { b.remove(); if (st === 'rank') final(); else start(); }; sh.appendChild(b); }
    const a = c.getBoundingClientRect(), o = sh.getBoundingClientRect(); Object.assign(b.style, { left: a.left - o.left + 'px', top: a.top - o.top + 'px', width: a.width + 'px', height: a.height + 'px' }); }
  setInterval(() => { try { tick(); } catch (e) {} }, 400);
  window.__d10Test = () => { if (!done()) { toast(`Play today’s ${NAME} first`); return; } if (D().f) { toast(`You’ve seen this one. Play the new ${NAME}.`); return; } if (mine()) { D().d = $d(new Date(Date.now() - 864e5)); S.d10o = (S.d10o || 0) + 1; save(); } final(); };
})();

"""
HIST = r"""  // ---- screens ----
  const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches, snd = (...a) => window.__snd(...a), rib = t => window.__dstRib(t).replace(/id="(\w+)"/g, 'id="$1D"').replace(/#(\w+)\)/g, '#$1D)').replace(/href="#(\w+)"/g, 'href="#$1D"'); let clock = 0; const stop = () => { clearInterval(clock); clock = 0; };
  const shut = f => { stop(); const d = document.getElementById('d10'); if (d) { d.classList.add('out'); setTimeout(() => { d.remove(); if (f) f(); }, 220); } };
"""
PAGE = r"""  const page = (cls, h) => { stop(); let d = document.getElementById('d10'); if (!d) { d = document.createElement('div'); d.id = 'd10'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-label', NAME); document.getElementById('shell').appendChild(d); } d.className = cls; d.innerHTML = `<div class="dt-in">${h}</div>`; d.querySelectorAll('.dt-rb textPath').forEach(x => { x.textContent = d.querySelector('.dt-rb').dataset.t; });
    const r = d.querySelector('.dt-in'), fit = () => { r.style.zoom = ''; r.style.minHeight = '0'; if (r.scrollHeight > d.clientHeight) { let z = 1; for (let i = 0; i < 6; i++) { const h = r.getBoundingClientRect().height; if (h <= d.clientHeight + 1) break; z = Math.max(.6, z * d.clientHeight / h - .005); r.style.zoom = z.toFixed(3); } } else r.style.minHeight = ''; }; fit(); return d; };
  const RB = t => `<div class="dt-rb" data-t="${t}">${rib(t)}</div>`, on = (d, q, f) => { const e = d.querySelector(q); if (e) e.onclick = f; }, vote = () => shut(() => { try { go('judge'); } catch (e) {} });
  const PPL = '<svg viewBox="0 0 34 26" aria-hidden="true"><g fill="#FFF09A"><circle cx="12" cy="7" r="6"/><path d="M1 25c0-7 4-11 11-11s11 4 11 11z"/><circle cx="24" cy="9" r="4.500"/><path d="M25 25c0-4-1-7-3-9.500 1-.5 1.500-.5 2.500-.5 5 0 8.500 3.500 8.500 10z"/></g></svg>';
"""
JS = JS.replace('@@HIST@@', HIST).replace('@@PAGE@@', PAGE).replace('@@HOST@@', art('host')).replace('@@HEAD@@', art('head')).replace('@@QS@@', json.dumps(QS, ensure_ascii=False))
R("const kept = (a, b) => hs('d10' + key(a, b)) % 10 < 3;", "const kept = () => false;")
i = s.index("/* daily10 */\n(() => {"); j = s.index("/* grabalert */\n(() => {", i); s = s[:i] + '/* daily10 */ /* dayscore */ ' + JS + s[j:]
R('Test: Daily 10, next morning', 'Test: Daily Quiz, next morning')
B = 'html body:is(#dtA,#dtB,#dtC,body) '; Q = B + '#d10#d10 '; F = "font-variation-settings:'opsz' 9"; N = '"Nunito Sans",sans-serif'
css = '\n'.join([
 Q + '.qz-b{position:relative;padding:13px 18px;border-radius:22px;background:#fff;box-shadow:0 8px 16px -8px rgba(0,15,80,.6);font:900 21px/1.25 ' + N + ';color:#0B1238}', Q + '.qz-b.dn{margin-top:6px;animation:qzP .4s cubic-bezier(.3,1.6,.5,1)}', '@keyframes qzP{from{transform:scale(.7);opacity:0}}', Q + '.qz-b.dn::after{content:"";position:absolute;left:50%;bottom:-13px;margin-left:-14px;border:14px solid transparent;border-top-color:#fff;border-bottom:0}', Q + '.qz-b.lf::after{content:"";position:absolute;left:-11px;top:50%;margin-top:-11px;border:11px solid transparent;border-right-color:#fff;border-left:0}',
 Q + '.qz-h{display:block;height:min(42vh,340px);width:auto;margin:14px 0 -14px;-webkit-mask:linear-gradient(#000 86%,transparent);mask:linear-gradient(#000 86%,transparent);transform-origin:50% 100%;animation:qzB 2.4s ease-in-out infinite}', '@keyframes qzB{0%,100%{transform:rotate(-1.200deg)}50%{transform:translateY(-6px) rotate(1.200deg)}}', B + '#d10#d10.qw .dt-ch{position:relative;margin:0 0 14px}',
 Q + '.dt-dots{margin:12px 0}', Q + '.dt-dots i.no{background:#00218F}', Q + '.qz-n{font-weight:900;color:#FFE25A;white-space:nowrap}',
 Q + '.qz-r{display:flex;align-items:center;gap:14px;width:100%;max-width:400px;height:76px;margin-bottom:12px}', Q + '.qz-r>span{flex:none;box-sizing:border-box;width:76px;height:76px;border:4px solid #FFD52E;border-radius:50%;overflow:hidden}', Q + '.qz-r>span img{display:block;width:100%;height:100%;object-fit:cover}', Q + '.qz-r .qz-b{flex:1;min-width:0;padding:11px 14px;text-align:left;font-size:19px}',
 Q + '.qz-p{position:relative;box-sizing:border-box;width:100%;height:min(27.500vh,260px);border:5px solid #fff;border-radius:26px;overflow:hidden;background:#fff;box-shadow:0 12px 22px -8px rgba(0,15,80,.6)}', Q + '.qz-p img{display:block;width:100%;height:100%;object-fit:cover;border-radius:20px}',
 Q + '.qz-t{position:absolute;right:9px;top:9px;width:58px;height:58px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle,#00218F 60%,transparent 62%),conic-gradient(#FFD52E calc(var(--t)*360deg),rgba(255,255,255,.8) 0)}', Q + '.qz-t b{font:900 26px/1 ' + N + ';color:#fff}', Q + '.qz-t.low b{color:#FFD52E}',
 Q + '.qz-a{display:grid;gap:10px;width:100%;margin-top:14px}', Q + '.qz-a button{position:relative;display:flex;align-items:center;gap:13px;height:56px;padding:0 16px 0 9px;border:0;border-radius:18px;background:#fff;box-shadow:0 4px 0 #A9C2F2;overflow:hidden;font:900 21px/1 ' + N + ';color:#0B1238;text-align:left;opacity:0;visibility:hidden}', Q + '.qz-a.in button{opacity:1;visibility:visible;animation:qzA .3s calc(var(--n)*60ms) cubic-bezier(.3,1.5,.5,1) backwards}', '@keyframes qzA{from{transform:translateY(24px);opacity:0}}', Q + '.qz-a button:active{transform:translateY(3px)}',
 Q + '.qz-a b{position:relative;flex:none;width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:#1B4CC4;font:900 21px/1 ' + N + ';color:#fff}', Q + '.qz-a u{position:absolute;left:0;top:0;bottom:0;width:0;background:#D5E1FA;transition:width .6s ease-out}', Q + '.qz-a :is(em,i){position:relative;font-style:normal;white-space:nowrap}', Q + '.qz-a i{margin-left:auto;visibility:hidden}', Q + '.qz-a.out i{visibility:visible}',
 Q + '.qz-a .me{box-shadow:0 0 0 4px #8FC0FF}', Q + '.qz-a .y{box-shadow:0 0 0 4px #FFD52E,0 0 20px rgba(255,225,80,.6)}', Q + '.qz-a .y u{background:#FFE98A}', Q + '.qz-a .y b{background:#1F9A3C}', Q + '.qz-a .x b{background:#C8402F}',
 Q + '.qz-f{width:100%;height:142px;margin-top:auto;padding-top:14px;display:flex;flex-direction:column;align-items:center;box-sizing:border-box}', Q + '.qz-s{font:900 26px/1.1 Fraunces,serif;' + F + ';color:#FFE25A;text-shadow:0 3px 3px rgba(0,20,90,.45);white-space:nowrap;animation:qzP .35s cubic-bezier(.3,1.6,.5,1)}', Q + '.qz-s.n{color:#fff}', Q + '.qz-s small{display:block;margin-top:4px;font:800 17px/1.3 ' + N + ';color:#fff;text-shadow:none}', Q + '.qz-f .dt-b{height:62px}', B + '#d10#d10.qp .dt-in{padding-bottom:18px}',
 Q + '.q5-b{font:900 88px/.95 Fraunces,serif;' + F + ';letter-spacing:-2px;color:#fff;text-shadow:0 2px 0 #C9DBFF,0 5px 0 #0B57E8,0 9px 12px rgba(0,20,100,.5);white-space:nowrap}', Q + '.q5-b.t{font-size:60px;margin-top:10px}', Q + '.q5-b.hop{animation:dtHop .3s ease-out}', Q + '.q5-o{margin:8px 0 0}',
 Q + '.q5-c{box-sizing:border-box;width:100%;max-width:400px;margin:12px 0 14px;padding:12px 16px;border-radius:24px;background:#FFFDF5;border:3px solid #EBC667}', Q + '.q5-c h3{margin:0;font:900 33px/1.1 Fraunces,serif;' + F + ';color:#1B4CC4;white-space:nowrap}', Q + '.q5-c p{margin:3px 0 0;font-size:16.5px;color:#0B1238}',
 Q + '.q5-hb{display:flex;align-items:flex-end;gap:5px;height:66px;margin-top:34px}', Q + '.q5-hb i{position:relative;flex:1;border-radius:6px 6px 0 0;background:#BFD0F5}', Q + '.q5-hb i.me{z-index:1;background:#FFC400}', Q + '.q5-hb i.me::after{content:"You";position:absolute;z-index:2;left:50%;bottom:calc(100% + 5px);transform:translateX(-50%);padding:4px 10px 5px;border-radius:99px;background:#07164F;color:#fff;font:900 14px/1 ' + N + ';font-style:normal}', Q + '.q5-x{display:flex;gap:5px;margin-top:5px;font:800 14px/1 ' + N + ';color:#0B1238}', Q + '.q5-x span{flex:1;text-align:center}',
 Q + '.q5-8{margin:0 0 12px;font-size:17px}', Q + '.dt-c.big .q5-r{font:900 26px/1.2 Fraunces,serif;' + F + ';color:#1B4CC4}',
 B + '#d10Bar .db-hd{flex:none;box-sizing:border-box;width:68px;height:68px;border:3px solid #FFD52E;border-radius:50%;overflow:hidden;box-shadow:0 3px 7px rgba(10,20,60,.35)}', B + '#d10Bar .db-hd img{display:block;width:100%;height:100%;object-fit:cover}',
 '@media (prefers-reduced-motion:reduce){' + Q + '*{animation:none!important}}'])
i = s.rfind('</body>'); s = s[:i] + '<style>/* dailyquiz css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('dailyquiz ok')
