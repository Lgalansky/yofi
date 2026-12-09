# Skill preview: tutorial explains why the score goes up, and what a photo earns (user feedback, Dec 2026).
#  - Card 4 "Your score went up!" becomes "Improve Milo": a small copy of the Improve screen. A finger taps the gold
#    "Fix lighting · 50 🪙" button, the Fix lighting bar grows, the photo brightens with a sparkle sweep,
#    SCORE NOW 68 turns into 71 and a "71 · Gold" badge pops; line: "Gold! Milo now earns more per vote."
#  - Card 2 line: "Your photo earns you coins every time people vote for it."
#  - Raid moves to card 4 and Improve to card 5 (earn coins -> raid -> improve -> compete for cash).
#  - Card 6 (cash): "Compete with Milo for cash" · "Beat other photos with it and win cash."
# Usage: python3 build-skill/tutimp.py index.html skill-preview.html   (run after buyback.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)

# card 2: say plainly what a vote for your photo does
R("{ t: `${nm} got a vote!`, s: 'Each vote for your photo earns you coins.',",
  "{ t: `${nm} got a vote!`, s: 'Your photo earns you coins every time people vote for it.',")

# card 4: show the Improve screen, so it's clear why the score goes up
R("""    { t: 'Your score went up!', s: '',
      sc: `<div class="tq2"><span class="tq2-ph"><img src="${me}" alt=""><i class="tq2-sw"></i><b class="tq2-bd"><em>🌿</em> 71 · Gold <em class="r">🌿</em></b></span><span class="tq2-row"><span class="tq2-sc"><em class="n0">68</em><i>→</i><em class="n1">71</em></span><b class="tq2-pt">+3 points</b></span><span class="tq2-ln">Gold unlocked! Earn more coins per vote.</span></div>` },""",
  """    { t: `Improve ${nm}`, s: 'Spend coins on a touch-up to raise its score.',
      sc: `<div class="tq9"><div class="tq9-hd"><span class="tq9-sn"><small>Score now</small><b><em class="n0">68</em><em class="n1">71</em></b></span><span class="tq9-gl">Goal 70 🥇</span></div>
        <div class="tq9-bd"><span class="tq9-ph"><img src="${me}" alt=""><i class="tq9-sw"></i><b class="tq9-bg"><em>🌿</em> 71 · Gold <em class="r">🌿</em></b></span>
          <span class="tq9-fx"><span class="tq9-f on"><b>Fix lighting</b><i><u></u></i></span><span class="tq9-f"><b>Boost colour</b><i><u></u></i></span><span class="tq9-f"><b>Sharpen details</b><i><u></u></i></span></span></div>
        <span class="tq9-btn">Fix lighting · 50 ${C}<i class="tq9-tap">👆</i></span>
        <b class="tq9-ln">Gold! ${nm} now earns more per vote.</b></div>` },""")

# card order (user decision): earn coins -> raid -> improve -> compete for cash
RAID_START = "    { t: 'Raid a rival’s photo!',"
a = s.find("    { t: `Improve ${nm}`,"); b = s.find(RAID_START); c = s.find("    { t: 'Win cash in Games',")
assert 0 < a < b < c, (a, b, c)
s = s[:a] + s[b:c] + s[a:b] + s[c:]
R("const HL = [['#segStudio'], ['#gemPill'], ['#gemPill'], ['#segStudio'], ['#segStudio', '#gemPill'], ['#wCash', '#segGallery']];",
  "const HL = [['#segStudio'], ['#gemPill'], ['#gemPill'], ['#segStudio', '#gemPill'], ['#segStudio'], ['#wCash', '#segGallery']];")

# card 6: your photo wins cash when it competes
R("{ t: 'Win cash in Games', s: 'With your photos or your eye.', adult: 1,",
  "{ t: `Compete with ${nm} for cash`, s: 'Beat other photos with it and win cash.', adult: 1,")

