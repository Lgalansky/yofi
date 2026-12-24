"""It is called a grab, not a raid (Dec 25, 09:55, user: "It's called grabs"). Runs last, after bigphotos.py.
usage: python3 grabword.py in.html out.html
Reverses the raid wording that raidreels.py brought in: "Photo Raid" > "Photo Grab", raid > grab, raided > grabbed in everything the player reads, including the reels and the sign over the three raccoons. Code names are unchanged."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* grabword */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
i = s.index("  const R = [[/\\bchases off (one|a|the next)"); j = s.index("    [/\\bSHIELDS\\b/g, 'GUARD DOGS']", i); assert j - i < 1500
s = s[:i] + r"""  /* grabword */ const R = [[/\b[Ss]elect a rival to raid\b/g, 'Pick a rival to grab from'], [/^(\s*(?:‹\s*)?)Raid ([A-Z][\w’]*(?:’s gallery)?)(\s*)$/g, '$1Grab from $2$3'], [/\bRaid protection\b/g, 'Grab-proof'], [/\braid protection\b/g, 'grab-proof'],
    [/\btried to raid you\b/g, 'tried to grab your photo'], [/\braided you\b(?!r)/g, 'grabbed your photo'], [/\bRaided you\b(?!r)/g, 'Grabbed yours'], [/\bblocks (a|one) raid\b/gi, 'blocks $1 grab'], [/\bRaid you didn/g, 'Grab you didn'], [/\bYour raid on\b/g, 'Your grab for'],
    [/\bRAIDS\b/g, 'GRABS'], [/\bRAIDED\b/g, 'GRABBED'], [/\bRAID\b/g, 'GRAB'], [/\bRaided\b/g, 'Grabbed'], [/\braided\b/g, 'grabbed'], [/\bRaiders\b/g, 'Grabbers'], [/\braiders\b/g, 'grabbers'], [/\bRaider\b/g, 'Grabber'], [/\braider\b/g, 'grabber'],
    [/\bRaiding\b/g, 'Grabbing'], [/\braiding\b/g, 'grabbing'], [/\bRaids\b/g, 'Grabs'], [/\braids\b/g, 'grabs'], [/\bRaid\b/g, 'Grab'], [/\braid\b/g, 'grab'],
""" + s[j:]
R("const T = /grab|shield/i, fix", "const T = /raid|shield/i, fix")
R("e.textContent !== '🔒 Photo Raids open after Lake Como') e.textContent = '🔒 Photo Raids open after Lake Como';", "e.textContent !== '🔒 Photo Grabs open after Lake Como') e.textContent = '🔒 Photo Grabs open after Lake Como';")
R("`It blocks one Photo Raid, so", "`It blocks one Photo Grab, so", 2)
R("steal: 'Photo Raid!' }[sp.k]", "steal: 'Photo Grab!' }[sp.k]")
R("steal: 'a Photo Raid' }[SP()]", "steal: 'a Photo Grab' }[SP()]")
R('aria-label="Photo Raid!"><b>Photo Raid!</b>', 'aria-label="Photo Grab!"><b>Photo Grab!</b>') if s.count('aria-label="Photo Raid!"><b>Photo Raid!</b>') else R('aria-label=\\"Photo Raid!\\"><b>Photo Raid!</b>', 'aria-label=\\"Photo Grab!\\"><b>Photo Grab!</b>')
open(sys.argv[2], 'w', encoding='utf8').write(s); print('grabword ok')
