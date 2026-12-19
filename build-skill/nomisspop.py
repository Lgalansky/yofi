# nomisspop (Dec 19, user screenshots of "Your first mission" and "Mission complete!": "Not sure I need these.
#  It's simple to understand on the banner on voting"):
#  - The opening's welcome gift still adds +50 coins (coins still fly to the balance) but its pop no longer shows:
#    the opening closes straight into the Vote screen, where the mission card says what to do.
#  - Plain "Mission complete!" pops (Vote 20 times, Try a photo grab, Play your first duel) become a short toast
#    ("Mission complete · +N coins"); the mission card moves on to the next mission by itself.
#  - Kept: the "<photo> is Gold!" reveal (Free Roll unlocked) and "New games open!" (they show something new).
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* nomisspop */' in s: sys.exit('nomisspop already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)

# welcome gift pop: close it straight away (same as its Keep voting)
R("    if (h) h.textContent = 'Your first mission';",
  "    /* nomisspop */ if (k) { k.click(); return; }\n    if (h) h.textContent = 'Your first mission';")
R("<style>/* missions-v2 */",
  "<style>/* nomisspop */\n#fv .fv-pop:has(#fvAdd){visibility:hidden!important}\n</style>\n<style>/* missions-v2 */")

# mission complete pops -> toast
a = s.index("        win: () => { coins(100); cel({ title: 'Mission complete!'")
b = s.index("\n", s.index("\n", a) + 1)
s = s[:a] + "        win: () => { coins(100); toast('Mission complete · +100 coins'); } }," + s[b:]
R("win: () => { coins(50); cel({ title: 'Mission complete!', text: '<b>+50 coins.</b> Next mission: play your first duel.', cta: 'Next mission', onCta: () => {}, later: '', onLater: null }); } },",
  "win: () => { coins(50); toast('Mission complete · +50 coins'); } },")
R("win: () => { coins(50); cel({ title: 'Mission complete!', text: '<b>+50 coins.</b> Next mission: get a second photo to 70.', cta: 'Next mission', onCta: () => {}, later: '', onLater: null }); } },",
  "win: () => { coins(50); toast('Mission complete · +50 coins'); } },")
open(p, 'w', encoding='utf-8').write(s)
print('nomisspop ok')