CSS = """
.tq9{display:flex;flex-direction:column;align-items:center;gap:12px;width:calc(100% - 36px);max-width:310px;margin:0 auto;padding-top:4px}
.tq9-hd{display:flex;align-items:center;justify-content:space-between;width:100%;padding:8px 14px;border-radius:16px;background:#FFFCF4;box-shadow:inset 0 0 0 1.5px #E2D5BE}
.tq9-sn{display:flex;align-items:center;gap:10px}
.tq9-sn small{font:900 .72rem 'Nunito Sans',sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#4A3B2E}
.tq9-sn b{position:relative;display:inline-block;min-width:2.2ch;font:900 2rem Fraunces,serif;line-height:1;color:#2E6B42}
.tq9-sn em{font-style:normal}
.tq9-sn .n0{display:inline-block;animation:tq9Out .25s 1.8s ease-in both}
.tq9-sn .n1{position:absolute;left:0;top:0;opacity:0;animation:tuCount .45s 1.9s ease-out both}
.tq9-gl{padding:5px 12px;border-radius:99px;background:#FBEFC9;box-shadow:inset 0 0 0 1.5px #E2C27A;font:900 .82rem 'Nunito Sans',sans-serif;color:#7A5A12;letter-spacing:.04em;text-transform:uppercase;white-space:nowrap}
.tq9-bd{display:flex;gap:12px;width:100%;align-items:stretch}
.tq9-ph{position:relative;flex:0 0 44%;height:150px;border-radius:16px;box-shadow:0 0 0 3px #E7B94A,0 10px 22px -12px rgba(40,30,20,.55)}
.tq9-ph img{width:100%;height:100%;object-fit:cover;border-radius:16px;filter:saturate(.35) brightness(.86) contrast(.9);animation:tuVivid 1.1s 1.1s ease-out both}
.tq9-sw{position:absolute;inset:0;border-radius:16px;pointer-events:none;background:linear-gradient(105deg,transparent 30%,rgba(255,255,255,.85) 50%,transparent 70%) no-repeat;background-size:220% 100%;background-position:180% 0;opacity:0;animation:tuSweep 1s 1.1s ease-in-out both}
.tq9-bg{position:absolute;left:50%;bottom:-14px;transform:translateX(-50%);white-space:nowrap;padding:3px 10px;border-radius:99px;background:linear-gradient(#FFF3C4,#F3D27A);box-shadow:inset 0 0 0 2px #D9A21E,0 4px 10px -4px rgba(0,0,0,.35);font:900 .95rem Fraunces,serif;color:#3A2A00;opacity:0;animation:tuBadge .6s 2.2s cubic-bezier(.3,1.8,.5,1) both}
.tq9-bg em{font-style:normal;font-size:.8rem;display:inline-block}.tq9-bg em.r{transform:scaleX(-1)}
.tq9-fx{flex:1;display:flex;flex-direction:column;gap:8px;justify-content:center}
.tq9-f{display:block;padding:8px 10px;border-radius:12px;background:#FFFCF4;box-shadow:inset 0 0 0 1.5px #E2D5BE}
.tq9-f.on{box-shadow:inset 0 0 0 2.5px #2D4E86}
.tq9-f b{display:block;margin-bottom:6px;font:800 .8rem 'Nunito Sans',sans-serif;color:#2B231C;white-space:nowrap}
.tq9-f i{position:relative;display:block;height:7px;border-radius:9px;background:#EDE3D3;overflow:hidden}
.tq9-f u{position:absolute;left:0;top:0;bottom:0;width:62%;border-radius:9px;background:#2B231C}
.tq9-f.on u{background:linear-gradient(90deg,#2D4E86 0,#2D4E86 86%,#3CB371 86%);animation:tq9Bar .7s 1s ease-out both}
.tq9-btn{position:relative;display:flex;align-items:center;justify-content:center;gap:6px;width:100%;margin-top:18px;padding:12px 0;border-radius:99px;background:linear-gradient(180deg,#FFE27A,#E0A82E);box-shadow:0 4px 0 #A8741A;font:900 1.05rem 'Nunito Sans',sans-serif;color:#3A2600;animation:tq9Press .35s .75s ease-in-out both}
.tq9-btn .tu-ci{width:1.1em;height:1.1em}
.tq9-tap{position:absolute;right:18%;top:40%;font-style:normal;font-size:1.8rem;opacity:0;animation:tuTap 1s .1s ease-out both}
.tq9-ln{font:800 .98rem 'Nunito Sans',sans-serif;color:#2E6B42;text-align:center;opacity:0;animation:tuFade .4s 2.6s both}
@keyframes tq9Out{to{opacity:0;transform:scale(.6)}}
@keyframes tq9Bar{from{width:62%}to{width:72%}}
@keyframes tq9Press{50%{transform:scale(.95);box-shadow:0 1px 0 #A8741A}}
"""
# animations run only when the card is showing (the tutorial replays .play on each card)
import re
def gate(css):
    out = []
    for sel, body in re.findall(r'([^{}]+)\{([^{}]*)\}', css):
        sel = sel.strip()
        if sel.startswith('@keyframes'): continue
        m = re.search(r'animation:[^;]+;?', body)
        rest = re.sub(r'animation:[^;]+;?', '', body).strip().rstrip(';')
        if rest: out.append(f'{sel}{{{rest}}}')
        if m: out.append(','.join(f'#tut .tu-sl.play {x.strip()}' for x in sel.split(',')) + '{' + m.group(0).rstrip(';') + '}')
    keys = re.findall(r'@keyframes[^{]+\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}', css)
    return '\n' + '\n'.join(out + keys) + '\n'
CSS = gate(CSS)
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('tutimp ok')
