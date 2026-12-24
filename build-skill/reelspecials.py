"""Special reveals live on the reels, never over the photos (Dec 25, 00:49, user: "Have the reveal tiles now all appear on the 1/2/3 positions of the slot and not the tile reveals"). Runs last, after hopwin.py.
usage: python3 reelspecials.py in.html out.html
When a special is due (same rules as before, at least 15 votes apart) it becomes the symbol to win: the pill beside the title shows it, it turns up third on a miss, and the next crowd match lands three of it and pays it on top of the vote's coins.
Joker = 20/50/100 coins, 2x = double coins for 10 votes, photo 2x = your photos earn double for 10 min, Guard Dog, Photo Grab."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* reelspecials */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# ---- a due special waits on the reels instead of covering a photo ----
R("const sh = $('#shell'), ph = [...document.querySelectorAll('#jcard button.tot-c')]; if (!sh || ph.length < 2) return; VF_BUSY = 1; S.vfLastN = vn; save();",
  "/* reelspecials */ if (!/^(coins|x2|x2p|shield|steal)$/.test(kind) || (S.rlSp && !window.__vfForce)) return; S.vfLastN = vn; S.rlSp = { k: kind, n: kind === 'coins' ? (r => r < .6 ? 20 : r < .9 ? 50 : 100)(Math.random()) : 0 }; save(); return;\n  const sh = $('#shell'), ph = [...document.querySelectorAll('#jcard button.tot-c')];")
R("function vfTile(kind) { if (!window.__vfForce", r"""window.__spPay = (kind, n) => { // what each special gives; same rewards as the old cards
  if (kind === 'coins') { S.gems += n; VF_G = S.gems; save(); }
  else if (kind === 'x2') { S.boostN = 10; save(); x2Paint(); setTimeout(() => { const c = $('#x2Chip'); if (c) { c.classList.remove('bump'); void c.offsetWidth; c.classList.add('bump'); } }, 900); }
  else if (kind === 'x2p') { S.x2p = Date.now() + 10 * 60e3; save(); setTimeout(() => { try { window.__x2pPop(); } catch (e) {} }, 1300); }
  else if (kind === 'steal') setTimeout(() => { try { raidStart(); } catch (e) {} }, 1300);
  else if (kind === 'shield') { const r = $('#rl'), q = r && vfRel(r), t = document.createElement('i'); t.id = 'vfTile'; t.style.cssText = `position:absolute;left:${q ? q.x + q.w / 2 : 200}px;top:${q ? q.y + q.h / 2 : 400}px;width:2px;height:2px;opacity:0;pointer-events:none`; $('#shell').appendChild(t); // the Guard Dog flies from the reels
    S.shields = Math.min(VF_MAXSH, (S.shields || 0) + 1); save(); vfShPaint(); setTimeout(() => { t.remove(); try { const m = Math.min(VF_MAXSH, (S.shields || 0) + (S.photos || []).filter(p => p.shield).length); window.__celebrate && window.__celebrate({ src: SHD_IMG, score: '', title: 'You got a Guard Dog!', text: `It chases off the next photo grab, so your photos keep earning for you. You have <b>${m} of ${VF_MAXSH}</b>.`, cta: 'Got it', onCta: () => {} }); const b = document.querySelector('#coach .crbox'); if (b) b.classList.add('gdp'); [60, 250].forEach(d => setTimeout(() => { const g = document.querySelector('#coach .crbox.gdp #crGo'); if (g) { g.classList.remove('green', 'gold'); g.classList.add('blue'); } }, d)); } catch (e) {} }, 1400); } };
