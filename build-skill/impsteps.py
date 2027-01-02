"""Improve screen to Larry's picture (Jan 2 2027, 18:14): the score bar sits alone in its own card; under it one white box
says what the photo gets at 70 (coins per vote, cash) and at 80 (rivals can't grab it). Medals keep the app's own colours: 70 gold, 80 diamond blue."""
import sys, os, io, base64
from PIL import Image
src, dst = sys.argv[1:3]
s = open(src, encoding='utf8').read()
here = os.path.dirname(os.path.abspath(__file__))
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
im = Image.open(os.path.join(here, 'art/du-coin.webp')).convert('RGBA'); im.thumbnail((100, 100)); o = io.BytesIO(); im.save(o, 'webp', quality=88)
COIN = 'data:image/webp;base64,' + base64.b64encode(o.getvalue()).decode()
R("if (c.dataset.sc === sig && c.querySelector('.sc-pan')) return;", "if (c.dataset.sc === sig && c.parentNode.querySelector('.st-box')) return;")
a = s.index("c.querySelectorAll('.sc-pan,.sc-70').forEach(x => x.remove());"); b = s.index("} catch (e) { window.__scE = String(e); } });", a)
assert b - a < 1600
s = s[:a] + """/* impsteps */ c.parentNode.querySelectorAll('.st-box').forEach(x => x.remove());
  const row = (ic, n, t) => `<div class="st-row"><span class="st-ic">${ic}</span><span class="imk-m st-md"><b>${n}</b></span><i class="st-dv"></i><p>${t}</p></div>`;
  c.insertAdjacentHTML('afterend', `<div class="st-box">${v < 70 ? row('<i class="st-co"></i><i class="st-co"></i>', 70, `Earn ${p.g} coins per vote and play for cash`) : ''}${row(window.__shieldSvg(52), 80, 'Rivals can’t grab your photo or take your coins')}</div>`); """ + s[b:]
C = "html:is(#cgA,#cgB,#cgC,#cgD,#cgE,#cgF,#cgG,#cgH,#cgQ,#cgR,#cgT,html) body:is(#cgI,#cgJ,#cgK,#cgL,#cgM,#cgN,#cgO,#cgP,#cgS,body) .im3.sti"
PH = lambda one, o: f"{C}:has({one}) .im3-ph{{height:clamp(112px,calc(100vh - {o}px),240px)!important;max-height:clamp(112px,calc(100vh - {o}px),240px)!important;min-height:0!important;--pf-h:clamp(112px,calc(100vh - {o}px),240px)!important}}"
css = (PH('.st-box', 545) + PH('.st-row:only-child', 500) + C + " .im3-hold{gap:5px!important}" +
  C + " .im3-card.sc{margin:0 0 8px!important;padding:8px 14px 4px!important;border-radius:20px!important}" +
  C + " .st-box{box-sizing:border-box;width:100%;margin:0 0 11px;padding:5px 12px;border-radius:20px;background:#fff;box-shadow:inset 0 0 0 2px #EFDDBB,0 3px 0 #E5D0A6;text-align:left}" +
  C + " .st-row{display:flex;align-items:center;gap:8px;min-height:52px}" +
  C + " .st-ic{flex:none;position:relative;width:54px;height:52px;display:grid;place-items:center}" + C + " .st-ic svg{display:block;width:50px;height:50px}" +
  C + " .st-co{position:absolute;width:37px;height:37px;left:0;top:4px;background:url(" + COIN + ") center/contain no-repeat}" + C + " .st-co+.st-co{width:31px;height:31px;left:25px;top:15px}" +
  C + " .st-md{flex:none;display:block;width:42px!important;height:52px!important;margin:0!important}" + C + " .st-md>b{font-size:18px!important;line-height:1!important}" +
  C + " .st-dv{flex:none;width:2px;height:34px;border-radius:2px;background:#E7CFA0;margin:0 1px 0 0}" +
  C + " .st-row p{flex:1;min-width:0;margin:0;font:900 16px/1.22 \"Nunito Sans\",sans-serif;color:#0B1238}" +
  "@media (max-height:700px){" + PH('.st-box', 522) + PH('.st-row:only-child', 480) + C + " .st-row{min-height:46px}" + C + " .st-box{padding:4px 12px}" + C + " .st-ic{height:44px}" + C + " .st-ic svg{width:42px;height:42px}" + C + " .st-md{width:36px!important;height:45px!important}" + C + " .st-md>b{font-size:16px!important}" + C + " .st-row p{font-size:15px}}")
i = s.rfind('</body>'); s = s[:i] + '<style>/* impsteps css */' + css + '</style>' + s[i:]
open(dst, 'w', encoding='utf8').write(s); print('impsteps ok')
