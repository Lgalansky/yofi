"""Cards page: bigger cards, no names, no coin column (Dec 26, 21:43, user: "The cards don't need names and should be bigger. The coins are taking too much space not sure we need them now with weapons"). Runs last, after duellive.py.
usage: python3 bigcards.py in.html out.html
- Three wide columns. The +50 for each row of three is gone (page, payout and wording); nine cards still pay 500 coins.
- Pack reveals drop the names too. Trades keep them, because the offer is in words.
- The Duel cards row uses Larry's card art, larger."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* bigcards */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("REWARD = 500, ROW = 50,", "REWARD = 500, ROW = 0, /* bigcards */")
i = s.index(" + (i % 3 === 2 ? `<span class=\"al-rp "); j = s.index("</span>` : '')).join('')}</div></div>", i); s = s[:i] + ").join('')}</div></div>" + s[j + len("</span>` : '')).join('')}</div></div>"):]
R("<div class=\"al-grid rw\">", "<div class=\"al-grid bgc\">")
R("Each row of three pays ${ROW} coins, all nine pay ${REWARD}.", "Collect all nine for ${REWARD} coins.")
R("a.rows[r] = 1; n += ROW;", "a.rows[r] = 1; n += 0;")
css = r'''
@ .al-grid.bgc{display:grid!important;grid-template-columns:repeat(3,1fr)!important;gap:9px!important}
@ .al-grid.bgc .al-c{aspect-ratio:1/.87!important;padding:5px!important;justify-content:center!important;border-radius:16px!important} @ .al-grid.bgc .al-c>b{display:none!important} @ .al-grid.bgc .al-c svg{width:46%!important;margin:auto!important}
@ .al-grid.bgc .al-c.got img{width:100%!important;height:100%!important;flex:1 1 auto;border-radius:12px!important;object-fit:cover}
@ .al-book:has(.bgc){padding:11px 12px 13px!important} @ .al-book:has(.bgc) .al-top{margin-bottom:9px!important}
@ #alp .al-two:not(.tr) .al-card:not(.dcp)>b{display:none!important} @ #alp .al-two:not(.tr) .al-card:not(.dcp){padding:5px!important} @ #alp .al-two:not(.tr) .al-card:not(.dcp)>img{aspect-ratio:1/1.26!important;height:auto!important}
@ .dcr{display:grid;grid-template-columns:auto;padding:13px 12px 10px!important;margin-bottom:12px!important} @ .dcr .dch{display:none!important} @ .al-wkr{margin-bottom:9px!important} @ .dcr .dcc.im{width:62px!important;height:80px!important} @ .dcr .dct{gap:16px!important} @ .dcr .dct>small{font-size:15px!important} @ .dcr .dcw>u{right:-11px;top:-7px}
'''
P = 'html:is(#bcA,#bcB,#bcC,#bcD,#bcI,#bcJ,html) body:is(#bcE,#bcF,#bcG,#bcH,#bcK,#bcL,body) '
css = css.replace('@ #', P + '#').replace('@ .', P + '.')
i = s.rfind('</body>'); s = s[:i] + '<style>/* bigcards css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('bigcards ok')
