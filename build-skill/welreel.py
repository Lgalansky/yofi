"""The five welcome votes play on the reels (Dec 25, 14:50, user: "We need to build the voting pre reg with the slot", "Yes" to the mock-up). Runs last, after packcta.py.
usage: python3 welreel.py in.html out.html
- Reels under the photos before sign-up; each vote spins all three with the main game's sounds and lands three coins, +5. Every welcome vote has always paid 5, so every welcome spin wins.
- "Tap a photo to spin" before the first vote, "Last vote!" before the fifth, with three faint gifts waiting.
- Fifth vote: the third reel slows with the drum roll, three gifts land, then the welcome gift opens. Total stays 75 coins.
- "36% picked this too" and "Sample result" are gone. The sign-up card says what comes next: match the crowd to win 10."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* welreel */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("  setInterval(() => { try { place(); if (!busy && !S.rlSp && S.rlQ", "  /* welreel */ window.__wReel = { sy: SY, spin: sSpin, stop: sStop, drum: sDrum, win: sWin };\n  setInterval(() => { try { place(); if (!busy && !S.rlSp && S.rlQ")
R('<div class="fv-pillw"><span class="fv-pill" id="fvPill"></span><small class="fv-smp" id="fvSmp">Sample result</small></div>', '<div class="fv-pillw wlr-w"><div class="wlr" id="fvRl" aria-hidden="true"></div><span class="fv-pill wlr-p" id="fvPill"></span></div>')
R("""const pl = $('#fvPill'); pl.innerHTML = '<em aria-hidden="true">👆</em> Tap a photo to vote'; $('#fvSmp').classList.remove('on');
  }""", """wReady();
  }
  // ---- the reels, before sign-up ----
  const GF = '<span class="wlr-g">🎁</span>', wSy = k => k === 'gift' ? GF : (window.__wReel ? window.__wReel.sy[k] : '') || '', wSnd = (f, ...a) => { try { window.__wReel[f](...a); } catch (e) {} };
  function wReady() { const n = Math.min(S.fvV || 0, GOAL), r = $('#fvRl'), pl = $('#fvPill'), last = n === GOAL - 1; if (!r) return;
    pl.innerHTML = last ? 'Last vote!' : '<em aria-hidden="true">👆</em> Tap a photo to spin'; pl.classList.toggle('off', !(n === 0 || last));
    r.className = 'wlr' + (last ? ' arm' : ''); r.innerHTML = (last ? ['gift', 'gift', 'gift'] : n ? ['c', 'c', 'c'] : ['coins', 'h', 'x2']).map(k => `<i>${wSy(k)}</i>`).join(''); }
  function wSpin(last, done) { const r = $('#fvRl'), W = last ? [320, 640, 1950] : [320, 560, 820]; if (!r) { done(); return; }
    const K = last ? ['h', 'gift', 'c', 'coins'] : ['h', 'c', 'coins', 'x2']; r.className = 'wlr'; $('#fvPill').classList.add('off');
    [...r.children].forEach((c, i) => { const o = K.slice(i).concat(K.slice(0, i)); c.className = 'go'; c.innerHTML = `<span class="wlr-s">${o.concat(o).map(k => `<i>${wSy(k)}</i>`).join('')}</span>`; }); wSnd('spin');
    if (last) setTimeout(() => { if (r.children[2]) r.children[2].classList.add('slow'); r.classList.add('hold'); wSnd('drum', W[2] - W[1] - 60); }, W[1] + 30);
    W.forEach((ms, i) => setTimeout(() => { const c = r.children[i]; if (c) { c.className = 'land'; c.innerHTML = wSy(last ? 'gift' : 'c'); } wSnd('stop', i);
      if (i === 2) { r.className = 'wlr win'; const t = document.createElement('b'); t.className = 'wlr-t' + (last ? ' g' : ''); t.textContent = last ? 'Welcome gift!' : `+${PER} coins`; r.appendChild(t); wSnd('win', last ? 8 : PER); setTimeout(() => { t.remove(); r.classList.remove('win'); }, last ? 1700 : 1050); done(); } }, ms)); }""")
R("    $('#fvPill').innerHTML = `${pc}% picked this too`; $('#fvSmp').classList.add('on');\n", "")
R("S.gems = (S.gems || 0) + PER; save(); voteCoins();", "S.gems = (S.gems || 0) + PER; save();")
R("    setTimeout(() => { busy = false; if (n >= GOAL) gift(); else fill(PAIRS[n % PAIRS.length], true); }, 1900);",
  "    wSpin(n >= GOAL, () => { if (n >= GOAL) { gift(); return; } voteCoins(); setTimeout(() => { busy = false; fill(PAIRS[n % PAIRS.length], true); }, 1100); });")
R("Create a free account to keep them and win more.'", "Create a free account to keep them.<b class=\"wlr-nx\">Next: match the crowd to win 10</b>'")
P = 'html:is(#wrA,#wrB,#wrC,#wrD,#wrE,#wrF,#wrG,html) body:is(#wrH,#wrI,#wrJ,#wrK,#wrL,#wrM,#wrN,body)'
C = """
@ #fv .fv-pair{padding-bottom:12px!important}
@ #fv .fv-pillw.wlr-w{position:relative;z-index:6;flex:none;margin:0 0 8px!important;height:112px!important;min-height:0!important;justify-content:flex-start!important}
@ #fv .wlr{position:relative;display:flex;gap:4px;padding:6px;border-radius:21px;background:linear-gradient(#FFE04A,#F5B60D 55%,#D98C05);box-shadow:inset 0 2px 1px rgba(255,255,255,.75),inset 0 -2px 2px rgba(150,80,0,.45),0 4px 0 #A8690A,0 10px 18px rgba(20,30,70,.3);transition:transform .2s cubic-bezier(.3,1.6,.5,1)}
@ #fv .wlr{overflow:visible!important}
@ #fv .lvn.srv .say{width:100%!important;max-width:none!important;margin-left:auto!important;margin-right:auto!important;padding-left:12px!important;padding-right:12px!important;box-sizing:border-box!important;text-align:center!important}
@ #fv .wlr>i{position:relative;display:grid;place-items:center;width:72px;height:64px;border-radius:15px;background:#F9EEDB;box-shadow:0 0 0 1.500px #C27C0C;overflow:hidden;font-style:normal}
@ #fv .wlr .rc{width:100%!important;height:64px!important;object-fit:cover!important;display:block!important}
@ #fv .wlr-g{font-size:40px;line-height:1}
@ #fv .wlr-s{position:absolute;left:0;right:0;top:0;display:flex;flex-direction:column}
@ #fv .wlr-s>i{display:grid;place-items:center;height:64px;flex:none;font-style:normal}
@ #fv .wlr .go .wlr-s{animation:wrSpin .24s linear infinite;filter:blur(1.200px)}
@ #fv .wlr .go.slow .wlr-s{animation-duration:.62s;filter:none}
@ #fv .wlr .land>*{animation:rlLand .28s cubic-bezier(.3,1.7,.5,1)}
@ #fv .wlr.hold{animation:lsShk .09s linear infinite}
@ #fv .wlr.hold>i:not(.slow),@ #fv .wlr.win>i{box-shadow:0 0 0 2px #fff,0 0 14px 4px #FFE27A}
@ #fv .wlr.win{transform:scale(1.08);box-shadow:inset 0 2px 1px rgba(255,255,255,.75),0 4px 0 #A8690A,0 0 0 4px #fff,0 0 28px 12px #FFE27A}
@ #fv .wlr.arm{animation:lsArm .8s ease-in-out infinite alternate}
@ #fv .wlr.arm>i>*{opacity:.42}
@ #fv .wlr-t{position:absolute;z-index:5;left:50%;top:-29px;transform:translateX(-50%) rotate(-3deg);padding:6px 14px;border:3px solid #fff;border-radius:99px;background:#F2503F;color:#fff;font:900 19px/1 Fraunces,serif;white-space:nowrap;box-shadow:0 3px 8px rgba(20,30,70,.3)}
@ #fv .wlr-t.g{background:#1346CC;border-color:#FFD530;font-size:20px}
@ #fv .fv-pill.wlr-p{position:absolute;left:50%;top:82px;transform:translateX(-50%);padding:5px 16px!important;font-size:16px!important;line-height:1.25!important;white-space:nowrap;transition:opacity .15s}
@ #fv .fv-pill.wlr-p.off{opacity:0;visibility:hidden}
@ #fv .wlr-nx{display:block;margin-top:6px;color:#1E3F9E;font-weight:900}
%m (max-height:780px){ @ #fv .fv-pillw.wlr-w{height:94px!important} @ #fv .wlr{padding:5px} @ #fv .wlr>i{width:62px;height:52px} @ #fv .wlr .rc,@ #fv .wlr-s>i{height:52px!important} @ #fv .wlr-g{font-size:33px} @ #fv .fv-pill.wlr-p{top:67px;font-size:15px!important;padding:3px 14px!important} }
%m (prefers-reduced-motion:reduce){ @ #fv .wlr,@ #fv .wlr *{animation:none!important;transition:none!important} }
%k wrSpin{from{transform:translateY(-50%)}to{transform:none}}
""".replace('@ ', P + ' ').replace('%m', '@media').replace('%k', '@keyframes')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* welreel css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('welreel ok')
