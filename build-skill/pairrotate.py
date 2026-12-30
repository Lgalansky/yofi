"""No repeated pairs, and a vote count for every pair (Dec 30, 14:35, Larry: "We cannot ever show the same pair we need to rotate the pairs and count the number of correct votes per showing"). Runs last, after firstpair.py.
usage: python3 pairrotate.py in.html out.html
- The voting feed remembers every pair a player has seen (S.pq.s, kept between visits) and never deals one twice while an unseen one is left. A pair shown but not voted on is the same showing: it waits. Photos rotate too: the least shown go first, the category changes when it can, and a photo rests for a few votes.
- Every pair keeps its own count: shown, and votes for each photo (S.pc). The winner is the photo with more votes before this vote, so the same pair always has the same winner. "Correct per showing" is the winner's votes divided by showings. Simulated: each pair starts with 40 to 79 earlier votes; about 7 in 10 pairs are clear and 3 in 10 close.
- 23 pictures that were already in the app join the feed until real photos arrive (FEED below). They are not used as rivals.
- When every pair has been seen the one seen longest ago comes back. At launch this must not happen: 28 photos in each of 7 categories is 2,646 pairs.
- profile > Settings > "Test: pair counts" lists them.
- Not covered: Judge Duel and the championships still deal their own pairs.
- For launch: counts live on the server, and a new pair has no winner until enough people have voted; decide what the first voters are paid."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* pairrotate */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert '/* firstpair */' in s
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
JS = r"""  /* pairrotate */ {
    const W = (g, k) => (window[g] || {})[k], T = c => { try { return window.__spPic('sp-' + c + '-tile'); } catch (e) { return ''; } }, OUT2 = ['hatdog', 'feast', 'city', 'surf', 'beachdog', 'tiger', 'villa'], KEEP = 6;
    // id, name, category, picture, my estimate of how good it is
    const EX = () => [['biscuit', 'Biscuit', 'Pets', W('__ALBIMG', 'biscuit'), 88], ['buddy', 'Buddy', 'Pets', W('__ALBIMG', 'buddy'), 78], ['cloud', 'Cloud', 'Pets', W('__ALBIMG', 'cloud'), 84], ['coco', 'Coco', 'Pets', W('__ALBIMG', 'coco'), 76], ['finn', 'Finn', 'Pets', W('__ALBIMG', 'finn'), 90], ['jet', 'Jet', 'Pets', W('__ALBIMG', 'jet'), 82], ['sky', 'Sky', 'Pets', W('__ALBIMG', 'sky'), 86], ['snowy', 'Snowy', 'Pets', W('__ALBIMG', 'snowy'), 74], ['teddy', 'Teddy', 'Pets', W('__ALBIMG', 'teddy'), 87], ['tilekit', 'Green eyes', 'Pets', T('pets'), 91], ['daypup', 'Happy pup', 'Pets', W('__hhDay', 'Pets'), 85],
      ['daypan', 'Strawberry stack', 'Food', W('__hhDay', 'Food'), 86], ['rollcake', 'Berry slice', 'Food', W('__rollPic', 'Food'), 83], ['donut', 'Pink donut', 'Food', W('__SETIMG', 'donut'), 74], ['lava', 'Lava cake', 'Food', W('__SETIMG', 'cake'), 88], ['waffle', 'Waffles', 'Food', W('__SETIMG', 'waffle'), 71],
      ['dayeiffel', 'Paris in spring', 'Travel', W('__hhDay', 'Travel'), 87], ['tilecoast', 'Coast town', 'Travel', T('travel'), 90], ['daylake', 'Mountain lake', 'Nature', W('__hhDay', 'Nature'), 89],
      ['daybauble', 'Red bauble', 'Festive', W('__hhDay', 'Festive'), 80], ['rollbauble', 'Snowy tree', 'Festive', W('__rollPic', 'Festive'), 84], ['daylove', 'Golden hour', 'Love', W('__hhDay', 'Love'), 83], ['tileheart', 'Heart hands', 'Love', T('love'), 88]];
    const hs = t => { let h = 2166136261; for (const c of String(t)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }, key = (a, b) => a.id < b.id ? a.id + '|' + b.id : b.id + '|' + a.id;
    let F = null; const feed = () => { if (F) return F; const L = SEED.filter(x => x.src && !OUT2.includes(x.id)), own = SEED.map(x => x.owner).filter(Boolean);
      EX().forEach(([id, title, cat, src, sc], i) => { if (src) L.push({ id: 'x-' + id, title, cat, src, score: sc, raw: sc, cc: {}, owner: own[i % own.length], crowd: sc / 10 }); }); if (document.readyState !== 'loading' && L.length > 30) F = L; return L; };
    const Q = () => (S.pq && typeof S.pq === 'object' && S.pq.s ? S.pq : (S.pq = { s: {}, n: 0, c: '', j: -1, r: [] }));
    // the opening votes before sign-up use these four; they count as seen
    const OPEN = ['cove|infinity', 'pineroad|sunburst', 'almond|palms', 'disco|hugs'];
    const pick = () => { const q = Q(), L = feed(), mine = new Set((S.photos || []).flatMap(p => [p.src, p.orig, p.seedSrc])), by = {}, all = []; L.forEach(x => { if (!mine.has(x.src)) (by[x.cat] = by[x.cat] || []).push(x); });
      if (S.fvV && !q.o) { q.o = 1; OPEN.forEach(k => { if (!q.s[k]) q.s[k] = ++q.n; }); }
      Object.values(by).forEach(g => { for (let i = 0; i < g.length; i++) for (let j = i + 1; j < g.length; j++) all.push([g[i], g[j]]); }); if (!all.length) return null;
      const seen = {}; Object.keys(q.s).forEach(k => k.split('|').forEach(id => { seen[id] = (seen[id] || 0) + 1; }));
      let P = all.filter(p => !q.s[key(p[0], p[1])]); if (!P.length) { const o = all.slice().sort((a, b) => q.s[key(a[0], a[1])] - q.s[key(b[0], b[1])])[0]; q.again = (q.again || 0) + 1; return o; }
      const last = q.r[q.r.length - 1], lc = last && (L.find(x => x.id === last) || {}).cat; { const t = P.filter(p => p[0].cat !== lc); if (t.length) P = t; } { const t = P.filter(p => !q.r.includes(p[0].id) && !q.r.includes(p[1].id)); if (t.length) P = t; }
      const cs = {}; P.forEach(p => { cs[p[0].cat] = (cs[p[0].cat] || 0) + 1; }); let r = Math.random() * P.length, c = ''; for (const k in cs) { c = k; if ((r -= cs[k]) < 0) break; } P = P.filter(p => p[0].cat === c);
      const w = p => (seen[p[0].id] || 0) + (seen[p[1].id] || 0) + Math.random() * .9; let b = P[0], bw = 1e9; P.forEach(p => { const x = w(p); if (x < bw) { bw = x; b = p; } }); return Math.random() < .5 ? b : [b[1], b[0]]; };
    const old = seedPair; seedPair = function () { try { const q = Q(), j = S.jIdx || 0; if (q.c && q.j === j) { const [a, b] = q.c.split('>'), L = feed(), x = L.find(o => o.id === a), y = L.find(o => o.id === b); if (x && y) return [x, y]; }
        const p = pick(); if (p) { q.c = p[0].id + '>' + p[1].id; q.j = j; q.s[key(p[0], p[1])] = ++q.n; q.r = q.r.concat(p[0].id, p[1].id).slice(-KEEP); save(); return p; } } catch (e) {} return old.apply(this, arguments); };
    // ---- the count kept for each pair: [shown, votes for the first id, votes for the second] ----
    const sc = x => x.score || 75, start = k => { const [i, j] = k.split('|'), L = feed(), a = L.find(x => x.id === i) || {}, b = L.find(x => x.id === j) || {}, h = hs(k), n = 40 + h % 40, d = sc(a) - sc(b), up = d ? d > 0 : h & 64, m = h % 10 < 3 ? 4 + (h >>> 4) % 5 : 12 + (h >>> 4) % 21; let v = Math.round(n * (50 + (up ? m : -m)) / 100); if (Math.abs(2 * v - n) < 2) v += up ? 1 : -1; return [n, v, n - v]; };
    const cnt = k => ((S.pc && S.pc[k]) || start(k));
    window.__pcPct = p => { const k = key(p[0], p[1]), c = cnt(k), a = Math.round(c[1] / c[0] * 100), f = k.split('|')[0] === p[0].id, up = c[1] > c[2], x = up ? Math.max(51, a) : Math.min(49, a); return f ? x : 100 - x; };
    window.__pcAdd = (p, i) => { const k = key(p[0], p[1]), c = cnt(k).slice(), f = k.split('|')[0] === p[i].id; c[0]++; c[f ? 1 : 2]++; (S.pc = S.pc && typeof S.pc === 'object' ? S.pc : {})[k] = c; };
    window.__pcSheet = () => { const q = Q(), L = feed(), by = {}; L.forEach(x => { by[x.cat] = (by[x.cat] || 0) + 1; }); const tot = Object.values(by).reduce((a, n) => a + n * (n - 1) / 2, 0), ks = Object.keys(S.pc || {}).sort((a, b) => (q.s[b] || 0) - (q.s[a] || 0));
      openSheet(`<h2>Pair counts</h2><p class="sub">You’ve seen ${Object.keys(q.s).length} of ${tot} pairs. ${q.again ? `${q.again} came back because all had been seen.` : 'None has come back.'}</p><div class="pcl">${ks.map(k => { const c = S.pc[k], [i, j] = k.split('|').map(id => L.find(x => x.id === id)), w = Math.max(c[1], c[2]); return !i || !j ? '' : `<div><span class="${c[1] > c[2] ? 'w' : ''}"><img src="${i.src}" alt=""><b>${c[1]}</b></span><span class="${c[2] > c[1] ? 'w' : ''}"><img src="${j.src}" alt=""><b>${c[2]}</b></span><p><b>${Math.round(w / c[0] * 100)}% right</b><small>${w} correct of ${c[0]} showings</small></p></div>`; }).join('') || '<p class="sub">Vote on a few pairs first.</p>'}</div>`); };
  }
"""
i = s.index('  /* firstpair */ setTimeout('); s = s[:i] + JS + s[i:]
R("const pctA = Math.max(12, Math.min(88, Math.round(50 + (ca - cb) * 12 + (Math.random() * 30 - 15)))), pct = [pctA, 100 - pctA];\n  const agree", "const pctA = window.__pcPct ? window.__pcPct(pair) : Math.max(12, Math.min(88, Math.round(50 + (ca - cb) * 12))), pct = [pctA, 100 - pctA]; if (window.__pcAdd) window.__pcAdd(pair, pick);\n  const agree")
R('<button class="btn quiet block" id="mGa">', '<button class="btn quiet block" id="mPc">Test: pair counts</button><button class="btn quiet block" id="mGa">')
R("  if ($('#mGa')) $('#mGa').onclick =", "  if ($('#mPc')) $('#mPc').onclick = () => window.__pcSheet();\n  if ($('#mGa')) $('#mGa').onclick =")
P = 'html body:is(#pcA,#pcB,#pcC,body) .pcl'
css = '\n'.join([P + '>div{display:flex;align-items:center;gap:10px;padding:9px 0;border-top:1px solid #E8DCC2}', P + ' span{position:relative;flex:none;width:64px;height:78px}', P + ' img{width:100%;height:100%;border-radius:11px;object-fit:cover;display:block}',
 P + ' span b{position:absolute;right:-5px;bottom:-5px;min-width:26px;padding:2px 5px;border-radius:99px;background:#8791A6;color:#fff;font:900 14px/1.35 "Nunito Sans",sans-serif;text-align:center}', P + ' span.w b{background:#2F8F4E}', P + ' p{margin:0 0 0 4px}', P + ' p b{display:block;font:900 19px/1.2 Fraunces,serif;color:#0B1238}', P + ' p small{font:800 14px/1.3 "Nunito Sans",sans-serif;color:#4A5570}'])
i = s.rfind('</body>'); s = s[:i] + '<style>/* pairrotate css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('pairrotate ok')
