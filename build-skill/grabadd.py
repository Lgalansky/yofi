"""Adding a photo from a grab or a win-back (Jan 2 2027, 18:51, Larry: "Win lake back after grab upload photo. Stuck").
- "Add a photo" opens the camera roll straight away (it opened the Free Roll page first).
- "Score my photo" without a category shows our own list of categories and goes on by itself (it relied on the phone's pop-up list, which iPhones can ignore: the button looked dead).
- However the photo steps end, the player lands back on that grab with the new photo picked (Keep voting, the cross and the week pop led to the missions map).
- "2 days done!" waits for 5 votes. The price on the photo steps (25) stays 25 on the grab page (was 50). Very large phone photos are scaled down before they are cropped."""
import sys
src, dst = sys.argv[1:3]
s = open(src, encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
# 1: straight to the camera roll
R("window.__rvAddPhoto&&window.__rvAddPhoto();},true);", "if(b.closest('.hs')&&window.__addRoll&&window.__frRoll){/* grabadd */var S0=window.__gaS();if(S0&&S0.frEntry&&S0.frEntry.d===window.__frD())window.__addRoll({});else window.__frRoll();return;}window.__rvAddPhoto&&window.__rvAddPhoto();},true);")
# 2: back to the grab, whatever closes the photo steps
a = s.index("if (B && t.closest('[data-hsr]')) { const b = B;"); z = s.index("if (B && t.closest('nav, .tabbar, [data-tab]')) B = null;", a)
assert z - a < 700
s = s[:a] + "if (B && t.closest('[data-hsr]')) { const b = B; B = null; ret(b); return; }\n      " + s[z:]
R("{ /* hsret */ let B = null;", """{ /* hsret */ let B = null; window.__gaS = () => S; window.__hsOff = () => { B = null; }; /* grabadd */
    const ret = b => setTimeout(() => { const n = (S.photos || []).find(p => !b.ids.has(p.id) && p.s); if (n && !b.imp && n.s.total < 70) { n.w25 = 1; save(); } RV.h = b.h; RV.t = b.t; RV.mode = b.mode; RV.fx = null; RV.me = n ? n.id : null; window.__rvOpen('pick'); }, 450);""")
R("setInterval(() => { if (!B) return; if (Date.now() - B.at > 9e5) { B = null; return; }", "setInterval(() => { if (!B) return; if (Date.now() - B.at > 9e5) { B = null; return; } if (!B.imp) { const fv = document.getElementById('fv'); if (fv) { B.fv = 1; S.wkHold = Math.max(S.wkHold || 0, (S.votes || 0) + 5); } else if (B.fv) { const b = B; B = null; ret(b); return; } }")
R("const ok = b.matches('#i3Use, #i3Keep') || (B.imp && b.closest('.im3')) ? x === 'Back to voting'", "const ok = !B.imp && b.matches('#fv [data-keep]') ? x === 'Keep voting' : b.matches('#i3Use, #i3Keep') || b.closest(B.imp ? '.im3' : '#fv .im3') ? x === 'Back to voting'")
R("if (!root || !document.getElementById('fv')) return; if (window.__im3Out)", "if (!root || !document.getElementById('fv')) return; if (window.__hsOff) window.__hsOff(); if (window.__im3Out)")
# 3: our own category list
R("const askC = () => { const c = d.querySelector('.fw-ch'); c.classList.remove('ck-hop'); void c.offsetWidth; c.classList.add('ck-ask', 'ck-hop'); try { sel.showPicker(); } catch (e) { sel.focus(); } };",
  """const askC = () => { if (d.querySelector('.ga-c')) return; const g = el(`<div class="ga-c" role="dialog" aria-label="Choose a category"><h3>What’s in your photo?</h3><div>${GAL.PATH.map(k => `<button type="button" data-k="${k}"><i>${IC(k)}</i>${CN(k)}</button>`).join('')}</div></div>`); d.appendChild(g);
      g.onclick = e => { const b = e.target.closest('[data-k]'); if (!b) { if (e.target === g) g.remove(); return; } sel.value = b.dataset.k; sel.onchange(); g.remove(); go(); }; };""")
R("setTimeout(() => { if (CK && CK.st === 'ask' && CK.go) { CK.go = 0; if (d.isConnected && !P.cat) { goB.textContent = 'Score my photo'; askC(); } } }, 12500); return; }", "setTimeout(() => { if (CK && CK.go) { CK.go = 0; if (d.isConnected && !P.cat) { goB.textContent = 'Score my photo'; askC(); } } }, 3000); return; }")
# 4: very large photos
R("const cv = document.createElement('canvas'); cv.width = sw; cv.height = sh; cv.getContext('2d').drawImage(img, (w0 - sw) / 2, (h0 - sh) / 2, sw, sh, 0, 0, sw, sh);", "const ks = Math.min(1, 1920 / Math.max(sw, sh)), cv = document.createElement('canvas'); cv.width = Math.round(sw * ks); cv.height = Math.round(sh * ks); cv.getContext('2d').drawImage(img, (w0 - sw) / 2, (h0 - sh) / 2, sw, sh, 0, 0, cv.width, cv.height);")
R("Improve ${esc(alName(top)).length <= 11 ? esc(alName(top)) : 'a photo'}", "Improve ${/^my photo$/i.test(alName(top)) ? 'your photo' : esc(alName(top)).length <= 11 ? esc(alName(top)) : 'a photo'}")
H = "html:is(#cgA,#cgB,#cgC,#cgD,#cgE,#cgF,#cgG,#cgH,#cgQ,#cgR,#cgT,html) body:is(#cgI,#cgJ,#cgK,#cgL,#cgM,#cgN,#cgO,#cgP,#cgS,body) #fv .ga-c"
css = (H + "{position:absolute!important;inset:0!important;z-index:30;display:flex;flex-direction:column;justify-content:flex-end;padding:12px;border-radius:26px;background:rgba(20,33,61,.45)}"
  + H + " h3{margin:0;padding:16px 14px 10px;border-radius:22px 22px 0 0;background:#FFFCF4;font:900 23px/1.15 Fraunces,Georgia,serif;color:#14213D;text-align:center}"
  + H + ">div{display:grid;grid-template-columns:1fr 1fr;gap:9px;padding:4px 14px 18px;border-radius:0 0 22px 22px;background:#FFFCF4}"
  + H + " button{display:flex;align-items:center;gap:9px;height:50px;padding:0 14px;border:0;border-radius:15px;background:#EAF1FF;box-shadow:inset 0 0 0 2px #BBD0F7,0 3px 0 #C6D6F3;font:900 17px/1 'Nunito Sans',sans-serif;color:#1E2F55;text-align:left;cursor:pointer}"
  + H + " button:last-child:nth-child(odd){grid-column:1/-1;justify-content:center}"
  + H + " button i{font-style:normal;font-size:22px}")
i = s.rfind('</body>'); s = s[:i] + '<style>/* grabadd css */' + css + '</style>' + s[i:]
open(dst, 'w', encoding='utf8').write(s); print('grabadd ok')
