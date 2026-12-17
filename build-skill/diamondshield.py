# Skill preview (Dec 17, user: "For diamond permanent shield earned").
# Raid protection moves from Elite (90) to Diamond (80): a photo at 80+ has a permanent shield and can't be raided.
#  - Rules: isSafe, RH_SAFE (overnight raids, shield targets, the "Shielded" badge, shield refunds) and rival photos
#    (Raid <rival> list "Protected", raidable rival cards) all use 80.
#  - Words: Improve goal lines ("Raid protection at 80"), gallery/status lines ("Reach 80 · can't be raided",
#    "<Milo> is Diamond · can't be raided"), shield badge title, raid fine print, "Raid blocked!" pop, "is home!"
#    bar (also fixes its "/ 70"), shields list ("💎 Diamond (80+) can't be raided").
#  - Level-up pop: Diamond shows "🛡 Permanent shield · can't be raided"; Elite no longer says "safe from raids"
#    (it was earned at Diamond).
# Usage: python3 build-skill/diamondshield.py in.html out.html   (preview: after lvpop.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* diamondshield */' in s: sys.exit('diamondshield already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)
# rules
R("const isSafe = p => p && p.s && p.s.total >= 90; // Platinum cards can't be stolen", "const isSafe = p => p && p.s && p.s.total >= 80; // Diamond+ photos have a permanent shield")
R("RH_SAFE = 90,", "RH_SAFE = 80,")
R("const safe = t.sc >= 90, mine = taken.includes(t.key);", "const safe = t.sc >= 80, mine = taken.includes(t.key);")
R("if (t.sc >= 90) { toast(`${t.nm} is protected`);", "if (t.sc >= 80) { toast(`${t.nm} is protected`);")
R(".includes(x.key) && x.sc < 90); }", ".includes(x.key) && x.sc < 80); }")
# Improve screens
R("${v < 90 && goal !== 90 ? '<p class=\"im3-shd\">", "${v < 80 && goal !== 80 ? '<p class=\"im3-shd\">")
R("const nextLine = v1 < 90 ?", "const nextLine = v1 < 80 ?")
R("${next === 90 || !next ? 'Raid protection at 90'", "${next === 80 || !next ? 'Raid protection at 80'")
R("Raid protection at 90", "Raid protection at 80")
# words
R("'Reach 90 · <i class=\"rh-shi\"></i>can’t be raided'", "'Reach 80 · <i class=\"rh-shi\"></i>can’t be raided'")
R(": t0 === 'Platinum' ? `${nm} is ${TI[t0]} <b>${t0}</b> · <i class=\"rh-shi\"></i>can’t be raided`", ": t0 === 'Platinum' || t0 === 'Diamond' ? `${nm} is ${TI[t0]} <b>${t0}</b> · <i class=\"rh-shi\"></i>can’t be raided`")
R("`Get ${nm} to <b>90</b> · <i class=\"rh-shi\"></i>can’t be raided`", "`Get ${nm} to <b>80</b> · <i class=\"rh-shi\"></i>can’t be raided`")
R("'90+ · can’t be raided'", "'Diamond · can’t be raided'")
R("photos at 90+ can’t be raided", "photos at 80+ can’t be raided")
R("Your photos are all 90+, so they can’t be raided", "Your photos are all Diamond or better, so they can’t be raided")
R("Get it to 90 and it can’t be raided</b><div class=\"rh-bar\"><i style=\"width:${Math.round(p.s.total / RH_SAFE * 100)}%\"></i><span>${p.s.total} / 70</span>",
  "Get it to 80 and it can’t be raided</b><div class=\"rh-bar\"><i style=\"width:${Math.round(p.s.total / RH_SAFE * 100)}%\"></i><span>${p.s.total} / 80</span>")
R("<li>👑 Elite (90+) can’t be raided.</li>", "<li>💎 Diamond (80+) can’t be raided.</li>")
# level-up pop: the shield is earned at Diamond
R("text: `Now earns you <b>${per} coins</b> every vote${q.s.total >= 90 ? ' · safe from raids' : ''}`,", "text: `Now earns you <b>${per} coins</b> every vote`,")
R("b.querySelector('h2').insertAdjacentHTML('beforebegin', `<span class=\"lvp-k\">${L[0]} unlocked</span>`); } catch (e) {} };",
  "b.querySelector('h2').insertAdjacentHTML('beforebegin', `<span class=\"lvp-k\">${L[0]} unlocked</span>`); if (L[0] === 'Diamond') b.querySelector('p').insertAdjacentHTML('afterend', '<p class=\"lvp-sh\">🛡 <b>Permanent shield</b> · can’t be raided</p>'); } catch (e) {} };")
X = """<style>/* diamondshield */html body #coach .crbox.lvp .lvp-sh{display:inline-block;margin:8px auto 0!important;padding:6px 14px;border-radius:99px;background:#E6EDF8;color:#2D4E86!important;font:800 .95rem 'Nunito Sans',sans-serif!important}html body #coach .crbox.lvp .lvp-sh b{color:#2D4E86}</style>
"""
i = s.rfind('</body>'); s = s[:i] + X + s[i:]
open(p, 'w').write(s); print('diamondshield ok')
