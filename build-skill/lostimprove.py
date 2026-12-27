"""Lost a Photo Duel: improve the photo, then a rematch (Dec 27, 13:36-13:41, from the approved mock-ups). Runs last, after twoperlevel.py.
usage: python3 lostimprove.py in.html out.html
- Losing panel: gold "Improve Milo · 150" (biggest gain, applied at once) with "Milo is just 2 points from Diamond!", link "Rematch · 100 coins" or "Rematch · $1".
- Not enough coins: blue "Vote to earn coins". Photo at 90 or in a competition: Rematch is the main button. Poisoned photo: the rematch uses another photo, or the link goes back to voting.
- Glow-up after a coin loss: "Rematch · 100". After a cash loss (or a poisoned photo, or short of coins): "Back to voting", with Keep original as the link. It never leads from a cash loss into another cash bet."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* lostimprove */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
i = s.index("const e = U('.pen'); [$('#gbNext') || $('#gbCash'), $('#gbVote') || $('#gbAgain')]"); a = "      document.querySelectorAll('#sheetBody [data-shclose]').forEach(b => b.onclick = () => closeSheet());\n"; j = s.index(a, i)
s = s[:j] + r'''      /* lostimprove */ if (!won && !JD && !free && !opt.revenge && !nx && U('.pen')) try { const p = (S.photos || []).find(x => x.id === mine.id), now = Date.now(), CN = DC.CO(), main = $('#gbCash'), link = $('#gbVote'), fit = x => x.s && !x.card && !x.heldBy && x.s.total >= CFG.QUALIFY && !(x.psn > now), other = (S.photos || []).some(fit), LI0 = window.__li, nm = p ? LI0.name(p) : '';
        const best = p && LI0.best(p), rich = CASH || (S.gems || 0) >= stake, vote = () => { closeSheet(); go('judge'); };
        const again = () => { closeSheet(); window.__dxCur = CASH ? 'cash' : 'gems'; window.__h2hMe = p && fit(p) ? p.id : ((S.photos || []).find(fit) || {}).id; if (!CASH) { window.__dxO = o; window.__rvNext = rv.src; } setTimeout(() => window.__toDuel('h2h'), 280); };
        const paint = (b, tone, h, f) => { b.className = b.className.replace(/\bpay-\w+/g, '') + ' li-' + tone; b.innerHTML = `<span class="li-t">${h}</span>`; LI0.tone(b, tone); b.onclick = f; }, setLink = () => { if (other && rich) { link.textContent = CASH ? `Rematch · ${$$(stake)}` : `Rematch · ${stake} coins`; link.onclick = again; } else { link.textContent = 'Back to voting'; link.onclick = vote; } };
        if (best) { const lv = [70, 80, 90].find(x => p.s.total < x), left = lv - p.s.total; U('.pen p').insertAdjacentHTML('afterend', `<p class="li-n"><em>${nm}</em> is ${left <= 5 ? 'just ' : ''}${left} point${left === 1 ? '' : 's'} from ${LI0.lv[lv]}!</p>`); setLink();
          if ((S.gems || 0) >= best.price) paint(main, 'gold', `Improve ${nm} · ${CN}${best.price}`, () => { closeSheet(); window.__imr = { pid: p.id, coin: !CASH, o, src: rv.src, stake }; LI0.go(p, best); });
          else { paint(main, 'blue', 'Vote to earn coins', vote); if (link.textContent === 'Back to voting') link.style.display = 'none'; } }
        else if (other && rich) { paint(main, CASH ? 'green' : 'gold', CASH ? `Rematch · ${$$(stake)}` : `Rematch · ${CN}${stake}`, again); }
        else { paint(main, 'blue', CASH ? 'Back to voting' : 'Vote to earn coins', vote); link.style.display = 'none'; }
        const sp = main.querySelector('.li-t'), w = main.clientWidth - 26; let z = 27; while (sp && sp.offsetWidth > w && z > 17) { z -= 1; sp.style.setProperty('font-size', z + 'px', 'important'); } } catch (e) { console.error('lost', e); }
''' + s[j:]
# the glow-up that follows
R("im2Render = function () { try { return im3Render(); }", '''window.__li = { tone: (b, t) => { const T = { gold: ['linear-gradient(#FFE57A,#FFCB24 55%,#FFB800)', 'inset 0 0 0 1.5px #E3A91E,inset 0 3px 0 rgba(255,255,255,.55),0 5px 0 #C5860F', '#0B1550'], blue: ['linear-gradient(#3E8BFF,#1450E6 52%,#0A35C2)', 'inset 0 2px 0 rgba(255,255,255,.4),inset 0 0 0 1.5px #0A2F9C,0 5px 0 #08267E', '#fff'], green: null }[t]; if (!T) return; const st = { background: T[0], 'box-shadow': T[1], color: T[2], 'text-shadow': 'none', 'border-color': 'transparent' }; for (const k in st) b.style.setProperty(k, st[k], 'important'); b.querySelectorAll('span').forEach(e => e.style.setProperty('color', T[2], 'important')); }, lv: IM3.LV, name: p => esc(alName(p)), best: p => p.s && p.s.total < 90 && !photoLock(p) ? im2Opts(p).filter(x => !x.max).sort((x, y) => y.gain - x.gain || p.s[x.part] - p.s[y.part])[0] || null : null, go: (p, o) => { S.cur = p.id; TU_GAL = false; IM3RES = null; save(); go('studio'); setTimeout(() => { IM2PID = p.id; im3Apply(p, o); }, 650); } };
im2Render = function () { try { return im3Render(); }''')
R("  const again = IM3CTX && IM3CTX.push ? (() => {", "  const LI = !IM3CTX && window.__imr && window.__imr.pid === p.id ? window.__imr : null, LIr = LI && LI.coin && !(p.psn > Date.now()) && v1 >= CFG.QUALIFY && (S.gems || 0) >= LI.stake;\n  const again = IM3CTX && IM3CTX.push ? (() => {")
R("  const box = st.querySelector('#i3Cmp'), b = box.querySelector('img.b')", """  if (LI) { const u = st.querySelector('#i3Use'), k = st.querySelector('#i3Keep'); u.innerHTML = LIr ? `<span>Rematch</span><em><i class="im3-coin"></i>${LI.stake}</em>` : '<span>Back to voting</span>'; if (!LIr) window.__li.tone(u, 'blue'); if (LIr && k) k.textContent = 'Back to voting'; }
  const box = st.querySelector('#i3Cmp'), b = box.querySelector('img.b')""")
R("  if (st.querySelector('#i3Keep')) st.querySelector('#i3Keep').onclick = () => { const o = R.before;", """  const liOut = () => { window.__imr = null; IM3RES = null; save(); try { galCheck(); } catch (e) {} try { paintEnhBadge(); } catch (e) {} go('judge'); };
  if (LI) st.querySelector('#i3Use').onclick = () => { liOut(); if (LIr) { window.__dxCur = 'gems'; window.__h2hMe = p.id; window.__dxO = LI.o; window.__rvNext = LI.src; setTimeout(() => window.__toDuel('h2h'), 250); } };
  if (LIr && st.querySelector('#i3Keep')) st.querySelector('#i3Keep').onclick = liOut;
  else if (st.querySelector('#i3Keep')) st.querySelector('#i3Keep').onclick = () => { window.__imr = null; const o = R.before;""")
css = r'''
@ #gb .pen .li-n{margin:4px 0 9px!important;font:900 17px/1.2 "Nunito Sans",sans-serif!important;color:#1450D8!important} @ #gb .pen .li-n em{font:italic 900 18.5px/1 Fraunces,Georgia,serif;color:#8E2530}
@ #gb .pen .li-t{display:inline-flex;align-items:center;white-space:nowrap;font-size:27px!important;line-height:1}
@ #gb .pen .li-gold{background:linear-gradient(#FFE57A,#FFCB24 55%,#FFB800)!important;box-shadow:inset 0 0 0 1.5px #E3A91E,inset 0 3px 0 rgba(255,255,255,.55),0 5px 0 #C5860F!important;color:#0B1550!important;text-shadow:none!important;border-color:transparent!important}
@ #gb .pen .li-blue,@ #studio .im3-go.li-blue{background:linear-gradient(#3E8BFF,#1450E6 52%,#0A35C2)!important;box-shadow:inset 0 2px 0 rgba(255,255,255,.4),inset 0 0 0 1.5px #0A2F9C,0 5px 0 #08267E!important;color:#fff!important;border-color:transparent!important} @ #studio .im3-go.li-blue *{color:#fff!important}
@ #gb .pen .li-green{background:linear-gradient(#4DBB74,#237D43)!important;box-shadow:inset 0 0 0 2px #1B6B38,0 5px 0 #15552C!important;color:#fff!important}
'''
P = 'html:is(#liA1,#liB1,#liC1,#liD1,#liI1,#liJ1,#liM1,#liO1,#liQ1,#liS1,html) body:is(#liE1,#liF1,#liG1,#liH1,#liK1,#liL1,#liN1,#liR1,#liT1,body) '
css = css.replace('@ .', P + '.').replace('@ #', P + '#')
i = s.rfind('</body>'); s = s[:i] + '<style>/* lostimprove css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('lostimprove ok')
