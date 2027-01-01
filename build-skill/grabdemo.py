"""A link that opens straight on Photo Grab (Dec 30, 18:51, Larry). Demo only, never part of preview.html.
usage: python3 grabdemo.py preview.html demo.html   (then split.py and update "Yofi - Photo Grab demo")
Every open starts fresh: photos called Lake at 74 and Pine road at 82, 430 coins, three rivals, three grabs. A dashed test button at the bottom shows the other side: a rival grabbing from you."""
import sys, os, json
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:100]); s = s.replace(a, b)
sv = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quiz-art', 'demo-save.json'), encoding='utf8'))
sv['mr'] = {**sv['mr'], 'lv': 2, 'i': 1, 'v0': sv['votes'], 'ev': {}, 'wl': 4, 'am': 1, 'open': 1}; sv.pop('d10', None); sv['gems'] = 430; p = sv['photos'][0]; p['nm'] = 'Lake'; p['s'] = {**{k: 74 for k in p['s']}, 'total': 74}; sv['stlTaken'] = []; sv['rvLog'] = []; sv['rvMet'] = ['maya', 'james', 'sophie']; sv.pop('stl', None); sv['user'] = {'h': 'guest'}; sv['photos'] = [p]; 
# a second photo, safe at 82, so the pop after a grab can offer "Duel James" (Jan 1, duelback.py)
import base64; q = json.loads(json.dumps(p)); q['id'] = 'demopine'; q['nm'] = 'Pine road'; q['s'] = {**{k: 82 for k in q['s']}, 'total': 82}; q['src'] = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art', 'feed', 'pineroad.jpg'), 'rb').read()).decode(); [q.pop(k, None) for k in ('orig', 'seedSrc')]; sv['photos'].append(q); sv['liveShown'] = sv.get('liveShown', []) + ['demopine', 'demohugs', 'demobike']
for i, n, v, f in (('demohugs', 'Best friends', 76, 'hugs'), ('demobike', 'Happy pup', 71, 'bike')): # more photos to pick from (heist.py)
    r = json.loads(json.dumps(q)); r['id'] = i; r['nm'] = n; r['s'] = {**{k: v for k in r['s']}, 'total': v}; r['cat'] = 'pets'; r.pop('th', None); r['src'] = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art', 'feed', f + '.jpg'), 'rb').read()).decode(); sv['photos'].append(r)
sv['shields'] = 0; sv['vgJar'] = 0; sv['vgD'] = 'demo'; sv['grOwe'] = 0
seed = "<script>try{var s=" + json.dumps(sv, ensure_ascii=False).replace('</', '<\\/') + ";s.lastSeen=Date.now();s.dayPop=new Date().toDateString();s.d10={l:s.votes};localStorage['yofi.proto.v1']=JSON.stringify(s)}catch(e){}</script>"
i = s.index('<head>') + 6; s = s[:i] + seed + s[i:]
# the demo decides the next fight: a loss first, then a win, and so on (Jan 1, 09:59, "Set up a loss")
R("lo = Math.max(40, t.sc - SPREAD), hi = Math.min(99, t.sc + SPREAD)", "lo = 69, hi = 85") # the forced scores stay inside the range shown
R("const roll = Math.max(40, Math.min(99, t.sc + Math.floor(Math.random() * (2 * SPREAD + 1)) - SPREAD)), won", "const roll = window.__gdLose !== 0 ? me.s.total + 1 + Math.floor(Math.random() * Math.max(1, 85 - me.s.total)) : me.s.total - 1 - Math.floor(Math.random() * Math.max(1, me.s.total - 69)); window.__gdLose = window.__gdLose !== 0 ? 0 : 1; const won")
R("/* shieldcoin */ const HIT_MAX = 2000;", """/* grabdemo */ { let n = 0, went = 0; const t = setInterval(() => { if (++n > 200) return clearInterval(t); try { if (!S || !S.user || document.readyState !== 'complete' || !window.__rvOpen) return; clearInterval(t); if (went++) return; setTimeout(() => { const c = document.getElementById('coach'); if (c && c.classList.contains('on')) { c.classList.remove('on', 'cr'); c.innerHTML = ''; } window.__rvOpen('rivals');
  const b = document.createElement('button'); b.type = 'button'; b.textContent = 'Test: a rival grabs from me'; b.style.cssText = 'position:absolute;left:50%;bottom:84px;transform:translateX(-50%);z-index:60;padding:6px 14px 7px;border:2px dashed #2D4E86;border-radius:99px;background:rgba(255,255,255,.94);font:900 13px/1 "Nunito Sans",sans-serif;color:#2D4E86;white-space:nowrap'; document.getElementById('shell').appendChild(b);
  const f = b.cloneNode(); f.style.bottom = '122px'; f.style.borderColor = '#6B21B5'; f.style.color = '#6B21B5'; document.getElementById('shell').appendChild(f); f.onclick = () => { window.__gdLose = window.__gdLose !== 0 ? 0 : 1; };
  setInterval(() => { const tb = $('#panes').dataset.at === 'studio' && window.__rvTab(), v = !document.querySelector('#dp, #coach.on, .im3, #stgHost > *, #wbk, #studio .rv-res') && /^(rivals|target|pick)$/.test(tb || ''); f.style.display = v ? '' : 'none'; if (tb === 'pick') { f.style.bottom = 'auto'; f.style.top = '54px'; } else { f.style.top = ''; f.style.bottom = tb === 'rivals' ? '122px' : '90px'; } f.textContent = 'Test: next fight, you ' + (window.__gdLose !== 0 ? 'lose' : 'win'); }, 200);
  const held = () => (S.photos || []).find(p => p.heldBy);
  const see = () => { const at = $('#panes').dataset.at; b.hidden = !!document.querySelector('#dp, #coach.on, .im3, #stgHost > *') || !(at === 'judge' || window.__rvTab() === 'rivals'); b.style.display = b.hidden ? 'none' : ''; b.style.bottom = at === 'judge' ? '330px' : '84px'; b.textContent = held() ? 'Test: 4 hours later' : 'Test: a rival grabs from me'; }; setInterval(see, 250);
  b.onclick = () => { const w = held(); if (w) { w.heldAt = Date.now() - RH_MS - 1000; w.hitK = w.heldAt; save(); rhExpire(false); return; } S.shields = 0; (S.photos || []).forEach(p => { p.shield = 0; p.heldBy = null; p.heldAt = null; }); if ((S.gems || 0) < 200) S.gems = 430; S.awayNews = null; window.__rlT = 1; save(); go('judge'); setTimeout(() => { try { window.__raidAway(); } catch (e) {} }, 500); }; }, 900); } catch (e) {} }, 100); }
/* shieldcoin */ const HIT_MAX = 2000;""")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('grabdemo ok')
