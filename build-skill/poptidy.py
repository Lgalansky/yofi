# Skill preview (Dec 24, user: "Pet day you covering the photos. Go through all pop and Improve"): a pass over every pop-up.
#  Ribbon titles stop short of the X; four old-style pops (Photo Bank, card packs, profile photo, album) get the ribbon and glossy buttons;
#  "Maya grabbed your photo!" loses its repeated lines; clearer, shorter words; wrong facts fixed ("Get it to 70" on an 82 photo, "Vote 50 times"
#  on day one, missing space after "the grab."); a duel with one entry price centres it.
# Usage: python3 build-skill/poptidy.py in.html out.html   (preview: after prizehead.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* poptidy */' in s: sys.exit('poptidy already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)

# long titles stay clear of the X
c = s.count('Math.round(34 * 13 / Math.max(13, n))'); assert c >= 9, c
s = s.replace('Math.round(34 * 13 / Math.max(13, n))', 'Math.round(34 * 11.3 / Math.max(11.3, n))')

# words
R("comes home now, not in ${rhLeft(p)}.<br><b>${esc(who)}</b> keeps ${BB_CUT} 🪙 of it.`", "comes home now instead of in ${rhLeft(p)}.<br><b>${esc(who)}</b> gets ${BB_CUT} of the coins.`")
R('''<p>${pn} returns automatically.</p></div>
          ${hp ? `<p class="rh-cw">Can’t wait? Buy ${pn} back now.<br><b>${esc(who)}</b> keeps ${BB_CUT} 🪙 of it.</p>` : ''}`);''', '''</div>`);''')
R('''b.classList.add('bb-gold'); b.insertAdjacentHTML('afterend', '<p class="rh-fine">Instant · <i class="rh-shi"></i>photos at 80+ can’t be raided</p>'); }''', '''b.classList.add('bb-gold'); }''')
R("every coin your photos earn is doubled: each time a voter picks one, and while your jar fills.<br><br><b>", "your photos earn double.<br><b>")
R("It’s at <b>${p.s.total}</b>. Get it to <b>${CFG.QUALIFY}</b> for Gold: <b>${window.__perVote ? window.__perVote(CFG.QUALIFY) : 10} coins</b> per vote.`, cta: 'Touch up now'", "${(() => { const L = [[70, 'Gold'], [80, 'Diamond'], [90, 'Elite']].find(x => x[0] > p.s.total); return L ? `Get it to <b>${L[0]}</b> for ${L[1]}: <b>${window.__perVote ? window.__perVote(L[0]) : 10} coins</b> every vote.` : 'Make your best photo even better.'; })()}`, cta: 'Improve'")
R("You earned enough coins to improve your photo. ${", "You have enough coins to improve ${p.nm ? `<b>${esc(p.nm)}</b>` : 'your photo'}. ${")
R("<p class=\"wp-lbl\">${esc(label)} · ${isCash ? 'added to your cash' : 'added to your coins'}</p>", "<p class=\"wp-lbl\">${isCash ? 'Added to your cash' : 'Added to your coins'}</p>")
R("Every day the top photos share <b>$100 cash</b>.<span class=\"frw-steps\">To enter today:<br>📸 &nbsp;Add a photo<br>🗳️ &nbsp;Vote 50 times</span>'", "The top photos share <b>$100 cash</b> every day.<span class=\"frw-steps\">📸 &nbsp;Add a photo<br>🗳️ &nbsp;Vote ' + (window.__frN ? window.__frN() : 50) + ' times</span>'")
R("A shield blocks one raid on a photo while you’re away, then breaks.", "Each guard dog stops one grab while you’re away.")
R("title: `${name} is locked`", "title: `${name} locked`")
R("The jar keeps filling for up to 3 hours.`", "Collect now and the jar starts again.`")

