# Skill preview: touch-ups that can actually reach the next level (Dec 17, user request).
#  - Every touch-up gives at least +2 (was down to +1 after a couple of uses). Soften background 4/3/2,
#    Fix lighting 3/2/2, Colour and Detail 2/2/2.
#  - Price is set by level only: 50 coins under 70, 100 at Gold, and so on. No more +20% for every touch-up done.
#  - Improve picks the touch-up with the biggest gain by default (was the weakest part), and so does
#    "Improve again"; each tile shows its gain ("+4") instead of "↑ Improve", as a small navy pill on the tile's top-left corner (the sticky button used to hide the bottom of the tiles).
#  - Glow-up result: under "7 points to Gold" it now says "Gold: 10 coins per vote" (was the current rate,
#    which read as what Gold pays); on a level-up "Now earns 10 coins per vote". The repeated
#    "Next goal: Gold at 70" line is gone.
#  - The four touch-up tiles sit in the sticky footer with the Improve button, so short phone screens (the
#    Claude app viewer) never hide them under the button.
#  - "Improve again" in the welcome flow opens the Improve screen with the tiles (the same screen as when logged
#    in) instead of applying the next touch-up straight away.
# Usage: python3 build-skill/improvefair.py in.html out.html   (preview: after photobank.py)
import sys
src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* improvefair */' in s: sys.exit('improvefair already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a)); s = s.replace(a, b)
R("gain: Math.max(1, e.g - l), price: base };", "gain: Math.max(2, e.g - l), price: base }; /* improvefair */")
R("return Math.round(25 * 2 * x * (1 + 0.2 * (p.enh || 0)) / 5) * 5; };", "return Math.round(25 * 2 * x / 5) * 5; };")
R("if (!IM2MAN) { const lo = IM2.EDITS.filter(e => ((p.ed || {})[e.k] || 0) < IM2.LEVELS).sort((a, b) => p.s[a.part] - p.s[b.part])[0]; if (lo) IM2SEL = lo.k; }",
  "if (!IM2MAN) { const lo = im2Opts(p).filter(o => !o.max).sort((a, b) => b.gain - a.gain || p.s[a.part] - p.s[b.part])[0]; if (lo) IM2SEL = lo.k; }", 2)
R("const o = im3Opts(p).filter(x => !x.max).sort((a, b) => p.s[a.part] - p.s[b.part])[0]; return o && (S.gems || 0) >= o.price ? o : null;",
  "const o = im3Opts(p).filter(x => !x.max).sort((a, b) => b.gain - a.gain || p.s[a.part] - p.s[b.part])[0]; return o && (S.gems || 0) >= o.price ? o : null;")
R("<em>${o.max ? '✓ Great' : '↑ Improve'}</em></button>`; };", "<em>${o.max ? '✓ Great' : `+${o.gain}`}</em></button>`; };")
R("<h3 class=\"im3-h\">${msg}</h3><p class=\"im3-pay\"><i class=\"im3-coin\"></i>Earn ${pay} coin${pay === 1 ? '' : 's'} per vote</p>${nextLine}</div>",
  "<h3 class=\"im3-h\">${msg}</h3><p class=\"im3-pay\"><i class=\"im3-coin\"></i>${!up && next ? `${IM3.LV[next]}: ${GAL.BASE * galMult(next)} coins per vote` : `Now earns ${pay} coin${pay === 1 ? '' : 's'} per vote`}</p></div>")
# "Improve again" (welcome flow after sign-up) opens the same Improve screen as the logged-in one, with the tiles,
# so the player chooses the touch-up (biggest gain pre-selected); it used to apply the next one straight away
R("const ag = st.querySelector('#i3Again'); if (ag) ag.onclick = () => { IM3RES = null; IM2SEL = again.k; IM2MAN = true; save(); if (IM3CTX) IM3CTX.skipLabel = IM3CTX.useLabel || IM3CTX.skipLabel; im3Render(); const o = im3Opts(p).find(x => x.k === again.k); if (o) im3Apply(p, o); };",
  "const ag = st.querySelector('#i3Again'); if (ag) ag.onclick = () => { IM3RES = null; IM2SEL = again.k; IM2MAN = false; save(); if (IM3CTX) IM3CTX.skipLabel = IM3CTX.useLabel || IM3CTX.skipLabel; im3Render(); };")
# the four touch-up tiles sit in the sticky footer with the Improve button, so on short phone screens (the Claude
# app viewer is ~700px) they are never hidden under the button (user: "I don't see the options to choose")
# Dec 17 (user): "keep Unlock Gold on each" screen height -> the goal card sits in the sticky footer too (the
# photo scrolls behind it on short screens), and a "Back to voting" text link sits under the Improve button
# (only outside the welcome flow, which already has its own link under the button: max 2 actions)
R("<div class=\"im3-card\">${head}</div>\n    <div class=\"im3-tiles\">${opts.filter(o => !o.prem).map(tile).join('')}</div>\n    <div class=\"im3-foot\">${btn}${IM3CTX && IM3CTX.skipLabel ? `<button class=\"im3-lk\" id=\"i3Skip\">${IM3CTX.skipLabel}</button>` : ''}",
  "<div class=\"im3-foot\"><div class=\"im3-card\">${head}</div><div class=\"im3-tiles\">${opts.filter(o => !o.prem).map(tile).join('')}</div>${btn}${IM3CTX && IM3CTX.skipLabel ? `<button class=\"im3-lk\" id=\"i3Skip\">${IM3CTX.skipLabel}</button>` : IM3CTX ? '' : `<button class=\"im3-lk\" id=\"i3Vote\">Back to voting</button>`}")
