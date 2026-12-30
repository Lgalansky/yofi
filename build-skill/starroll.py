"""The Daily Free Roll ranks like Best of Category (Dec 31, 09:28, Larry: "Yea same as jackpot duel"). Runs after gamesfit.py.
usage: python3 starroll.py in.html out.html
- A photo only faces photos from its own category. Every win is 1 star. All categories share one board; the most stars at 8 PM win.
- Today's top photos shows the photos themselves, each with its category and stars. How to play, the winners pop and the rules page say the same.
- The page headline no longer repeats above How to play and Today's top photos.
Simulated in this preview: the rivals' stars and your star count (it grows as you vote and stays under 3rd place, to match the 8 PM result). In the real build every photo must get the same number of match-ups."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* starroll */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
R("const pcatName = k => (PCATS.find(c => c[0] === k) || [])[1] || '';", "const pcatName = k => (PCATS.find(c => c[0] === k) || [])[1] || ''; /* starroll */ window.__srCat = p => p && p.cat && p.cat !== 'any' ? pcatName(p.cat) : ''; window.__srNm = p => alName(p); window.__srTop = [['maya', 91, 50, 'Pets'], ['james', 88, 30, 'Travel'], ['sophie', 86, 20, 'Food']]; window.__srPic = c => (window.__rollPic || {})[c] || ''; window.__srStars = v => Math.min(85, Math.max(1, Math.round(v * .6)));")
R("const lead = [['maya', 91], ['james', 88], ['sophie', 86]];", "const lead = window.__srTop;")
R("""${lead.map(([h, v], i) => `<div class="frp-lr"><em class="m${i + 1}">${i + 1}</em>${av(h)}<b>@${h}</b><span>${v} votes</span></div>`).join('')}""",
  """${lead.map(([h, v, z, k], i) => `<div class="frp-lr"><em class="m${i + 1}">${i + 1}</em><img class="srl-p" src="${window.__srPic(k)}" alt="${k} photo"><b>@${h}<small>${k}</small></b><span class="srl-s" aria-label="${v} stars">★ ${v}</span></div>`).join('')}""")
R("""<span class="frp-you">Y</span><b>Your photo</b><span>${ent ? Math.max(1, Math.round(dv * 0.6)) + ' votes' : 'Not entered'}</span>""",
  """${ent ? `<img class="srl-p" src="${ent.src}" alt="">` : '<span class="frp-you">Y</span>'}<b>Your photo<small>${ent ? window.__srCat(ent) : 'Not entered yet'}</small></b>${ent ? `<span class="srl-s" aria-label="${window.__srStars(dv)} stars">★ ${window.__srStars(dv)}</span>` : ''}""")
R("The most-voted photos at 8 PM win.</p>", "The most stars at 8 PM win.</p>")
R("<li><i>❤️</i>Players vote on it until 8 PM</li><li><i>🏆</i>The most-voted photos win: top 3 win cash, 4th–20th win coins</li>",
  "<li><i>❤️</i>It only faces its own category, like pets against pets</li><li><i>⭐</i>Every time voters pick your photo, it wins 1 star</li><li><i>🏆</i>Most stars at 8 PM win: top 3 win cash, 4th–20th win coins</li>")
R("At 8 PM the 3 most-voted photos win $50, $30 and $20,", "Your photo only faces photos from its own category, and every win is 1 star. At 8 PM the 3 photos with the most stars win $50, $30 and $20,")
R("At 8 PM the most-voted photos share the $100.", "At 8 PM the photos with the most stars share the $100.")
R("""const list = [['maya', 91, 50], ['james', 88, 30], ['sophie', 86, 20]].map(([h, v, z], i) => `<div class="tp-w"><i class="m${i + 1}">${i + 1}</i>${av(h)}<div><b>${esc(rvName(h))}</b><span>${v} votes</span></div>""",
  """const list = window.__srTop.map(([h, v, z, k], i) => `<div class="tp-w"><i class="m${i + 1}">${i + 1}</i><img src="${window.__srPic(k)}" alt="${k} photo"><div><b>${esc(rvName(h))}</b><span>${k} · ★ ${v}</span></div>""")
P = 'html:is(#slA,#slB,#slC,#slD,#slE,#slF,#slG,#slH,#slI,#slJ,#slK,#slL,#slM,#slN,#slO,html) body:is(#slP,#slQ,#slR,#slS,#slT,#slU,#slV,#slW,#slX,#slY,#slZ,#sl1,#sl2,body) #sheet .frp.sf.fc.rwd'
J = lambda L: ''.join(P + a + '{' + b + '}' for a, b in L)
css = J([('.fc-v .sf-cat', 'display:none!important'),
 (' .fc-tp .srl-p', 'flex:none;width:46px;height:46px;border-radius:11px;object-fit:cover;box-shadow:0 0 0 2px #fff,0 0 0 3.5px #E8B640'),
 (' .fc-tp .frp-you', 'width:46px!important;height:46px!important;border-radius:11px!important'),
 (' .fc-tp .frp-lr', 'min-height:62px!important'),
 (' .fc-tp .frp-lr b', 'min-width:0;font-size:17px;line-height:1.15'), (' .fc-tp .frp-lr b small', 'display:block;margin-top:3px;font:700 14.500px/1.1 "Nunito Sans",sans-serif;color:#4A5670'),
 (' .fc-tp .frp-lr .srl-s', 'padding:6px 9px;border-radius:99px;background:linear-gradient(#FFE27A,#F5B92E);color:#3A2600;font:900 15px/1 "Nunito Sans",sans-serif!important;white-space:nowrap')])
css += '@media(max-width:380px){' + J([(' .fc-tp .frp-lr', 'gap:7px!important'), (' .fc-tp .frp-lr em', 'width:25px!important;height:25px!important'), (' .fc-tp .srl-p', 'width:38px;height:38px'), (' .fc-tp .frp-you', 'width:38px!important;height:38px!important'), (' .fc-tp .frp-lr b', 'font-size:15.500px'), (' .fc-tp .frp-lr .srl-s', 'padding:5px 7px;font-size:13.500px!important'), (' .fc-tp .frp-lr u', 'min-width:34px;font-size:17px')]) + '}'
css += '@media(max-height:750px){' + J([(' .fc-tp .frp-lr', 'min-height:46px!important;padding-top:2px!important;padding-bottom:2px!important'), ('.fc-v .sf-rules li', 'font-size:15.500px!important;padding-top:6px!important;padding-bottom:6px!important;line-height:1.2!important'), ('.fc-v .fc-side .sf-h', 'margin:0 0 4px!important'), ('.fc-v .fc-side .frp-eb', 'margin-top:8px!important'), ('.fc-v .fc-side .fc-nt', 'margin:6px 0 0!important')]) + '}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* starroll css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('starroll ok')