R("</b>. Your shield stopped the raid.${coins ? `<span class=\"shx-c\">Your", "</b>. Your shield stopped it.${coins ? ` <span class=\"shx-c\" style=\"display:block;margin-top:6px\">Your")
R("cta: st.h ? `Raid ${r} back` : 'Back to voting', onCta: () => { if (!st.h) return;", "cta: st.h ? `See ${r}’s photos` : 'Back to voting', onCta: () => { if (!st.h) return;")
R("score: '', title, text: `<b class=\"shx-pl\">", "score: '🐶', title, text: `<b class=\"shx-pl\">")
R('`<span class="dx-acc">${acc(lab(o.right))}</span>`', '/New judge/.test(acc(lab(o.right))) ? "" : `<span class="dx-acc">${acc(lab(o.right))}</span>`')
R('`<span class="dx-acc">${acc(lab(o.left))}</span>`', '/New judge/.test(acc(lab(o.left))) ? "" : `<span class="dx-acc">${acc(lab(o.left))}</span>`')
# one entry price: centred. Photo Bank and card pops wear the shared ribbon.
k = s.index('</head>')
Y = 'html:is(#phA,#phB,#phC,html) body:is(#phD,#phE,#phF,body) '
BL = "background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;color:#fff!important;text-shadow:0 2px 0 rgba(10,30,90,.4)!important;box-shadow:inset 0 0 0 2px #163A99,0 6px 0 #123080!important"
s = s[:k] + '''<style>/* poptidy */
''' + Y + '.dx.stg .dx-st:not(:has(button:nth-of-type(2))){display:flex!important;justify-content:center!important}' + Y + '''.dx.stg .dx-st:not(:has(button:nth-of-type(2)))>button{flex:0 0 46%!important}
''' + Y + '.jb-in2,' + Y + '''.al-pop{position:relative;overflow:visible!important;padding-top:58px!important;border:0!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;border-radius:30px!important;box-shadow:0 0 0 4px #F2B72E,0 0 0 5.5px #C98A12,0 18px 40px -12px rgba(0,0,0,.6)!important}
''' + Y + '.pt-rib{position:absolute;left:-14px;right:-14px;top:-46px;z-index:6;pointer-events:none}' + Y + '''.pt-rib svg{display:block;width:100%;height:auto;filter:drop-shadow(0 6px 6px rgba(10,20,60,.4))}
''' + Y + '.jb-pop,' + Y + '''#alp{background:rgba(11,20,48,.88)!important;backdrop-filter:none!important;-webkit-backdrop-filter:none!important}
''' + Y + '.pt-on>h2,' + Y + '.pt-on>h3,' + Y + '''.pt-on>.al-k{display:none!important}
''' + Y + '.pt-on .pt-go{position:relative;overflow:hidden;min-height:58px!important;border:0!important;border-radius:99px!important;font:900 23px/1 Fraunces,Georgia,serif!important;' + BL + '}' + Y + ".pt-on .pt-go::before{content:'';position:absolute;left:18px;right:18px;top:6px;height:10px;border-radius:99px;background:rgba(255,255,255,.38)}" + Y + '''.pt-on .pt-go.gold{background:linear-gradient(#FFE27A,#F8B62C)!important;color:#1A2A5A!important;text-shadow:none!important;box-shadow:inset 0 0 0 2px #D99A12,0 6px 0 #B9770C!important}
''' + Y + '#coach .crbox.pic #picGo{position:relative;overflow:hidden;min-height:60px!important;border:0!important;border-radius:99px!important;font:900 23px/1 Fraunces,Georgia,serif!important;' + BL + '}' + Y + "#coach .crbox.pic #picGo::before{content:'';position:absolute;left:18px;right:18px;top:6px;height:10px;border-radius:99px;background:rgba(255,255,255,.38)}" + Y + '#coach .crbox.pic .pic-av{overflow:visible!important}' + Y + '''#coach .crbox.pic #picNo{color:#1D4DC4!important;font-weight:900!important}
''' + Y + '#jcsGo.pj-go{min-height:60px!important;height:60px!important;padding-top:4px!important;line-height:1!important}' + Y + '''#coach .frw-steps{display:block;margin-top:8px;text-align:center}
''' + Y + '.dx.stg button:has(>.dx-wa),' + Y + '.dx.stg a:has(>.dx-wa){font-size:19px!important;white-space:nowrap!important;padding-left:8px!important;padding-right:8px!important}' + Y + '#dp.art .wk-a{height:96px!important;width:94px!important}' + Y + '#dp.art .wk-a.l{object-position:78% 100%!important;-webkit-mask-image:linear-gradient(90deg,#000 78%,transparent);mask-image:linear-gradient(90deg,#000 78%,transparent)}' + Y + '#dp.art .wk-a.r{-webkit-mask-image:linear-gradient(270deg,#000 78%,transparent);mask-image:linear-gradient(270deg,#000 78%,transparent)}' + Y + '''#dp.art .dpc-band b{font-size:60px!important;margin-top:19px!important}
</style>
<script>/* poptidy: the ribbon on Photo Bank and card pops */
setInterval(() => { try { document.querySelectorAll('.jb-pop .jb-in2:not(.pt-on), #alp .al-pop:not(.pt-on)').forEach(b => { const jar = b.classList.contains('jb-in2'), h = b.querySelector(':scope > h2, :scope > h3'); if (!h || !window.__dstRib) return;
  const amt = jar && (h.textContent.match(/[\\d,]+/) || b.querySelector('.jb-go').textContent.match(/[\\d,]+/)); const t = jar ? (amt ? `+${amt[0]} coins!` : 'Photo Bank') : h.textContent.trim(); if (t.length > 24) return;
  const r = document.createElement('div'); r.className = 'pt-rib'; r.innerHTML = window.__dstRib(t).replace(/id="(\\w+)"/g, 'id="$1Pt"').replace(/#(\\w+)\\)/g, '#$1Pt)').replace(/href="#(\\w+)"/g, 'href="#$1Pt"'); b.prepend(r); b.classList.add('pt-on');
  const go = b.querySelector('.jb-go') || [...b.querySelectorAll(':scope > button')][0]; if (go) { go.classList.add('pt-go'); if (/^Collect/.test(go.textContent)) go.classList.add('gold'); } }); } catch (e) {} }, 60);
</script>
''' + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('poptidy ok, ribbons', c)