R("  if (IM3CTX) { const k = st.querySelector('#i3Skip');",
  "  { const bv = st.querySelector('#i3Vote'); if (bv) bv.onclick = () => { IM3RET = null; IM3RES = null; go('judge'); }; }\n  requestAnimationFrame(window.__im3Fit);\n  if (IM3CTX) { const k = st.querySelector('#i3Skip');")
# the gain sits as a small navy pill on the tile's top-left corner, so the sticky Improve button never hides it
CSS = '<style>/* improvefair */html body .im3 .im3-t{position:relative!important;overflow:visible!important}html body .im3 .im3-t em{position:absolute!important;top:-9px!important;left:-5px!important;margin:0!important;padding:2px 8px!important;border-radius:999px!important;background:#2D4E86!important;color:#fff!important;font:900 .78rem/1.2 "Nunito Sans",sans-serif!important;font-style:normal!important;box-shadow:0 2px 4px rgba(20,33,61,.25)!important;z-index:2}html body .im3 .im3-t.ok em{background:#E8F3EA!important;color:#2C6B3A!important}html body .im3 .im3-foot .im3-card{margin:0 0 10px}html body .im3 .im3-foot .im3-lk{margin:8px auto 0;color:#2D4E86}@media (max-height:780px){html body .im3 .im3-foot .im3-shd{display:none!important}html body .im3 .im3-foot .im3-pay{margin-bottom:2px!important}html body .im3 .im3-foot .im3-md{flex-basis:42px!important;width:42px!important;height:42px!important;margin-bottom:6px!important}html body .im3 .im3-foot .im3-md b{font-size:1.2rem!important}html body .im3 .im3-foot .im3-h{font-size:1.2rem!important}html body .im3 .im3-foot .im3-go{min-height:52px!important}html body .im3 .im3-top{flex-direction:row!important;justify-content:center!important;position:relative!important;padding-top:6px!important}html body .im3 .im3-bk{position:absolute!important;left:0!important;top:6px!important;width:38px!important;height:38px!important;padding:0!important;font-size:0!important;display:grid!important;place-items:center!important}html body .im3 .im3-bk::before{content:"‹"!important;font-size:1.6rem!important;line-height:1!important;color:#2D4E86!important;margin-top:-3px!important}html body .im3 .im3-nm{font-size:1.8rem!important;margin:2px 0 8px!important}html body .im3 .im3-ph{max-height:none!important;margin-bottom:6px!important}html body .im3 .im3-foot .im3-card{padding:8px 12px 6px!important;margin-bottom:8px!important}html body .im3 .im3-foot .im3-t{padding:6px 3px 5px!important}html body .im3 .im3-foot .im3-ti{font-size:1.4rem!important}html body .im3 .im3-foot .im3-lk{margin-top:6px!important}html body .im3 .im3-foot{padding-top:8px!important;padding-bottom:6px!important;bottom:0!important}html body .im3 .im3-foot .im3-md{flex-basis:38px!important;width:38px!important;height:38px!important;margin-bottom:4px!important}html body .im3 .im3-foot .im3-md::before,html body .im3 .im3-foot .im3-md::after{display:none!important}html body .im3 .im3-foot .im3-md b{font-size:1.05rem!important}html body .im3 .im3-foot .im3-h{font-size:1.1rem!important;margin-top:0!important}html body .im3 .im3-foot .im3-h .im3-md{flex-basis:30px!important;width:30px!important;height:30px!important;margin:0 2px!important}html body .im3 .im3-foot .im3-pay{font-size:.95rem!important}html body .im3 .im3-foot .im3-coin{width:18px!important;height:18px!important}html body .im3 .im3-foot .im3-t b{font-size:.85rem!important}}</style>'
R('</body>', CSS + '</body>', s.count('</body>'))
# Dec 17 (user: "I cannot see the photo"): the photo shrinks to the space left above the sticky goal card, options
# and button (never below 120px), and on short screens the back button and name share one row and the
# tiles are a bit shorter, so the photo, the goal, the options and the button all show without scrolling
FIT = """<script>window.__im3Fit=function(){var st=document.querySelector('.im3');if(!st)return;var ph=st.querySelector('.im3-ph'),ft=st.querySelector('.im3-foot');if(!ph||!ft)return;ph.style.height='';ph.style.aspectRatio='';var r=ph.getBoundingClientRect(),stuck=ft.getBoundingClientRect().top+6,room=Math.floor(stuck-6-r.top);if(r.bottom>stuck-6){ph.style.aspectRatio='auto';ph.style.height=Math.max(100,room)+'px';}};addEventListener('resize',function(){window.__im3Fit&&window.__im3Fit();});</script>"""
R('</body>', FIT + '</body>', s.count('</body>'))
open(out, 'w').write(s); print('improvefair applied ->', out)
