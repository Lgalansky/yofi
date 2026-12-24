"""The user's own reel symbols (Dec 25, 08:42, design picture "Reel wins": "Let's use these"). Runs last, after boosts.py.
usage: python3 raidreels.py in.html out.html
- Reels: gold frame, cream cells, his jester hat, 2x thumb, 2x photo, corgi shield and raccoon; coin and heart drawn to match (`home-assets/reeltiles/`).
- Three raccoons open the original raid screen (08:44, user: compare before changing the raid screen). Lands by itself once raids are unlocked, about every 30 to 45 votes.
- "Photo Raid" replaces "Photo Grab" everywhere the player reads it (his picture supersedes the Dec 19 name)."""
import sys, os, re, json, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* raidreels */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'home-assets', 'reeltiles')
A = {f[:-5]: 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(D, f), 'rb').read()).decode() for f in os.listdir(D)}
# ---- symbols ----
i = s.index("SY = { c: IMG,"); j = s.index(", SP = () =>", i); assert j - i < 900
s = s[:i] + "RA = window.__reelArt = " + json.dumps(A) + ", /* raidreels */ SY = Object.fromEntries(Object.entries(RA).map(([k, v]) => [k, `<img class=\"rc\" src=\"${v}\" alt=\"\">`])), ELSE = ['coins', 'x2', 'x2p']" + s[j:]
R("[['h', 'c', 'r', 'p'], ['c', 's', 'h', 'r'], ['p', 'h', 'c', 's']][i].slice()", "[['h', 'c', 'coins', 'x2'], ['c', 'x2p', 'h', 'coins'], ['x2', 'h', 'c', 'x2p']][i].slice()")
R("last = ['c', 'h', 'p'],", "last = ['c', 'h', 'coins'],")
R("x2: 'Double coins for 10 votes!', x2p: 'Your photos earn double!', shield: 'You got a Guard Dog!', steal: 'You won a photo grab!'", "x2: '2× vote rewards!', x2p: '2× photo earnings!', shield: 'Guard Dog!', steal: 'Photo Raid!'")
R("steal: 'a photo grab' }[SP()]", "steal: 'a Photo Raid' }[SP()]")
# ---- Photo Raid ----
R("else if (kind === 'steal') setTimeout(() => { try { raidStart(); } catch (e) {} }, 1300);", "else if (kind === 'steal') setTimeout(() => { try { window.__raidFree(); } catch (e) {} }, 1500);")
R("(kind === 'shield' && window.__mrGrab && window.__mrGrab())))", "(/^(shield|steal)$/.test(kind) && window.__mrGrab && window.__mrGrab() && (kind !== 'steal' || (S.photos || []).some(p => p.s && !p.card && !p.heldBy)))))")
R("S.vfRaidAt = n + 10 + Math.floor(Math.random() * 6); if (RD_POOL()", "S.vfRaidAt = n + 30 + Math.floor(Math.random() * 16); if (RD_POOL()")
# ---- the reels sit just above the Photo Bank tab, so they never move when new photos arrive ----
R("setInterval(() => { try { const j = document.getElementById('jcard'), pn = document.getElementById('panes'); if (!j || !pn || pn.dataset.at !== 'judge') return;", "const vfit = window.__vfFit = () => { try { const j = document.getElementById('jcard'), pn = document.getElementById('panes'); if (!j || !pn || pn.dataset.at !== 'judge') return;")
R("j.classList.add('vf-fit'); const t = k < .995 ? `scale(${k.toFixed(3)})` : ''; if (j.style.transform !== t) j.style.transform = t;\n} catch (e) {} }, 300);", "const nw = !j.classList.contains('vf-fit'); j.classList.add('vf-fit'); const t = k < .995 ? `scale(${k.toFixed(3)})` : ''; if (j.style.transform !== t) { if (nw) { j.style.transition = 'none'; requestAnimationFrame(() => requestAnimationFrame(() => { j.style.transition = ''; })); } j.style.transform = t; }\n} catch (e) {} }; setInterval(vfit, 300);")
R("$('#jcard').classList.add('out'); await sleep(90);\n  renderJudge();", "$('#jcard').classList.add('out'); await sleep(90);\n  renderJudge(); if (window.__vfFit) window.__vfFit();")
R("m = (a + b) / 2 - r.top;", "m = b - r.top - 9 - el.offsetHeight / 2;")
# ---- wording: raid, not grab ----
i = s.index("  const R = [[/\\bRaid protection\\b/g, 'Grab-proof']"); j = s.index("    [/\\bSHIELDS\\b/g, 'GUARD DOGS']", i); assert j - i < 1500
s = s[:i] + "  const R = [[/\\bchases off (one|a|the next) (photo )?grab\\b/g, 'blocks $1 Photo Raid'], [/\\bstops one grab\\b/g, 'blocks one Photo Raid'], [/\\bGrabs\\b/g, 'Raids'], [/\\bPhoto [Gg]rab\\b/g, 'Photo Raid'], [/\\bphoto grab\\b/g, 'Photo Raid'], [/\\bGrab\\b/g, 'Raid'], [/(\\b[Uu]p for )?\\bgrabs\\b/g, (m, u) => u ? m : 'raids'], [/\\bgrabbed\\b/g, 'raided'], [/\\bGrabbed\\b/g, 'Raided'], [/\\bgrab\\b/g, 'raid'],\n" + s[j:]
R("const T = /raid|shield/i, fix", "const T = /grab|shield/i, fix")
R("if (/grab/i.test(e.textContent) && e.textContent !== '🔒 Photo Grabs open after Lake Como') e.textContent = '🔒 Photo Grabs open after Lake Como';", "if (/grab|raid/i.test(e.textContent) && e.textContent !== '🔒 Photo Raids open after Lake Como') e.textContent = '🔒 Photo Raids open after Lake Como';")
R("/Start grab/.test(a.textContent", "/Start (grab|raid)/.test(a.textContent")
R("`It chases off the next photo grab, so your photos keep earning for you.", "`It blocks one Photo Raid, so your photos keep earning for you.", 2)
for k, f in (('ST_IMG', 'steal'), ('SHD_IMG', 'shield')):
    s, n = re.subn(r"\b" + k + r" = 'data:[^']+'", lambda m: k + " = '" + A[f] + "'", s); assert n == 1, (k, n)
