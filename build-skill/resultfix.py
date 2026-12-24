# Skill preview (Dec 24, user: "Check those": duel results, the "Unlocked!" pops, the overnight jackpot news).
#  You are on the left from the entry page through live voting to the result (the rival jumped to the left after entry). A Jackpot Duel's
#  rematch keeps the stake you played (it fell back to $2). Pairs Duel results read like the others: "You won!", "So close!" or
#  "Not this time", who won by how much, and no big "You lost $1.00". Last night's jackpot uses the shared prize pop. The star over
#  "Paris done!" stays on screen at 718px. "Back to judging" is "Back to voting".
# Usage: python3 build-skill/resultfix.py in.html out.html   (preview: after friendface.py)
import sys, re
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* resultfix */' in s: sys.exit('resultfix already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)

# ---------- the stake you played ----------
R("LG_FEE = e.st; lgFight(e.k, e.h, e.king, false, e.pid); LG_FEE = F; } }", "/* resultfix */ LG_FEE = S.lgStake = e.st; lgFight(e.k, e.h, e.king, false, e.pid); } }")

# ---------- Pairs Duel result ----------
R("stage(CO ? 'Pairs Duel · coins' : 'Pairs Duel', `<h2>${res === 1 ? 'You win!' : res === 0 ? 'It’s a draw!' : `${esc(r.n)} wins`}</h2><p class=\"pds-l\">${why}</p>",
  "const gap = Math.abs(me.p - b.p), by = res === 0 ? why : `${res === 1 ? 'You' : `<span class=\"rf-n\">${esc(r.n)}</span>`} won ${gap ? `by ${gap} pair${gap === 1 ? '' : 's'}` : me.t !== b.t ? 'in fewer turns' : 'on speed'}`;\n    stage(res === 1 ? 'You won!' : res === 0 ? 'It’s a draw!' : gap <= 1 ? 'So close!' : 'Not this time', `<h2 class=\"rf-h\">${by}</h2>")
R(" : prize('You lost', CO ? 25 : money(FEE), '', CO)}", " : ''}")
R("prize('You won', CO ? 50 : money(PRIZE), CO ? 'Added to your coins' : 'Added to your cash', CO) : res === 0 ?", "prize('You won', CO ? 50 : money(PRIZE), CO ? 'Added to your coins' : 'Added to your cash', CO).replace('class=\"pds-p', 'class=\"rf-w pds-p') : res === 0 ?")
R("Back to judging</button>", "Back to voting</button>", s.count("Back to judging</button>"))

# ---------- last night's jackpot, in the shared prize pop ----------
R("window.__tnDay = dayPop;", "window.__tnDay = dayPop; window.__stPop = pop;")
i = s.index("    const you = N.won ? `<div class=\"jn-you\"><small>YOU WON</small>"); j = s.index("  setInterval(() => { try { lgS(); show(); } catch (e) {} }, 2000);", i)
s = s[:i] + '''    const st = n => `${n} star${n === 1 ? '' : 's'}`, king = `<h3 class="tp-h"><span class="rf-n">@${esc(N.kingH)}</span> took ${mo(N.kingTook)}</h3><p class="tp-p">Most stars last night: ${N.kingN} ⭐</p>`;
    window.__stPop({ title: `${nm[0].toUpperCase() + nm.slice(1).toLowerCase()} Jackpot`, small: N.won ? 'You won last night' : 'Paid out last night', big: mo(N.won || N.jp), line: N.won ? `Your share of ${mo(N.jp)} for ${st(N.y)}` : `Shared by ${N.qn} players`, fan: N.src ? [N.src] : [],
      body: king, cta: 'Play today’s · from $1', go: () => { try { goCash(); } catch (e) {} try { lgCat(k); } catch (e) {} }, link: 'Keep voting', onLink: () => {} });
    const d = document.getElementById('dp'); if (d) d.classList.add('rf-cash'); }
''' + s[j:]

# the Judge Duel win shows your own face, or the trophy when there isn't one (it showed a stranger)
R("document.querySelector('#sheetBody .pj-them img') || {}).src : waSrc() })", "document.querySelector('#sheetBody .pj-them img') || {}).src : /Judge/.test(String(o.nm)) ? (/^(data:|blob:|http|\\.|\\/)/.test((S.user && S.user.pic) || '') ? S.user.pic : '') : waSrc() })")
# long titles on the second ribbon also stop short of the X
R("Math.min(32, Math.round(32 * 15 / Math.max(15, n)))", "Math.min(32, Math.round(32 * 12.2 / Math.max(12.2, n)))", 3)

# ---------- styles ----------
Z = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) '
k = s.index('</head>')
s = s[:k] + '<style>/* resultfix */\n' + \
 Z + '.kg2.dst .kg2-vs.du,' + Z + '.kg2.dst .kg2-who.du,' + Z + '#sheet .stt-wrap.tc.de .de-pair{flex-direction:row-reverse!important}' + Z + '.kg2.dst .kg2-who.du{display:flex!important;justify-content:space-around}' + Z + '.kg2.mk .mk-seg i.m{order:-1}\n' + \
 Z + '#sheet .stt-wrap.tc.de .de-f.l:not(.r) .stt-fr{transform:rotate(3deg)!important}' + Z + '#sheet .stt-wrap.tc.de .de-f.r .stt-fr{transform:rotate(-4deg)!important}' + Z + '.kg2.dst .kg2-vs.du .kg2-ph.king{transform:rotate(3deg)!important}' + Z + '.kg2.dst .kg2-vs.du .kg2-ph.me{transform:rotate(-3deg)!important}\n' + \
 Z + '.jc .jc-v{flex-direction:row-reverse!important}' + Z + '.pj.stj .pj-vs>.pj-me{order:-1;transform:rotate(-4deg)!important}' + Z + '.pj.stj .pj-vs>.pj-them{order:2;transform:rotate(4deg)!important}' + Z + '.pj.stj .pj-me figcaption{transform:rotate(4deg)!important}' + Z + '.pj.stj .pj-them figcaption{transform:rotate(-4deg)!important}\n' + \
 Z + '.pds{box-shadow:0 0 0 4px #F2B72E,0 0 0 5.5px #C98A12,0 18px 40px -12px rgba(0,0,0,.5)!important}' + Z + '.pds .rf-h{margin:8px 0 14px!important;font-size:27px!important}' + Z + '.rf-n{color:#2D4E86}' + Z + '.pds .rf-w{border:0!important;background:#FBF1DF!important;box-shadow:inset 0 0 0 1.5px #EBD9B4,0 3px 0 #E6D2A6}' + Z + '.pds .rf-w b{color:#21784A!important}\n' + \
 Z + ".rf-cash .tp-b{background:linear-gradient(#5FD38C,#23A05A 55%,#178045)!important;text-shadow:0 2px 0 rgba(0,70,30,.35)!important;box-shadow:inset 0 0 0 2px #1C8A4C,0 6px 0 #116A36!important}\n" + \
 Z + '.pds .pds-v{margin-bottom:16px!important}' + Z + '.kg2.dst .kg2-who.du{margin-top:2px!important}' + Z + '.kg2.dst .kg2-vs.du{margin-top:8px!important}' + Z + '.mr-star{top:-94px!important;width:60px!important}\n</style>\n' + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('resultfix ok')
