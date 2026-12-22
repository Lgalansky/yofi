# Skill preview (Dec 23, user: "I'm happy with all the changes… do all the changes we spoke about"):
#  everything around the new missions road that isn't the road itself. The road (12 places, two patterns, pops) is in roadmap.js.
#  1 the eight new place pictures (road-assets/places/*.webp)  2 duels keep the rival and photo from the page  3 Judge Duels count for missions
#  4 the coin jar fits its card  5 Improve button clear of the bottom bar  6 Games order, Jackpot card and the red jackpot badge
# Usage: python3 build-skill/places.py in.html out.html   (preview: after cash70.py)
import sys, os, base64, json
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
D = os.path.dirname(os.path.abspath(__file__)) + '/road-assets/places/'
s = open(src, encoding='utf-8').read()
if '/* places */' in s: sys.exit('places already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# 1 pictures
imgs = {f[:-5]: 'data:image/webp;base64,' + base64.b64encode(open(D + f, 'rb').read()).decode() for f in sorted(os.listdir(D)) if f.endswith('.webp')}
i = s.index('<script>/* roadmap pictures */'); j = s.index('</script>', i) + 9
s = s[:j] + '\n<script>/* places */Object.assign(window.__MRA, ' + json.dumps(imgs) + ');</script>' + s[j:]
old = "const img = G[Math.min(G.length - 1, window.__mrAt ? window.__mrAt() : window.__GM.state().open)].img;"
R(old, "const img = (window.__mrBg && window.__mrBg()) || G[0].img;")
# 2 same rival, same photo, from the duel page to the result (coins and cash)
R("openGemBattle(CC_COIN, null, { photo: me, free: false })", "openGemBattle(CC_COIN, null, { photo: me, free: false, rival: { h, n: rvName(h), src: rs } })")
R("openGemBattle(CC_COIN, null, { photo: m, free: false })", "openGemBattle(CC_COIN, null, { photo: m, free: false, rival: { h, n: rvName(h), src: rs } })")
R("return; } openCashBattle(1, null, ph); };", "return; } window.__dxO = o; window.__rvNext = rv.src; openCashBattle(1, null, ph); };")
# 3 a Judge Duel counts when it starts (coins or cash)
R("S.gems -= QS_COIN; save(); paintGems(); window.__qsPractice = 1;", "S.gems -= QS_COIN; window.__mrEv && window.__mrEv('jd'); save(); paintGems(); window.__qsPractice = 1;")
R("onGo: () => { window.__dxJ = h; o.onGo(); }", "onGo: () => { window.__dxJ = h; const c0 = S.cash || 0; o.onGo(); if ((S.cash || 0) < c0) window.__mrEv && window.__mrEv('jd'); }")
R("const MIS = !!(window.__mrOn && window.__mrOn('sp')), best", "const MIS = !!(window.__mrOn && window.__mrOn('sp')) || !!(window.__mrDone && window.__mrDone()), best")
R("window.__GM.state().open >= 2; if (op) { close(); duelSetup(); }", "window.__GM.state().open >= 2; if (op && !MIS) { close(); duelSetup(); }")
R("  function goGames() { try { go('gallery'); } catch (e) {} }", "  function goGames() { try { go(window.__mrDone && window.__mrDone() ? 'judge' : 'gallery'); } catch (e) {} }")
R("""data-re>Rematch · ${money(FEE)}</button><button class="rv-lk" data-back>Back to games</button>""", """data-re>Rematch · ${money(FEE)}</button><button class="rv-lk" data-back>${window.__mrDone && window.__mrDone() ? 'Keep voting' : 'Back to games'}</button>""")
R("window.__dxJ && !pr ? { h: window.__dxJ } : {})", "(pr ? window.__dxJp : window.__dxJ) ? { h: pr ? window.__dxJp : window.__dxJ } : {})", 2)
R("const h = !window.__qsPractice && window.__dxJ; window.__dxJlast", "const h = window.__qsPractice ? window.__dxJp : window.__dxJ; window.__dxJlast")
R("go: () => coinPlay(QS_COIN, () => sprPractice())", "go: () => coinPlay(QS_COIN, () => { window.__dxJp = h; sprPractice(); })")
R("'$1 coins'); r.after(a); }", "'$1 coins'); r.after(a); const bk = c.querySelector('#cpBack'); if (bk && window.__mrDone && window.__mrDone()) { a.textContent = 'Keep voting'; a.onclick = () => bk.click(); } }")
# 4 jar card: the second line is always the rate
R("w.per ? `${w.per} coins per vote` : 'Coins land when voters pick them'", "`${w.per || rateNow()} coins per vote`")
R("  const who = () => { let h = []; try { h = jarHung(); }", "  const rateNow = () => { const p = (S.photos || []).filter(x => x.s && !x.heldBy).sort((a, b) => b.s.total - a.s.total)[0]; return p ? GAL.BASE * galMult(p.s.total) : GAL.BASE; };\n  const who = () => { let h = []; try { h = jarHung(); }")
# 6 Games: Coin Play, Free Roll, Jackpot Duels, Quick Duels
R("const ORDER = [0, 1, 2, 3];", "const ORDER = [1, 0, 2, 3];")
R("const hero = jp.filter(x => x.on).sort((a, b) => parseFloat(b.amt.replace(/[$,]/g, '')) - parseFloat(a.amt.replace(/[$,]/g, '')))[0] || jp[0];",
  "const amt = x => parseFloat(x.amt.replace(/[$,]/g, '')) || 0, top = L => L.slice().sort((a, b) => amt(b) - amt(a))[0], hero = top(jp.filter(x => x.on)) || top(jp.filter(x => best(x.k))) || top(jp);\n    const HM = hero && best(hero.k), HL = hero && HM && hero.img === HM.src, HW = { pets: 'pet', travel: 'view', selfie: 'family photo', fitness: 'garden', style: 'home', food: 'kitchen', night: 'nature shot' }, HN = HM ? `<i class=\"jh-nm\">${esc(alName(HM))}</i>` : '';\n    const HT = hero && { b: HL ? 'You’re in the lead' : `Beat this ${HW[hero.k] || 'photo'}`, s: HL ? `Hold it with ${HN} until midnight.` : hero.on ? `Take the lead with ${HN}, then hold it.` : HM ? `Get ${HN} to ${CFG.QUALIFY}, then take the lead.` : 'Add a photo to take it on.', e: HL ? 'View ›' : hero.on ? 'Beat it · $1' : HM ? 'Get ready ›' : 'Add a photo ›', c: hero.on && !HL ? 'jh-c' : 'jh-f' };")
i = s.index('      <button class="gx-hero" data-gxk="${hero.k}">'); j = s.index("</span></button>` : ''}", i)
s = s[:i] + '''      <button class="gx-hero jh" data-gxk="${hero.k}"><i class="jh-tag">⏱ Pays at midnight</i><span class="gx-hp"><img class="b" src="${hero.img}" alt="">${(window.__mrCup || '').replace(/mrT/g, 'mrT2')}</span>
        <span class="gx-ht"><b>${HT.b}</b><strong>${hero.amt}</strong><small>${HT.s}</small><em class="${HT.c}">${HT.e}</em>''' + s[j:]
# the red badge on Games is the jackpot itself (challenges are counted on My games)
R("const c = b.querySelector('.gb-n'); if (c) { c.hidden = !n; c.textContent = n; } };",
  "let pot = 0; try { const L = lgS(), ks = CATS8.filter(k => k !== 'any'), on = ks.filter(k => lgMine(k)), any = ks.filter(k => (S.photos || []).some(p => p.s && p.cat === k)); pot = Math.max(...(on.length ? on : any.length ? any : ks).map(k => L.jp[k] || 0)); } catch (e) {}\n    const c = b.querySelector('.gb-n'); if (c) { const t = pot >= 1000 ? `$${(Math.floor(pot / 100) / 10)}K` : pot ? `$${Math.round(pot)}` : ''; c.hidden = !t; if (c.textContent !== t) c.textContent = t; c.classList.toggle('jp', !!t); } };")
# 5 the Improve button always sits above the bottom bar: the photo gives up the height it needs
css = '''<script>/* places: improve fit */setInterval(function(){try{var st=document.querySelector('.im3'),ph=st&&st.querySelector('.im3-ph'),b=st&&st.querySelector('.im3-foot .im3-go'),n=document.querySelector('nav.seg'),pane=document.getElementById('studio');if(!ph||!b||!n||!pane||pane.scrollTop>2||scrollY>2)return;var nr=n.getBoundingClientRect(),over=b.getBoundingClientRect().bottom+12-nr.top;if(b.offsetParent&&nr.height>20&&nr.top>400&&over>0){var h=ph.getBoundingClientRect().height;if(h>121){ph.style.aspectRatio='auto';ph.style.setProperty('height',Math.max(120,Math.round(h-over))+'px','important');}}}catch(e){}},200);</script><style>/* places */
html body #shell #judge #eaCard .bj .bj-art,html body #shell #judge #eaCard .bj .bj-art svg{width:56px!important;height:54px!important;margin:0 auto!important;display:block!important}
html body nav.seg #segGallery.gb-btn.gb-btn .gb-n.jp{right:-8px;top:0;width:auto;height:auto;padding:3px 8px;background:#E0263B;font:900 12.5px/1.2 "Nunito Sans",sans-serif;box-shadow:0 0 0 2px #fff,0 2px 6px rgba(150,0,20,.4);z-index:3;white-space:nowrap}
html body nav.seg #segGallery .pp-badge{display:none!important}
html body #gallery .gx .gx-hero.jh{position:relative!important;overflow:visible!important;display:grid!important;grid-template-columns:152px 1fr!important;gap:8px!important;align-items:center!important;padding:22px 12px 16px!important;margin-top:14px!important}
html body #gallery .gx .gx-hero.jh .gx-hp{width:152px!important;height:172px!important}
html body #gallery .gx .gx-hero.jh .gx-hp img{left:2px!important;top:2px!important;width:128px!important;height:160px!important;transform:rotate(-4deg)!important;border-width:5px!important}
html body #gallery .gx .gx-hero.jh .gx-hp::before,html body #gallery .gx .gx-hero.jh .gx-hp::after{display:none!important}
.jh .mr-cup{right:-4px;bottom:-4px;width:72px;height:72px;z-index:4}
.jh-tag{position:absolute;left:14px;top:-11px;padding:4px 12px;border-radius:99px;background:#E0263B;color:#fff;font:900 14px/1.2 "Nunito Sans",sans-serif;font-style:normal;box-shadow:0 0 0 2px #fff;z-index:3}
html body #gallery .gx .gx-hero.jh .gx-ht b{font-size:1.22rem!important;white-space:normal!important;line-height:1.1!important}
html body #gallery .gx .gx-hero.jh .gx-ht em.jh-c{background:linear-gradient(#3FBF6E,#15803D)!important;color:#fff!important}
html body #gallery .gx .gx-hero.jh .gx-ht em.jh-f{background:linear-gradient(#4c86f5,#1c45b5)!important;color:#fff!important}
.jh-nm{font-style:italic;font-weight:900}
</style>'''
k = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:k] + css + s[k:]
open(p, 'w', encoding='utf-8').write(s)