P = 'html:is(#rrA,#rrB,#rrC,#rrD,#rrE,#rrF,html) body:is(#rrG,#rrH,#rrI,#rrJ,#rrK,#rrL,body)'
C = """
@ #rl{padding:6px!important;gap:4px!important;border-radius:22px!important;background:linear-gradient(#FFE04A,#F5B60D 55%,#D98C05)!important;box-shadow:inset 0 2px 1px rgba(255,255,255,.75),inset 0 -2px 2px rgba(150,80,0,.45),0 4px 0 #A8690A,0 10px 18px rgba(20,30,70,.3)!important}
@ #rl>i{width:78px!important;height:77px!important;border-radius:16px!important;background:#F9EEDB!important;box-shadow:0 0 0 1.500px #C27C0C!important;overflow:hidden!important}
@ #rl>i>img.rc{width:100%!important;height:100%!important;object-fit:cover!important;display:block!important}
@ #rl .rl-s>img.rc{width:100%!important;height:77px!important;object-fit:cover!important;margin:0!important;display:block!important}
@ #rl .go{box-shadow:0 0 0 1.500px #C27C0C!important} @ #rl .go .rl-s{animation:rrSpin .22s linear infinite!important}
@ #rl.win>i,@ #rl.big>i{box-shadow:0 0 0 2px #fff,0 0 14px 4px #FFE27A!important}
@ #rl.big{box-shadow:inset 0 2px 1px rgba(255,255,255,.75),0 4px 0 #A8690A,0 0 0 4px #fff,0 0 28px 12px #FFE27A!important}
@ #judge .rl-g img.rc{width:27px!important;height:27px!important;border-radius:7px!important;box-shadow:0 0 0 1.500px #D98C05!important;margin:-3px 0!important}
@ #coach .crbox.gdp img{background:#F9EEDB!important;object-fit:cover!important}
@media (max-height:780px){ @ #rl>i{width:70px!important;height:62px!important} @ #rl .rl-s>img.rc{height:62px!important} @ #rl{padding:5px!important} @ #rl .go .rl-s{animation-name:rrSpinS!important} }
@keyframes rrSpin{from{transform:translateY(-308px)}to{transform:translateY(0)}}
@keyframes rrSpinS{from{transform:translateY(-248px)}to{transform:translateY(0)}}
""".replace('@media', '%m').replace('@keyframes', '%k').replace('@ ', P + ' ').replace('%m', '@media').replace('%k', '@keyframes')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* raidreels css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('raidreels ok')
