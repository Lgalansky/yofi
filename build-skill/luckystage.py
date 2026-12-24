# Skill preview (Dec 24, user, two Lucky Box screenshots: "These 2 are different styles and fonts"): Lucky Box and Mystery Drop use the shared
#  prize pop. Before the pick: "Tap a gift to win up to / 150 coins", three gifts, the odds. After: the same card at the same size says
#  "You got / +45 coins", the gifts turn into their coins and the odds make way for a gold Collect button. Odds and prizes are unchanged.
# Usage: python3 build-skill/luckystage.py in.html out.html   (preview: after photohold.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* luckystage */' in s: sys.exit('luckystage already applied')
i = s.index("  const GIFT = (f, d) => `<svg class=\"lb-gift\""); j = s.index("</svg>`;", i) + len("</svg>`;"); g = s[i:j]
s = s[:i] + "  const GIFT = window.__lbGift;" + s[j:]
i = s.index("const comboNext = n =>"); s = s[:i] + g.replace("  const GIFT =", "window.__lbGift =") + "\n" + s[i:]
i = s.index("  c.innerHTML = `<div class=\"crbox lucky md lb2\""); j = s.index("document.addEventListener('click', e => { if (e.target.closest('#judge [data-chtix]')) useTickets(); });", i)
s = s[:i] + '''  /* luckystage */ const COIN = '<i class="lbx-c" aria-hidden="true">★</i>', tile = x => `<span class="lbx-t">${COIN}<b>+${x.n}</b><small>coins</small></span>`;
  const end = n => { paintGems(); gemExplosion(n, { label: kind === 3 ? 'Lucky box' : 'Mystery drop' }); }; let won = 0;
  if (!window.__stPop) return;
  window.__stPop({ title: kind === 3 ? 'Lucky Box!' : 'Mystery Drop!', small: 'Tap a gift to win up to', big: `${top} coins`, line: kind === 3 ? '3 right picks in a row!' : 'A bonus fell out of your vote', fan: [],
    body: `<div class="lbx-g">${[0, 1, 2].map(k => `<button type="button" class="lbx-b" data-b="${k}" aria-label="Gift ${k + 1}">${GIFT(GC[k][0], GC[k][1])}</button>`).join('')}</div><div class="lbx-s"><div class="lbx-o"><b>Odds per gift</b><div>${P.map(x => `<span>${COIN}<em>${x.n}</em><small>${Math.round(x.w * 100)}%</small></span>`).join('')}</div></div></div>`,
    cta: 'Collect', go: () => end(won) });
  const d = document.getElementById('dp'); if (!d) return; d.classList.add('lbx'); d.querySelector('.dpc-x').remove(); const go = d.querySelector('.tp-b'); d.querySelector('.lbx-s').appendChild(go);
  const B = [...d.querySelectorAll('.lbx-b')], band = d.querySelector('.dpc-band');
  B.forEach((b, k) => b.onclick = () => { const pz = boxes[k]; B.forEach(x => { x.disabled = true; }); b.classList.add('shake');
    setTimeout(() => { b.classList.remove('shake'); b.classList.add('mine'); b.innerHTML = tile(pz); won = pz.n; S.gems += pz.n; meterAdd(pz.n); save();
      band.querySelector('small').textContent = 'You got'; band.querySelector('b span').textContent = `${pz.n} coins`; band.classList.add('hit');
      setTimeout(() => { B.forEach((x, j) => { if (j !== k) { x.classList.add('other'); x.innerHTML = tile(boxes[j]); } });
        const best = Math.max(...boxes.map(x => x.n)); band.querySelector('em').textContent = best > pz.n ? `So close! ${best} was next door` : pz.n >= top ? 'You found the big one!' : 'Nice pick!';
        go.textContent = `Collect ${pz.n} coins`; d.classList.add('done'); }, 700); }, 650); });
}
''' + s[j:]
# the 10-in-a-row chest: the same pop with one big box to tap open (it showed the Photo Grab picture)
i = s.index("  c.innerHTML = `<div class=\"crbox lucky md ch\""); j = s.index("\n}\n", i)
s = s[:i] + """  const COIN = '<i class="lbx-c" aria-hidden="true">★</i>'; if (!window.__stPop) return;
  window.__stPop({ title: 'Big Box!', small: 'Tap it 3 times to win up to', big: '500 coins', line: '10 right picks in a row!', fan: [],
    body: `<button type="button" class="lbx-big" aria-label="Tap to open the box">${window.__lbGift('#A05CF0', '#7537C2')}</button><div class="lbx-d"><i></i><i></i><i></i></div><div class="lbx-s"><div class="lbx-o"><b>Odds</b><div>${R.map(x => `<span>${COIN}<em>${x.g}</em><small>${Math.round(x.w * 100)}%</small></span>`).join('')}</div></div></div>`,
    cta: 'Collect', go: () => { paintGems(); gemExplosion(coins, { label: 'Big box' }); } });
  const d = document.getElementById('dp'); if (!d) return; d.classList.add('lbx'); d.querySelector('.dpc-x').remove(); const go = d.querySelector('.tp-b'); d.querySelector('.lbx-s').appendChild(go);
  let taps = 0; const box = d.querySelector('.lbx-big'), band = d.querySelector('.dpc-band');
  box.onclick = () => { if (taps >= 3) return; taps++; d.querySelectorAll('.lbx-d i').forEach((x, k) => x.classList.toggle('on', k < taps)); box.classList.remove('hit'); void box.offsetWidth; box.classList.add('hit');
    if (taps < 3) { band.querySelector('small').textContent = taps === 1 ? 'Keep going, up to' : 'One more tap, up to'; return; }
    box.disabled = true; S.gems += coins; meterAdd(coins); window.__chTk = 0; save(); try { paintTop(); } catch (e) {}
    setTimeout(() => { box.innerHTML = `<span class="lbx-t">${COIN}<b>+${coins}</b><small>coins</small></span>`; box.classList.add('mine'); band.querySelector('small').textContent = 'You got'; band.querySelector('b span').textContent = `${coins} coins`; band.querySelector('em').textContent = coins >= 500 ? 'You found the big one!' : `${rar.n} box`; band.classList.add('hit'); go.textContent = `Collect ${coins} coins`; d.classList.add('done'); }, 450); };""" + s[j:]