function vfTile(kind) { if (!window.__vfForce""")
# ---- the reels ----
R("s: '<b>⭐</b>' }, ELSE = ['r', 'p', 's']", "s: '<b>⭐</b>', coins: '<b>🃏</b>', x2: '<em class=\"rl-x\">2×</em>', x2p: '<em class=\"rl-x ph\"><b>🖼️</b>2×</em>', shield: '<b>🐶</b>', steal: '<b>📸</b>' }, ELSE = ['p', 's', 'r'], SP = () => (S.rlSp && SY[S.rlSp.k] ? S.rlSp.k : null)")
R("[['h', 'c', 'r', 'p'], ['c', 's', 'h', 'r'], ['p', 'h', 'c', 's']][i];", "[['h', 'c', 'r', 'p'], ['c', 's', 'h', 'r'], ['p', 'h', 'c', 's']][i].slice(); if (SP()) o[2] = SP();")
R("const to = hit ? ['c', 'c', 'c'] : ['c', 'h', ELSE[spins % ELSE.length]];", "const sp = SP(), to = hit ? (sp ? [sp, sp, sp] : ['c', 'c', 'c']) : ['c', 'h', sp || ELSE[spins % ELSE.length]]; cur = hit ? sp : null;")
R("let el = null, spk = null,", "let cur = null, el = null, spk = null,")
R("b.textContent = hit ? `+${earn} coins` : 'Not this time';", "const sp = hit && cur && S.rlSp ? S.rlSp : null; b.textContent = sp ? { coins: `Joker! +${sp.n + earn} coins`, x2: 'Double coins for 10 votes!', x2p: 'Your photos earn double!', shield: 'You got a Guard Dog!', steal: 'You won a photo grab!' }[sp.k] : hit ? `+${earn} coins` : 'Not this time'; if (sp) { S.rlSp = null; cur = null; b.classList.add('sp'); el.classList.add('big'); setTimeout(() => el.classList.remove('big'), 1500); try { window.__spPay(sp.k, sp.n); } catch (e) {} save(); }")
R("setTimeout(() => b.remove(), 1000);", "setTimeout(() => b.remove(), sp ? 1900 : 1000);")
R("el.appendChild(b); setTimeout(() => b.remove()", "b.style.top = (el.offsetTop - (sp ? 30 : 22)) + 'px'; document.getElementById('shell').appendChild(b); setTimeout(() => b.remove()") # in front of the coins
R("el.querySelectorAll('.rl-t').forEach(e => e.remove());", "document.querySelectorAll('.rl-t').forEach(e => e.remove());")
R("const K = n >= 20 ? 12 : 9;", "const K = el.classList.contains('big') ? 16 : n >= 20 ? 12 : 9;")
R("if (+b.dataset.n !== n) { b.dataset.n = n; b.innerHTML = `Win ${n}${IMG}`; }", "const sp = SP(), key = sp || String(n); if (b.dataset.n !== key) { b.dataset.n = key; b.classList.toggle('rlsp', !!sp); b.innerHTML = sp ? `Win ${SY[sp]}` : `Win ${n}${IMG}`; }")
R("b.onclick = () => toast('Pick the photo most people chose and the reels stop on three coins. Three right in a row pays more.');", "b.onclick = () => { const w = { coins: 'a Joker: 20, 50 or 100 extra coins', x2: 'double coins for your next 10 votes', x2p: 'double coins from your photos for 10 minutes', shield: 'a Guard Dog for your photos', steal: 'a photo grab' }[SP()]; toast(w ? `Match the crowd on your next pick to win ${w}.` : 'Pick the photo most people chose and the reels stop on three coins. Three right in a row pays more.'); };")
P = 'html:is(#rlA,#rlB,#rlC,#rlD,#rlI,html) body:is(#rlE,#rlF,#rlG,#rlH,#rlJ,body)'
C = """
@ .rl-x{display:grid;place-items:center;font:900 25px/1 Fraunces,serif!important;font-variation-settings:'opsz' 9;font-style:normal;color:#fff;background:linear-gradient(#3F86FF,#1346CC);border-radius:11px;padding:6px 9px;box-shadow:0 2px 0 #0A2682}
@ .rl-x.ph{grid-auto-flow:column;gap:1px;font-size:17px!important;padding:5px 6px;background:linear-gradient(#FFD23F,#F2A91D);color:#14213D;box-shadow:0 2px 0 #B87408} @ #rl .rl-x.ph b{font-size:18px}
@ #rl .rl-s>.rl-x{height:38px!important;margin:6px 0}
@ #judge .rl-g.rlsp{background:#FFE27A;box-shadow:0 0 0 2px #FFC91F,0 2px 8px rgba(200,140,0,.45);padding:4px 11px} @ #judge .rl-g b{font-size:19px;line-height:1;font-weight:400} @ #judge .rl-g .rl-x{font-size:15px!important;padding:4px 7px;border-radius:8px} @ #judge .rl-g .rl-x.ph b{font-size:14px}
@ .rl-t.sp{background:#1346CC;font-size:19px;padding:8px 15px;border-color:#FFD530}
@ .rl-t{z-index:70;pointer-events:none}
@ #rl.big{box-shadow:0 4px 0 #B87408,0 0 0 4px #fff,0 0 28px 12px #FFE27A}
""".replace('@ ', P + ' ')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* reelspecials css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('reelspecials ok')
