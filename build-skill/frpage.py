# Skill preview: Daily Freeroll tournament page in the duel/tournament look (Dec 16, user request with screenshot).
#  - Rebuilt to the user's mock (Dec 16): "Daily Free Roll" banner with laurels, "Today's category: …" ribbon,
#    trophy between two landscape photos, big "$100", "Top 10 share the prize", votes card with a teal bar and
#    ticket, "Today's leaders" (crowd-favourite votes) with avatars, a 1st $40 · 2nd $25 · 3rd $14 · 4th–10th $3
#    each strip and one blue "Keep voting" button.
#  - One page, opened from the Coin Play card (anywhere on it) and once a day before voting (replaces the purple pop):
#    blue banner "🏆 Daily Freeroll" over the scene, gold trophy rosette, "Top voters share $100", pill
#    "Free entry · winners at 8 PM" + pink countdown, your progress card (votes today N / 100 → "You're in ✓"),
#    prize box "PRIZE POOL | $100" with 1st $40 · 2nd $25 · 3rd $15 · 4th–10th $3, "Today's leaders" (top 3 + you,
#    by how often their votes matched the crowd), one navy button ("Vote now · Free" / "Keep voting"), one-line rules
#    and "Not now".
#  - You must enter a photo too: step 1 "Enter a <category> photo" (pick one of your photos, "Enter photo · Free"),
#    step 2 "Your votes today N / 100"; you're in when both are done. Entry kept in S.frEntry for the day.
#  - Two prizes (user: "bbs are coins"): best voters share $100 cash (top 10), and the best photos entered in
#    today's category win coins (1st 500 · 2nd 300 · 3rd 200 · 4th–20th 20 each), voted on by members. Your entry shows its place.
#  - "$100" in Lilita One (chunky rounded) with a yellow-to-orange gradient, thick navy outline and drop shadow.
#  - Vote tab icon is a ❤️; the first-vote screen's two heart buttons are gone (tap the photo).
#  - Name ribbons on the duel pages shrink their text to fit instead of cutting it off ("@buddy_the_goo…").
#  SIMULATED: the other players, their match rates and the 8 PM payout. The prize split is a proposal.
# Usage: python3 build-skill/frpage.py in.html out.html   (preview: after spacing.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '__frPage' in s: sys.exit('frpage already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
JS = r'''
/* frpage: the Daily Freeroll tournament page */
(() => {
  const N = 100, SPLIT = [['🥇', 40], ['🥈', 25], ['🥉', 15]];
  const ROS = '<div class="frp-ros"><i class="t l"></i><i class="t r"></i><i class="p"></i><i class="c">🏆</i></div>';
  const left = () => { const t = new Date(); t.setHours(20, 0, 0, 0); let ms = t - Date.now(); if (ms <= 0) return null; const h = Math.floor(ms / 36e5), m = Math.floor(ms % 36e5 / 6e4); return h ? `${h}h ${m}m` : `${m}m`; };
  const today = () => { const d = new Date().toDateString(); if (!S.dt || S.dt.d !== d) { S.dt = { d, b: S.votes || 0 }; save(); } return Math.max(0, (S.votes || 0) - S.dt.b); };
  const CATS = ['Landscapes', 'Pets', 'Food', 'Travel', 'Night', 'Style', 'People'];
  const cat = () => CATS[Math.floor(Date.now() / 864e5) % CATS.length];
  const entry = () => { const e = S.frEntry; if (!e || e.d !== new Date().toDateString()) return null; return (S.photos || []).find(p => p.id === e.id) || null; };
  const entryCard = () => { const e = entry(), mine = (S.photos || []).filter(p => p.src && !p.heldBy).slice(0, 4);
    if (e) { const rk = 4 + ((e.id || '').length * 7 + (e.s ? e.s.total : 60)) % 37; return `<div class="frp-card frp-ent ok"><b><i class="frp-st on">✓</i>Your entry</b><div class="frp-er"><img src="${e.src}" alt=""><span><b class="frp-pn">${esc(alName(e))}</b><small>${rk}th of 230 photos · members are voting</small></span><em>✓</em></div></div>`; }
    if (!mine.length) return `<div class="frp-card frp-ent"><b><i class="frp-st">1</i>Enter a photo</b><p class="frp-es">Add a ${cat().toLowerCase()} photo to enter free.</p><button class="frp-eb" data-fradd>+ Add a photo</button></div>`;
    return `<div class="frp-card frp-ent"><b><i class="frp-st">1</i>Enter a ${cat().toLowerCase()} photo</b><div class="frp-th">${mine.map((p, i) => `<button data-frpick="${p.id}" class="${i === 0 ? 'on' : ''}"><img src="${p.src}" alt=""><i>${p.s ? p.s.total : ''}</i></button>`).join('')}</div><button class="frp-eb" data-frenter>Enter photo · Free</button></div>`; };
  window.__frPage = () => {
    const ent = entry(), dv = today(), q = dv >= N, tl = left(), rate = (S.eyeOk || 0) / Math.max(1, S.eyeN || 0) || .6, mine = Math.round(dv * rate);
    let G = []; try { G = window.__GM ? window.__GM.G : []; } catch (e) {}
    const pA = (G[4] || G[0] || {}).img || '', pB = (G[2] || G[1] || {}).img || '';
    const av = h => { try { return window.__rvAv ? window.__rvAv(h, 1) : ''; } catch (e) { return ''; } };
    const lead = [['maya', 91], ['james', 88], ['sophie', 86]];
    const html = `<div class="frp"><div class="frp-bn"><i>❦</i>Daily Free Roll<i class="r">❦</i></div>
      <span class="frp-cat">Today’s category: ${cat()}</span>
      <div class="frp-hero"><span class="frp-ph l" style="background-image:url('${pA}')"></span><span class="frp-cup">🏆</span><span class="frp-ph r" style="background-image:url('${pB}')"></span></div>
      <div class="frp-big"><i class="b l"></i><span class="frp-num" data-t="$100">$100</span><i class="b r"></i></div>
      <h2 class="frp-h">+ coins for the best photos</h2>
      <span class="frp-pill">🕗 Free entry · ${tl ? 'Winners at 8 PM' : 'Next one tomorrow at 8 PM'}</span>
      ${entryCard()}
      <div class="frp-card"><div class="frp-r"><b><i class="frp-st">2</i>Your votes today</b><em>${Math.min(dv, N)} / ${N}</em></div><div class="frp-bar"><i style="width:${Math.max(4, Math.min(100, dv / N * 100))}%"><u>🎟️</u></i></div><small>${q && ent ? 'You’re in ✓ Keep voting to climb' : dv >= N ? 'Votes done ✓ Enter a photo to qualify' : `${N - dv} more votes to qualify`}</small></div>
      <div class="frp-lbh"><span>💵 Today’s top voters</span></div><p class="frp-note">Only votes for the crowd’s favourite count here.</p>
      <div class="frp-lb">${lead.map(([h, v], i) => `<div class="frp-lr"><em class="m${i + 1}">${i + 1}</em>${av(h)}<b>@${h}</b><span>${v} votes</span></div>`).join('')}
        <div class="frp-lr me"><em></em><span class="frp-you">Y</span><b>You</b><span>${mine} votes</span></div></div>
      <div class="frp-split"><div><small>1st</small><b>$40</b></div><div><small>2nd</small><b>$25</b></div><div><small>3rd</small><b>$14</b></div><div><small>4th–10th</small><b>$3 <i>each</i></b></div></div>
      <div class="frp-lbh"><span>📷 Best photos win coins</span></div><p class="frp-note">Members vote on today’s ${cat().toLowerCase()} entries. Top 20 win:</p>
      <div class="frp-split coins"><div><small>1st</small><b>500 <i class="frp-c"></i></b></div><div><small>2nd</small><b>300 <i class="frp-c"></i></b></div><div><small>3rd</small><b>200 <i class="frp-c"></i></b></div><div><small>4th–20th</small><b>20 <i class="frp-c"></i> <i>each</i></b></div></div>

      <button class="frp-go" id="frpGo">${dv ? 'Keep voting' : 'Start voting'} <span>›</span></button></div>`;
    try { openSheet(html, { full: true, cover: true }); } catch (e) { return; }
    const sb = document.getElementById('sheetBody'); if (!sb) return;
    sb.querySelectorAll('[data-shclose]').forEach(b => b.onclick = () => closeSheet());
    sb.querySelectorAll('[data-frpick]').forEach(b => b.onclick = () => { sb.querySelectorAll('[data-frpick]').forEach(x => x.classList.toggle('on', x === b)); });
    const en = sb.querySelector('[data-frenter]'); if (en) en.onclick = () => { const on = sb.querySelector('[data-frpick].on'); if (!on) return; S.frEntry = { d: new Date().toDateString(), id: on.dataset.frpick }; save(); closeSheet(); setTimeout(() => { window.__frPage(); try { toast('Entered! Now cast your 100 votes'); } catch (e) {} }, 320); };
    const ad = sb.querySelector('[data-fradd]'); if (ad) ad.onclick = () => { closeSheet(); setTimeout(() => { try { openUpload(); } catch (e) { try { go('gallery'); } catch (e2) {} } }, 280); };
    const g = sb.querySelector('#frpGo'); if (g) g.onclick = () => { closeSheet(); setTimeout(() => { try { go('judge'); renderJudge(); } catch (e) {} }, 250); };
  };
  // the Coin Play card opens the page
  document.addEventListener('click', e => { const c = e.target.closest && e.target.closest('.gx-dt'); if (!c) return; e.stopPropagation(); e.preventDefault(); window.__frPage(); }, true);
  // Vote tab icon is a heart
  setInterval(() => { const v = document.querySelector('#segJudge .vx-ic'); if (v && v.textContent !== '❤️') v.textContent = '❤️'; }, 500);
  // name ribbons: shrink to fit
  setInterval(() => { document.querySelectorAll('.mk-rib').forEach(r => { if (r.dataset.fit) return; let f = 16; r.style.fontSize = ''; while (r.scrollWidth > r.clientWidth - 8 && f > 10) { f -= 1; r.style.fontSize = f + 'px'; } r.dataset.fit = 1; }); }, 400);
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
# the daily pop on Vote now opens the page instead
R("    const dv = Math.max(0, (S.votes || 0) - S.dt.b), N = 100, c = $('#coach');\n    c.innerHTML = `<div class=\"frx\"",
  "    if (window.__frPage) { window.__frPage(); return; }\n    const dv = Math.max(0, (S.votes || 0) - S.dt.b), N = 100, c = $('#coach');\n    c.innerHTML = `<div class=\"frx\"")
CSS = r'''
/* frpage */
html body .fv-ht,html body .vt-ht{display:none !important}
html body #sheetBody .frp{position:relative;overflow:hidden;margin:-4px -4px 0;padding:0 14px 18px;background:linear-gradient(#CFE6FA 0,#F4EEDD 300px,#FBF4E8 460px);text-align:center;font-family:'Nunito Sans',sans-serif;color:#14213D;border-radius:24px}
html body #sheetBody .frp > *{position:relative}
html body #sheetBody .frp-bn{display:inline-flex;align-items:center;gap:10px;margin:14px auto 0;padding:9px 34px 13px;color:#fff;font:900 1.55rem/1 'Nunito Sans',sans-serif;text-shadow:0 2px 0 #12306E;background:linear-gradient(180deg,#4A86EE,#2346A8);clip-path:polygon(0 0,100% 0,95% 50%,100% 100%,0 100%,5% 50%);filter:drop-shadow(0 4px 0 #142F6E)}
html body #sheetBody .frp-bn i{font-style:normal;color:#FFD54A;font-size:1.1rem}html body #sheetBody .frp-bn i.r{transform:scaleX(-1)}
html body #sheetBody .frp-cat{display:table;margin:-2px auto 0;padding:5px 16px;border-radius:99px;background:linear-gradient(#3567C8,#1E4398);border:2px solid #8FB6FF;color:#fff;font:900 .95rem 'Nunito Sans'}
html body #sheetBody .frp-hero{position:relative;height:150px;margin-top:6px}
html body #sheetBody .frp-ph{position:absolute;top:22px;width:112px;height:92px;border:5px solid #fff;border-radius:6px;background-size:cover;background-position:center;box-shadow:0 8px 14px rgba(20,33,61,.25)}
html body #sheetBody .frp-ph.l{left:6px;transform:rotate(-12deg)}html body #sheetBody .frp-ph.r{right:6px;transform:rotate(11deg)}
html body #sheetBody .frp-cup{position:absolute;left:50%;top:-4px;transform:translateX(-50%);font-size:7.2rem;line-height:1;filter:drop-shadow(0 8px 10px rgba(120,80,0,.35))}
html body #sheetBody .frp-big{position:relative;display:inline-block;margin:-8px auto 0;padding:0 40px;font:900 4.4rem/1 'Nunito Sans',sans-serif;letter-spacing:-.02em;color:#FFD23F;-webkit-text-stroke:5px #14286A;paint-order:stroke fill;text-shadow:0 5px 0 #14286A}
html body #sheetBody .frp-big .b{position:absolute;top:50%;width:26px;height:34px;background:linear-gradient(35deg,transparent 42%,#F2B632 42% 58%,transparent 58%) 0 0/26px 12px no-repeat,linear-gradient(#F2B632,#F2B632) 0 50%/18px 5px no-repeat,linear-gradient(-35deg,transparent 42%,#F2B632 42% 58%,transparent 58%) 0 100%/26px 12px no-repeat}
html body #sheetBody .frp-big .b.l{left:2px;transform:translateY(-50%) scaleX(-1)}html body #sheetBody .frp-big .b.r{right:2px;transform:translateY(-50%)}
html body #sheetBody .frp-h{margin:4px 0 8px;font:900 1.6rem/1.1 'Nunito Sans',sans-serif;color:#14213D}
html body #sheetBody .frp-pill{display:inline-block;padding:7px 16px;border-radius:99px;background:#fff;box-shadow:0 3px 10px rgba(20,33,61,.12);font:900 .95rem 'Nunito Sans'}
html body #sheetBody .frp-card{margin-top:12px;padding:12px 14px 10px;border-radius:20px;background:#FFFCF4;border:2px solid #F1E3BD;box-shadow:0 4px 10px rgba(20,33,61,.06)}
html body #sheetBody .frp-r{display:flex;justify-content:space-between;align-items:baseline}
html body #sheetBody .frp-r b{font:900 1.2rem 'Nunito Sans'}html body #sheetBody .frp-r em{font:900 1.35rem 'Nunito Sans';font-style:normal}
html body #sheetBody .frp-bar{height:18px;margin:10px 0 6px;border-radius:99px;background:#ECE8E0;box-shadow:inset 0 2px 3px rgba(0,0,0,.08)}
html body #sheetBody .frp-bar i{position:relative;display:block;height:100%;border-radius:99px;background:linear-gradient(#5FF0E0,#17C3B2);box-shadow:inset 0 3px 0 rgba(255,255,255,.45)}
html body #sheetBody .frp-bar i u{position:absolute;right:-12px;top:50%;transform:translateY(-50%) rotate(-12deg);font-size:1.4rem;text-decoration:none;line-height:1}
html body #sheetBody .frp-card small{font:800 .95rem 'Nunito Sans';color:#14213D}
html body #sheetBody .frp-lbh{display:flex;align-items:center;gap:10px;margin:16px 0 2px}
html body #sheetBody .frp-lbh::before,html body #sheetBody .frp-lbh::after{content:"";flex:1;height:3px;border-radius:2px;background:#F2C14E}
html body #sheetBody .frp-lbh span{padding:6px 20px;border-radius:99px;background:linear-gradient(#FFF0B8,#FBD86A);box-shadow:0 3px 0 #D9A841;font:900 1.15rem 'Nunito Sans'}
html body #sheetBody .frp-note{margin:6px 0 8px;font:800 .85rem 'Nunito Sans'}
html body #sheetBody .frp-lb{padding:4px 10px;border-radius:20px;background:#fff;box-shadow:0 4px 12px rgba(20,33,61,.08);text-align:left}
html body #sheetBody .frp-lr{display:flex;align-items:center;gap:10px;padding:8px 2px;border-bottom:1px solid #EEE8DA;font:900 .98rem 'Nunito Sans'}
html body #sheetBody .frp-lr:last-child{border:0}
html body #sheetBody .frp-lr em{flex:none;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;font:900 .9rem 'Nunito Sans';font-style:normal;color:#14213D}
html body #sheetBody .frp-lr em.m1{background:radial-gradient(circle at 35% 30%,#FFE27A,#E0A82E);box-shadow:0 0 0 2px #fff,0 3px 0 #C0392B}html body #sheetBody .frp-lr em.m2{background:radial-gradient(circle at 35% 30%,#fff,#AEB6C6);box-shadow:0 0 0 2px #fff,0 3px 0 #2D5FC4}html body #sheetBody .frp-lr em.m3{background:radial-gradient(circle at 35% 30%,#F4C9A0,#C98A5A);box-shadow:0 0 0 2px #fff,0 3px 0 #7B3FD0}
html body #sheetBody .frp-lr .rv-av{position:static !important;flex:none;width:42px !important;height:42px !important;margin:0 !important;transform:none !important}
html body #sheetBody .frp-lr .rv-av img{width:100%;height:100%;border-radius:50%;object-fit:cover}
html body #sheetBody .frp-you{flex:none;width:42px;height:42px;border-radius:50%;display:grid;place-items:center;background:#2D4E86;color:#fff;font:900 1.1rem 'Nunito Sans'}
html body #sheetBody .frp-lr b{flex:1;color:#14213D}html body #sheetBody .frp-lr span{font:900 .98rem 'Nunito Sans'}
html body #sheetBody .frp-lr.me{margin:4px -4px;padding:8px 6px;background:#E6F0FF;border-radius:14px;box-shadow:inset 0 0 0 2px #2D5FC4;border:0}
html body #sheetBody .frp-split{display:flex;margin-top:12px;padding:10px 4px;border-radius:20px;background:linear-gradient(#FFF6D8,#FFEDB5);border:2px solid #F2D27A}
html body #sheetBody .frp-split div{flex:1;border-right:2px solid #E8C866;padding:0 2px}html body #sheetBody .frp-split div:last-child{border:0}
html body #sheetBody .frp-split small{display:inline-block;padding:2px 10px;border-radius:99px;background:#F7C843;font:900 .8rem 'Nunito Sans'}
html body #sheetBody .frp-split b{display:block;margin-top:4px;font:900 1.45rem 'Nunito Sans';color:#14213D}html body #sheetBody .frp-split b i{font-style:normal;font-size:.9rem}
html body #sheetBody .frp-split.coins{background:linear-gradient(#EAF2FF,#D7E6FF);border-color:#9FBEF2}
html body #sheetBody .frp-split.coins div{border-color:#B7CDF3}
html body #sheetBody .frp-split.coins b{white-space:nowrap;font-size:1.3rem}
html body #sheetBody .frp-split.coins .frp-c{width:17px;height:17px}
html body #sheetBody .frp-split.coins small{background:#2D4E86;color:#fff}
html body #sheetBody .frp-c{display:inline-block;width:20px;height:20px;border-radius:50%;vertical-align:-2px;background:radial-gradient(circle at 35% 30%,#FFE27A,#F2C14E 60%,#E0A82E);box-shadow:inset 0 -2px 0 #B8862E}
html body #sheetBody .frp-go{display:block;width:100%;margin:14px 0 2px;min-height:60px;border:0;border-radius:99px;background:linear-gradient(180deg,#3A7BEA,#1E4FC2);box-shadow:inset 0 3px 0 rgba(255,255,255,.3),0 5px 0 #143A8E;color:#fff;font:900 1.6rem 'Nunito Sans';cursor:pointer}

