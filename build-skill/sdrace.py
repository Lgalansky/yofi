# Skill preview: Showdown is shown as a photo race (idea taken from the PhotoPicks race track).
#  While the room is voting: five lanes on a navy track with a chequered finish line; each photo is a round runner
#  that moves forward as votes come in (its pace follows its vote share; small wobbles keep it lively), the leader
#  bobs, your lane is gold, and the place (1st–5th) shows on each runner. "LIVE · 120 of 250 votes".
#  When voting ends: the runners sprint to the line, "📸 PHOTO FINISH" flashes, then the usual result list shows.
# Usage: python3 build-skill/sdrace.py in.html out.html  (run after rules.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
a0 = '<div class="sd-pot"><div><small>Prize pot</small>'
assert s.count(a0) == 1
s = s.replace(a0, '<div class="sd-pot"><div><small>All entries</small>')  # was showing as "PRIZE PRIZE"
JS = r'''
// ---- Showdown as a photo race ----
(() => { const _paint = paintSdRoom;
  const track = (r, f, fin) => { const mx = Math.max(...r.seats.map(x => x.rate)), mn = Math.min(...r.seats.map(x => x.rate)), t = Date.now() / 1000;
    const pos = r.seats.map((x, i) => { const k = (x.rate - mn) / Math.max(.1, mx - mn); return fin ? (x.rate === mx ? 100 : 78 + 16 * k) : Math.min(92, f * (70 + 22 * k) + Math.sin(t * 1.3 + i * 1.7) * 2.2 * Math.min(1, f * 4)); });
    const order = pos.map((v, i) => [v, i]).sort((a, b) => b[0] - a[0]).map(x => x[1]), place = i => order.indexOf(i) + 1;
    return `<div class="sdr ${fin ? 'fin' : ''}"><i class="sdr-line"></i>${r.seats.map((x, i) => `<div class="sdr-lane ${x.me ? 'me' : ''} ${place(i) === 1 ? 'lead' : ''}"><span class="sdr-lab">${x.me ? 'You' : '@' + esc(x.h)}</span><span class="sdr-run" style="left:${pos[i].toFixed(1)}%"><img src="${x.src}" alt=""><em>${['1st', '2nd', '3rd', '4th', '5th'][place(i) - 1]}</em></span></div>`).join('')}</div>`; };
  paintSdRoom = function (r) { const body = $('#sdBody'); if (!body) return _paint.apply(this, arguments);
    const { st, f } = sdState(r);
    if (st === 'voting') { const tr = body.querySelector('.sdr');
      if (tr && r.drawn === 'race') { tr.outerHTML = track(r, f); const vt = body.querySelector('.sdr-vt'); if (vt) vt.textContent = `${Math.floor(f * 250)} of 250 votes`; return; }
      r.drawn = 'race';
      body.innerHTML = `<p class="sd-status v"><span class="lv-live">LIVE</span><b>The race is on · members are voting</b></p>${track(r, f)}<p class="sd-vt sdr-vt">${Math.floor(f * 250)} of 250 votes</p>
        <p class="kg-how">Every vote moves a photo forward. The photo with the most votes crosses the line first and takes ${money(sdPrize())}.</p><button class="btn block" data-shclose>Keep judging</button>`;
      body.querySelectorAll('[data-shclose]').forEach(b => b.onclick = () => closeSheet()); return; }
    if (st === 'done' && !r.raced) { r.raced = 1; save(); r.drawn = 'fin';
      body.innerHTML = `<p class="sd-status v"><span class="lv-live">FINISH</span><b>And they’re over the line…</b></p>${track(r, .92)}`;
      setTimeout(() => { const tr = body.querySelector('.sdr'); if (tr) tr.outerHTML = track(r, 1, true); }, 120);
      setTimeout(() => { const fx = document.createElement('div'); fx.className = 'sdr-pf'; fx.innerHTML = '<b>📸 PHOTO FINISH</b>'; $('#shell').appendChild(fx); setTimeout(() => fx.remove(), 1500); }, 1500);
      setTimeout(() => { r.drawn = null; _paint.call(this, r); }, 3200); return; }
    if (st === 'done' && r.drawn === 'fin') return;
    return _paint.apply(this, arguments); };
  setInterval(() => { try { const el = document.querySelector('#sheetBody .sd[data-room]'); if (!el) return; const r = sdRooms().find(x => x.id === el.dataset.room); if (r && sdState(r).st === 'voting') paintSdRoom(r); } catch (e) {} }, 700);
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]
CSS = r'''
.sdr{position:relative;margin:10px 0 6px;padding:8px 26px 8px 8px;border-radius:16px;background:linear-gradient(180deg,#1F3157,#14213D);display:flex;flex-direction:column;gap:6px}
.sdr-line{position:absolute;top:6px;bottom:6px;right:8px;width:12px;border-radius:3px;background:repeating-conic-gradient(#fff 0 25%,#14213D 0 50%) 0 0/12px 12px;box-shadow:0 0 0 1.5px #D9AE4F}
.sdr-lane{position:relative;height:52px;border-radius:12px;background:linear-gradient(90deg,rgba(255,255,255,.04),rgba(255,255,255,.12))}.sdr-lane.me{background:linear-gradient(90deg,rgba(217,174,79,.12),rgba(217,174,79,.32))}
.sdr-lab{position:absolute;left:8px;top:2px;font:800 .64rem "Nunito Sans",sans-serif;color:rgba(255,255,255,.65)}.sdr-lane.me .sdr-lab{color:#F3D27A}
.sdr-run{position:absolute;top:8px;margin-left:-20px;transition:left .65s cubic-bezier(.3,.8,.4,1)}.sdr.fin .sdr-run{transition:left 1.3s cubic-bezier(.5,0,.2,1)}
.sdr-run img{display:block;width:40px;height:40px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 2px #fff,0 3px 8px rgba(0,0,0,.5)}.sdr-lane.me .sdr-run img{box-shadow:0 0 0 3px #E9B949,0 0 12px rgba(233,185,73,.8)}
.sdr-run em{position:absolute;left:30px;top:-4px;font:900 .6rem "Nunito Sans",sans-serif;font-style:normal;color:#14213D;background:rgba(255,255,255,.85);border-radius:999px;padding:1px 5px}.sdr-lane.lead .sdr-run em{background:#F3D98B}
.sdr-lane.lead .sdr-run img{animation:sdrLead .9s ease-in-out infinite}@keyframes sdrLead{50%{transform:translateY(-4px)}}
.sdr-pf{position:absolute;inset:0;z-index:95;display:grid;place-items:center;background:rgba(255,255,255,.85);animation:sdrPf 1.5s ease-out forwards;pointer-events:none}.sdr-pf b{font:900 2rem Fraunces,Georgia,serif;color:#14213D;letter-spacing:.04em}
@keyframes sdrPf{0%{opacity:0}8%{opacity:1;background:#fff}100%{opacity:0}}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('sdrace ok')
