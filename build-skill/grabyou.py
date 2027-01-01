# grabyou (Jan 2 2027, 08:14, Larry: "the grab concept would make more sense if your score animated up first on the progress bar, and then we saw your opponents start"). Runs after pairscoin.py.
#  The Photo Grab reveal has two turns. Yours: your photo rides the bar up to your score, the gold plate counts and lands. Then the rival's face drops in at the start and climbs towards it, as before.
#  Until your score has landed the lock shows "?" and the bar has no red side. State: RV.fx.pre (1 = your turn, 2 = the rival is about to start), RV.fx.yv (your number so far).
#  usage: python3 grabyou.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("RV.fx = { t, me, roll, won, stage: 1 }; renderGalleries();", "RV.fx = { t, me, roll, won, stage: 1, /* grabyou */ pre: 1, yv: Math.max(1, me.s.total - 22) }; renderGalleries();")
R("T = 350 + ms.reduce((a, b) => a + b, 0); let vi = 0, was = '';", """ys = []; for (let v = Math.max(1, my - 22) + 1; v <= my; v++) ys.push(v); const yms = ys.map((v, i) => 34 + Math.round(120 * Math.pow((i + 1) / ys.length, 3))), Y = 450 + yms.reduce((a, b) => a + b, 0), PRE = Y + 1500, T = PRE + 350 + ms.reduce((a, b) => a + b, 0); let vi = 0, was = '';
    const on1 = () => RV.fx && RV.fx.t === t && RV.fx.stage === 1 && $('#panes').dataset.at === 'studio', yours = i => { if (!on1()) return; if (i >= ys.length) { window.__snd('land', 1); const b = document.querySelector('#studio .hs-you b'); if (b && b.animate) b.animate([{ scale: '1' }, { scale: '1.32' }, { scale: '.94' }, { scale: '1' }], { duration: 460, easing: 'ease-out' }); return; } RV.fx.yv = ys[i]; hsYou(ys[i], my, yms[i]); window.__snd('step', Math.round(i / ys.length * 12)); setTimeout(yours, yms[i], i + 1); };
    setTimeout(yours, 450, 0); setTimeout(() => { if (!on1()) return; RV.fx.pre = 2; renderGalleries(); window.__snd('fly'); }, Y + 800);""")
R("    setTimeout(climb, 350);", "    setTimeout(() => { if (RV.fx && RV.fx.t === t) RV.fx.pre = 0; const g = document.querySelector('#studio .hs.pre2'); if (g) g.classList.remove('pre2'); climb(); }, PRE + 350);")
R("  function hsStep(v, my, ms) {", "  const hsYX = (v, my) => 70 - Math.max(0, my - v) * 2.9;\n  function hsYou(v, my, ms) { const g = document.querySelector('#studio .hs.pre1'); if (!g) return; g.style.setProperty('--st', ms + 'ms'); g.style.setProperty('--yx', hsYX(v, my) + '%'); const n = g.querySelector('.hs-you b'); if (n) n.textContent = v; }\n  function hsStep(v, my, ms) {")
R("const head = rev && !open ? (", "const pre = rev && F.stage === 1 ? F.pre || 0 : 0, head = pre ? (pre === 1 ? 'Your score first' : `Now ${who}…`) : rev && !open ? (")
R("const sub = open || won ?", "const sub = pre ? (pre === 1 ? 'Your photo sets the score to beat.' : `${who} must stay under your ${my}.`) : open || won ?")
R("num = F ? sv : kn || '?';", "num = pre ? '?' : F ? sv : kn || '?';")
R('<span class="hs-mk"></span><span class="hs-you">Your score<b>${my}</b></span>', '<u class="hs-yf"></u><span class="hs-yp"><img src="${me.src}" alt=""></span><em class="hs-yn">You</em><span class="hs-mk"></span><span class="hs-you"><s>Your score</s><b>${pre === 1 ? F.yv : my}</b></span>')
R("F ? ' big rev ' + md + ' rv-res s' + st : ''}\">", "F ? ' big rev ' + (pre ? 'ok pre' + pre : md) + ' rv-res s' + st : ''}\"${pre === 1 ? ` style=\"--yx:${hsYX(F.yv, my0)}%\"` : ''}>")
css = '''@.hs-mk{left:var(--yx,70%);transition:left var(--st,.1s) linear}@.hs-you{right:calc(100% - var(--yx,70%) - 29px);transition:right var(--st,.1s) linear}@.hs-you s{text-decoration:none;transition:opacity .3s}@.pre1 .hs-you s{opacity:0}
@.hs-yf{position:absolute;left:0;top:0;bottom:0;width:var(--yx,70%);border-radius:99px;background:linear-gradient(#FFDF7A,#F2AE22);opacity:0;transition:width var(--st,.1s) linear,opacity .35s}@.pre1 .hs-yf{opacity:1}
@.hs-yp{position:absolute;z-index:3;left:var(--yx,70%);top:50%;width:54px;height:54px;margin:-27px 0 0 -27px;border-radius:50%;overflow:hidden;border:3.5px solid #F2AE22;box-shadow:0 0 0 2.5px #fff,0 4px 8px rgba(10,20,60,.4);background:#fff;opacity:0;transform:scale(.4);transition:left var(--st,.1s) linear;box-sizing:border-box}@.hs-yp img{display:block;width:100%;height:100%;object-fit:cover}@.pre1 .hs-yp{opacity:1;transform:none}
@.hs-yn{position:absolute;left:var(--yx,70%);top:calc(50% + 32px);width:100px;margin-left:-50px;text-align:center;font:900 17px/1 "Nunito Sans",sans-serif;color:#0E1550;opacity:0;transition:left var(--st,.1s) linear,opacity .25s}@.pre1 .hs-yn{opacity:1}
@.pre1 .hs-tk{background:#E7ECF7}@.pre1 .hs-tk i,@.pre2 .hs-tk i{opacity:0}@.pre1 .hs-kn{visibility:hidden}@.pre2 .hs-kn>span{animation:hsIn .5s cubic-bezier(.2,1.5,.4,1) both}@.pre2 .hs-yp{animation:hsOut .3s both}@keyframes hsIn{from{transform:translateY(-70px) scale(.5);opacity:0}}@keyframes hsOut{from{opacity:1;transform:none}to{opacity:0;transform:scale(.4)}}'''.replace('@.', 'html body #studio#studio#studio .')
css = css.replace("html body #studio#studio#studio .pre1 .hs-tk i,", "html body #studio#studio#studio .pre1 .hs-tk i,")
i = s.rfind('</body>'); s = s[:i] + '<style>/* grabyou */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('grabyou ok')