html body #sheetBody .frp-num{position:relative;display:inline-block;font:400 4.6rem/1 'Lilita One','Nunito Sans',sans-serif;letter-spacing:.01em;background:linear-gradient(180deg,#FFF6A8 0%,#FFE14A 38%,#FFC21A 62%,#F29A00 100%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;-webkit-text-stroke:0 !important;text-shadow:none !important}
html body #sheetBody .frp-num::before{content:attr(data-t);position:absolute;left:0;top:0;z-index:-1;-webkit-text-fill-color:#14286A;-webkit-text-stroke:12px #14286A;text-shadow:0 7px 0 #0B1A4E,0 10px 14px rgba(10,20,60,.35)}
html body #sheetBody .frp-big{font:inherit !important;-webkit-text-stroke:0 !important;text-shadow:none !important;color:inherit !important;isolation:isolate}
html body #sheetBody .frp-st{display:inline-grid;place-items:center;width:24px;height:24px;margin-right:8px;border-radius:50%;background:#2D4E86;color:#fff;font:900 .8rem 'Nunito Sans';font-style:normal;vertical-align:2px}
html body #sheetBody .frp-st.on{background:#1F8A4C}
html body #sheetBody .frp-ent{text-align:left}
html body #sheetBody .frp-ent > b{font:900 1.15rem 'Nunito Sans'}
html body #sheetBody .frp-th{display:flex;gap:8px;margin:10px 0}
html body #sheetBody .frp-th button{position:relative;flex:1;aspect-ratio:1;padding:0;border:0;border-radius:12px;overflow:visible;background:none;box-shadow:0 0 0 3px #fff,0 3px 6px rgba(0,0,0,.15);cursor:pointer}
html body #sheetBody .frp-th button img{width:100%;height:100%;object-fit:cover;border-radius:12px;display:block}
html body #sheetBody .frp-th button i{position:absolute;left:50%;bottom:-9px;transform:translateX(-50%);width:26px;height:26px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 35% 30%,#FFE27A,#F2C14E 60%,#E0A82E);font:900 .7rem 'Nunito Sans';font-style:normal;box-shadow:0 0 0 2px #fff}
html body #sheetBody .frp-th button.on{box-shadow:0 0 0 4px #2D5FC4,0 3px 6px rgba(0,0,0,.2)}
html body #sheetBody .frp-th button.on::after{content:"✓";position:absolute;right:-7px;top:-7px;width:22px;height:22px;border-radius:50%;background:#2D5FC4;color:#fff;font:900 .75rem sans-serif;display:grid;place-items:center;box-shadow:0 0 0 2px #fff}
html body #sheetBody .frp-eb{display:block;width:100%;margin-top:14px;min-height:46px;border:0;border-radius:99px;background:linear-gradient(180deg,#3E66B0,#2D4E86);box-shadow:0 4px 0 #1C3563;color:#fff;font:900 1.1rem 'Nunito Sans';cursor:pointer}
html body #sheetBody .frp-es{margin:6px 0 0;font:700 .95rem 'Nunito Sans'}
html body #sheetBody .frp-er{display:flex;align-items:center;gap:12px;margin-top:8px}
html body #sheetBody .frp-er img{width:56px;height:56px;border-radius:12px;object-fit:cover;box-shadow:0 0 0 3px #fff,0 3px 6px rgba(0,0,0,.15)}
html body #sheetBody .frp-er span{flex:1}html body #sheetBody .frp-er small{display:block;font:700 .85rem 'Nunito Sans';color:#5A6B8C}
html body #sheetBody .frp-pn{font:900 italic 1.05rem 'Nunito Sans';color:#8E2530}
html body #sheetBody .frp-er em{width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:#1F8A4C;color:#fff;font:900 .9rem sans-serif;font-style:normal}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
j = s.index('</head>'); s = s[:j] + '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lilita+One&display=swap">' + s[j:]
open(p, 'w').write(s); print('frpage ok')
