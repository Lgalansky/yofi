# Skill preview (Dec 24, user: "there is a delay in loading the jackpot duels on the start page. Check they load before I can click"): on a phone the
#  category tiles showed after about 4 seconds and the jackpots after about 13, because they waited for the whole app (a "Recent winners" filler sat
#  there meanwhile). The jackpot cards are now drawn with the page itself, before the first button can be tapped, with small copies of their pictures;
#  the amounts, leaders and photos are the ones the app uses (same day-seeded numbers, handed over in window.__jp0). A tap made while the app is
#  still loading is kept and runs the moment it is ready.
# Usage: python3 build-skill/jackfirst.py in.html out.html   (preview: after missionpack.py)
import sys, re, json, base64, io
from PIL import Image
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* jackfirst */' in s: sys.exit('jackfirst already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
i = s.index('const SEED = [{') + len('const SEED = '); SEED, _ = json.JSONDecoder().raw_decode(s[i:])
POOL = {'pets': 'Pets', 'selfie': 'Family', 'style': 'Home', 'fitness': 'Garden', 'food': 'Kitchen', 'travel': 'Travel', 'night': 'Nature'}
def thumb(u):
    im = Image.open(io.BytesIO(base64.b64decode(u.split(',', 1)[1]))).convert('RGB'); w, h = im.size; t = 280 / 150
    if w / h > t: nw = round(h * t); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else: nh = round(w / t); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    b = io.BytesIO(); im.resize((420, 225), Image.LANCZOS).save(b, 'JPEG', quality=58, optimize=True, progressive=True); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
TH = {k: [thumb(x['src']) for x in SEED if x['cat'] == c] for k, c in POOL.items()}
a = s.index('<div class="ca-win"><h2>Recent winners</h2>'); b = s.index('<div class="cs"><h2>From camera roll to cash</h2>', a)
i = s.index('const LG_NAMES = [') + len('const LG_NAMES = '); NAMES = s[i:s.index('];', i) + 1]
s = s[:a] + '<div class="ca-win"></div><script>/* jackfirst */ (() => { try { const TH = window.__jpTH, LN = ' + NAMES + """,
  C8 = ['selfie', 'style', 'fitness', 'pets', 'food', 'travel', 'night', 'any'], NM = { pets: ['🐾', 'Pet'], travel: ['✈️', 'Travel'], night: ['🍃', 'Nature'], selfie: ['👨‍👩‍👧', 'Family'], fitness: ['🌷', 'Garden'], food: ['🧁', 'Kitchen'], style: ['🏠', 'Home'] };
  const hsh = t => { let h = 0; for (const ch of String(t)) h = (h * 31 + ch.charCodeAt(0)) % 100003; return h; }, mul = a => () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const n = new Date(), day = n.getFullYear() + '-' + (n.getMonth() + 1) + '-' + n.getDate(); let L = null; try { const o = JSON.parse(localStorage.getItem('yofi.proto.v1') || '{}').lg; if (o && o.d === day && o.jp && o.king) L = o; } catch (e) {}
  if (!L) { const r = mul(hsh(day)), f = (Date.now() - new Date().setHours(0, 0, 0, 0)) / 864e5, jp = {}; C8.forEach(k => { jp[k] = Math.round(400 + f * (3000 + r() * 3000)); }); C8.forEach(r); LN.forEach((h, i) => { if (i) C8.forEach(r); C8.forEach(r); }); const king = {}; C8.forEach(k => { king[k] = { n: 18 + Math.floor(r() * 30) }; }); L = { d: day, jp, king }; window.__jp0 = { d: day, jp }; }
  const hold = k => (L.hold && L.hold[k] && L.hold[k].h) || LN[Math.floor(mul(hsh(day + k))() * LN.length)], w = document.querySelector('#landing .ca-win');
  w.dataset.jp = 1; w.innerHTML = '<h2>Today’s jackpots</h2><p>Real players · winners paid at midnight</p><div class="ljp-row">' + Object.keys(TH).sort((a, b) => L.jp[b] - L.jp[a]).map(k => { const P = TH[k], lead = Math.max(L.king[k].n, (L.you && L.you[k]) || 0);
    return `<button class="ljp" data-ljp="${k}"><span class="ljp-ph"><img src="${P[(hsh(hold(k)) + C8.indexOf(k)) % P.length]}" alt=""><span class="ljp-cat">${NM[k][0]} ${NM[k][1]}</span><i class="ljp-rib">🎗️</i></span><span class="ljp-bd"><small>💰 Jackpot Duel</small><span class="ljp-big"><b>$${Math.round(L.jp[k]).toLocaleString()}</b><i class="ljp-st">🏆 <u>★</u> ${lead}</i></span><em class="ljp-sub">Pays at midnight</em><span class="ljp-go">Add your ${NM[k][1]} photo</span></span></button>`; }).join('') + '</div>';
  w.querySelectorAll('[data-ljp]').forEach(b => { b.onclick = () => { window.__preCat = b.dataset.ljp; try { window.yWL(); } catch (e) {} }; }); } catch (e) {} })();</script>""" + s[b:]
# the pictures come first in the page, so tiles, button and jackpots all appear together
R('<div class="ca-grid"></div><script>/* frontweek */', '<script>window.__jpTH = ' + json.dumps(TH) + ';</script><div class="ca-grid"></div><script>/* frontweek */')
# the app starts from the same amounts
R("n: 18 + Math.floor(r2() * 30) }])) };\n    save();", "n: 18 + Math.floor(r2() * 30) }])) };\n    if (window.__jp0 && window.__jp0.d === S.lg.d) S.lg.jp = window.__jp0.jp;\n    save();")
# taps made while loading are kept
R("/* loadwait */ window.__ldWait = () => {", "/* loadwait */ window.__ldWait = fn => { if (fn) { window.__ldFn = fn; if (!window.__ldT) window.__ldT = setInterval(() => { if (!window.__frFunnel || window.yWL === window.__yw0 || document.readyState === 'loading') { window.__ldWait(); return; } clearInterval(window.__ldT); window.__ldT = 0; const n0 = document.getElementById('ldWait'); if (n0) n0.remove(); const f = window.__ldFn; window.__ldFn = null; if (f) f(); }, 200); }")
R("if (!window.yWL) window.yWL = () => window.__ldWait();", "if (!window.yWL) window.yWL = window.__yw0 = () => window.__ldWait(() => window.yWL());")
R("else if (window.__fvEarn) window.__fvEarn(); else window.__ldWait(); }", "else window.__ldWait(() => window.__fwGo(t)); }")
R("""<button class="ca-log" onclick="document.getElementById('lOpen').click()">""", """<button class="ca-log" onclick="const g=()=>document.getElementById('lOpen').click();window.__frFunnel?g():window.__ldWait(g)">""")
open(p, 'w', encoding='utf-8').write(s); print('jackfirst ok', sum(len(x) for v in TH.values() for x in v) // 1024, 'KB of pictures')
