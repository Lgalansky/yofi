# Skill preview: gallery card wording from the user's edited screenshot (Dec 16).
#  - The card under a gallery's photos now reads "Complete Level N" with "Get 4 photos to 70+ each to unlock
#    <next gallery>." (or "...to complete <gallery>." on the last open one). Button unchanged
#    ("+ Add photo", or "↑ Improve <photo>" when all four spots are filled).
#  - Card line is now "4 photos at (70) unlock Level N" with chips for what that level opens (Level 2: Photo, Pairs and
#    Judge Duel; Level 3: Jackpot Duels).
#  - Mission bar: "4 at (70) → Level 2", with 70 in a yellow score circle (was "4 at 70+ → Level 2").
# Usage: python3 build-skill/wording.py in.html out.html   (preview: after swapbars.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if 'Complete Level ${' in s: sys.exit('wording already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
R("<h3>${left === 1 ? 'One photo' : `${left} photos`} to go!</h3><p>Reach 70 to ${goal}.</p>",
  "<h3>Complete Level ${r.i + 1}</h3><p class=\"gm-ul2\">${r.opens ? `4 photos at <i class=\"gm-70\">70</i> complete ${r.g.nm}` : `4 photos at <i class=\"gm-70\">70</i> unlock Level ${r.i + 2}`}</p>${r.opens ? '' : (window.__gmChips ? window.__gmChips(r.i + 1) : '')}")
R("<h3>${left === 1 ? 'One photo' : `${left} photos`} to go!</h3><p>Get ${esc(alName(low))} to 70 to ${goal}.</p>",
  "<h3>Complete Level ${r.i + 1}</h3><p class=\"gm-ul2\">${r.opens ? `4 photos at <i class=\"gm-70\">70</i> complete ${r.g.nm}` : `4 photos at <i class=\"gm-70\">70</i> unlock Level ${r.i + 2}`}</p>${r.opens ? '' : (window.__gmChips ? window.__gmChips(r.i + 1) : '')}")
# what each level unlocks, as chips under the line
a = "  shownGems = S.gems;\n})();\n})();"
R(a, r"""
window.__gmChips = lv => { const L = { 1: [['📷', 'Photo Duel'], ['🃏', 'Pairs Duel'], ['🎯', 'Judge Duel']], 2: [['💰', 'Jackpot Duels']] }[lv]; if (!L) return '';
  return `<div class="gm-chips">${L.map(([i, n]) => `<span><i>${i}</i>${n}<em>🔒</em></span>`).join('')}</div>`; };
""" + a)
# mission bar: "4 at (70) → Level 2", with 70 in the yellow score circle
R("<em>${st.rows[r.i + 1] && !r.opens ? `4 at 70+ → Level ${r.i + 2}` : `4 at 70+`}</em>",
  "<em>${st.rows[r.i + 1] && !r.opens ? `4 at <i class=\"gm-70\">70</i> → Level ${r.i + 2}` : `4 at <i class=\"gm-70\">70</i>`}</em>")
i = s.rfind('</style>'); s = s[:i] + r"""
/* wording: 70 in the yellow score circle */
html body .gm-pro .gm-ul2{display:block !important;line-height:1.55 !important}
html body .gm-pro .gm-ul2 .gm-70{vertical-align:middle;margin:0 3px}
html body .gm-pro .gm-ul2 .gm-70,html body .gm-v1 em .gm-70{display:inline-grid;flex:none;place-items:center;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFE27A,#F2C14E 60%,#E0A82E);color:#14213D;font-style:normal}
html body .gm-pro .gm-ul2 .gm-70{width:28px;height:28px;font:900 .8rem "Nunito Sans",sans-serif;box-shadow:0 0 0 2px #fff,0 2px 4px rgba(0,0,0,.25)}
html body .gm-chips{display:flex;gap:6px;margin:-2px 0 12px}
html body .gm-chips span{flex:1;display:flex;flex-direction:column;align-items:center;gap:2px;padding:6px 2px 5px;border-radius:12px;background:rgba(255,255,255,.12);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.25);font:900 .68rem "Nunito Sans",sans-serif;color:#fff;white-space:nowrap;position:relative}
html body .gm-chips span i{font-style:normal;font-size:1.25rem;line-height:1}
html body .gm-chips span em{position:absolute;right:-4px;top:-6px;font-style:normal;font-size:.72rem;background:#FFD54A;border-radius:50%;width:18px;height:18px;display:grid;place-items:center;box-shadow:0 0 0 2px #2D4E86}
html body .gm-v1 em{display:flex !important;align-items:center;gap:3px;letter-spacing:-.01em}
html body .gm-v1 em .gm-70{display:inline-grid;flex:none;place-items:center;width:23px;height:23px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFE27A,#F2C14E 60%,#E0A82E);box-shadow:0 0 0 2px #fff,0 2px 4px rgba(0,0,0,.2);color:#14213D;font:900 .68rem "Nunito Sans",sans-serif;font-style:normal;box-shadow:0 0 0 1.5px #fff,0 1px 3px rgba(0,0,0,.2) !important}
""" + s[i:]
open(p, 'w').write(s); print('wording ok')