k = s.index('</head>')
Z = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #dp.lbx '
s = s[:k] + '<style>/* luckystage */\n' + \
 Z + '.dpc-band b{white-space:nowrap}' + Z + '.lbx-g{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:18px 0 14px}' + Z + '.lbx-b{display:block;box-sizing:border-box;width:100%;height:122px!important;margin:0!important;padding:0!important;top:0!important;transform:none!important;box-shadow:none!important;outline:0;border:0;background:none;cursor:pointer;-webkit-tap-highlight-color:transparent}' + Z + '.lbx-b svg{display:block;width:100%;height:100%;animation:lbxW 2.4s ease-in-out infinite}' + Z + '.lbx-b:nth-child(2) svg{animation-delay:.3s}' + Z + '.lbx-b:nth-child(3) svg{animation-delay:.6s}' + Z + '.lbx-b.shake svg{animation:lbxS .12s linear infinite}\n' + \
 Z + '.lbx-big{display:block;width:150px;height:142px!important;margin:14px auto 0!important;padding:0!important;border:0;background:none!important;box-shadow:none!important;cursor:pointer}' + Z + '.lbx-big svg{display:block;width:100%;height:100%;animation:lbxW 2.4s ease-in-out infinite}' + Z + '.lbx-big.hit svg{animation:lbxS .12s linear 4}' + Z + '.lbx-d{display:flex;justify-content:center;gap:9px;margin:8px 0 12px}' + Z + '.lbx-d i{width:12px;height:12px;border-radius:50%;background:#E6D8B8}' + Z + '.lbx-d i.on{background:#F2B21F}' + Z + '.lbx-big.mine .lbx-t{background:linear-gradient(#FFF1B8,#FFD95C);border:3px solid #F2B72E;box-shadow:0 6px 16px -4px rgba(190,130,0,.55);animation:lbxP .35s cubic-bezier(.2,1.6,.4,1)}' + Z + ".lbx-t{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;height:100%;box-sizing:border-box;border-radius:18px;background:#fff;border:2px solid #EEDDB4;color:#14213D}" + Z + ".lbx-t b{font:900 30px/1 Fraunces,Georgia,serif;font-variation-settings:'opsz' 9}" + Z + ".lbx-t small{font:900 14px/1 'Nunito Sans',sans-serif}" + Z + '.lbx-b.mine .lbx-t{background:linear-gradient(#FFF1B8,#FFD95C);border:3px solid #F2B72E;box-shadow:0 6px 16px -4px rgba(190,130,0,.55);animation:lbxP .35s cubic-bezier(.2,1.6,.4,1)}' + Z + '.lbx-b.other .lbx-t{opacity:.62}\n' + \
 Z + ".lbx-c{display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:radial-gradient(circle at 34% 28%,#FFF6C4 0 12%,#FFD95A 34%,#F2B21F 62%,#C98410 86%);box-shadow:0 0 0 1.5px #B8770E,inset 0 1px 0 rgba(255,255,255,.7);color:#B8770E;font:900 15px/1 'Nunito Sans',sans-serif;font-style:normal}\n" + \
 Z + '.lbx-s{position:relative;height:104px}' + Z + ".lbx-o{height:100%;box-sizing:border-box;padding:11px 10px;border-radius:18px;background:#FBF1DF;box-shadow:inset 0 0 0 1.5px #EBD9B4;text-align:center;color:#14213D}" + Z + ".lbx-o>b{display:block;font:900 17px/1 Fraunces,Georgia,serif}" + Z + '.lbx-o>div{display:flex;justify-content:space-around;margin-top:11px}' + Z + '.lbx-o span{display:grid;grid-template-columns:auto auto;align-items:center;justify-content:center;gap:4px 6px}' + Z + '.lbx-o .lbx-c{width:22px;height:22px;font-size:11px}' + Z + ".lbx-o em{font:900 18px/1 'Nunito Sans',sans-serif;font-style:normal}" + Z + ".lbx-o small{grid-column:1/-1;font:900 15px/1 'Nunito Sans',sans-serif;color:#1C45B5}\n" + \
 Z + '.lbx-s .tp-b{position:absolute;left:0;top:18px;visibility:hidden;background:linear-gradient(#FFE27A,#F8B62C)!important;color:#1A2A5A!important;text-shadow:none!important;box-shadow:inset 0 0 0 2px #D99A12,0 6px 0 #B9770C!important}' + Z.rstrip() + '.done .lbx-o{display:none}' + Z.rstrip() + '.done .lbx-s .tp-b{visibility:visible;animation:lbxP .35s cubic-bezier(.2,1.6,.4,1)}' + Z + '.dpc-band.hit b{animation:lbxP .4s cubic-bezier(.2,1.6,.4,1)}\n' + \
 '@keyframes lbxW{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(2deg) translateY(-3px)}}@keyframes lbxS{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}@keyframes lbxP{0%{transform:scale(.7)}100%{transform:scale(1)}}@media (prefers-reduced-motion:reduce){' + Z + '*{animation:none!important}}\n</style>\n' + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('luckystage ok')
