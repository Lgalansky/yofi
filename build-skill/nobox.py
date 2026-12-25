"""No box behind anything that lands on the reels (Dec 26, 00:06, user: "Yea. It's fantastic", on the floating New photo pop and rolling it out to the rest). Runs last, after newphoto.py.
usage: python3 nobox.py in.html out.html
- Game pops (Unlocked!), "Get Milo to 70", finished places and earned card packs: the tile keeps its white frame and glow from the reels, with the ribbon, words and button floating on the dimmed Vote screen. The cream box stays for ordinary messages."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* nobox */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("const b = document.querySelector('#coach .crbox'); b.classList.add('mr-pop');", "/* nobox */ const b = document.querySelector('#coach .crbox'); b.classList.add('mr-pop');")
R("return pop(`<p class=\"al-k\">${TITLE.toUpperCase()}</p><h3>You earned a pack!</h3>", "setTimeout(() => { const e = document.getElementById('alp'); if (e) e.classList.add('nbx'); }, 0); return pop(`<p class=\"al-k\">${TITLE.toUpperCase()}</p><h3>You earned a pack!</h3>")
GL = '0 0 26px 12px rgba(255,226,122,.95),0 0 80px 36px rgba(255,214,74,.45)'
css = r'''
@ #coach.on:has(.crbox.mr-pop){background:rgba(8,16,48,.92)!important}
@ #coach .crbox.mr-pop{background:none!important;border-color:transparent!important;box-shadow:none!important}
@ #coach .crbox.mr-pop::before,@ #coach .crbox.mr-pop::after{display:none!important}
@ #coach .crbox.mr-pop .cr-photo{transform:none!important;margin-top:26px!important}
@ #coach .crbox.mr-pop .cr-photo img.mr-big{border:7px solid #fff!important;border-radius:30px!important;box-shadow:GL!important;box-sizing:border-box!important;animation:nbP 1.6s ease-in-out infinite}
@ #coach .crbox.mr-pop>p{background:none!important;border:0!important;box-shadow:none!important;padding:6px 6px 2px!important;margin-top:18px!important;color:#fff!important;font-size:18px!important;line-height:1.3!important;text-wrap:balance}
@ #coach .crbox.mr-pop>p .mr-un{color:#fff!important;font-size:32px!important;margin-bottom:6px!important;text-shadow:0 3px 0 rgba(5,12,45,.6)}
@ #coach .crbox.mr-pop.mr-fin>p .mr-un{font-size:27px!important;white-space:nowrap}
@ #coach .crbox.mr-pop.mr-fin .cr-photo{margin-top:14px!important}
@ #coach .crbox.mr-pop>p .mr-un *{color:#FFD84A!important}
@ #coach .crbox.mr-pop>.bt-no,@ #coach .crbox.mr-pop>.bt-no *{color:#fff!important;-webkit-text-fill-color:#fff!important}
@ #alp.nbx .al-t{text-wrap:balance}
@ #alp.nbx{background:rgba(8,16,48,.92)!important}
@ #alp.nbx .al-pop{background:none!important;box-shadow:none!important}
@ #alp.nbx .al-t{color:#fff!important;font-size:18px!important}
@ #alp.nbx .al-pg b{color:#fff!important}
@ #alp.nbx .al-lk{color:#fff!important}
@ #alp.nbx .al-seal svg{filter:drop-shadow(0 0 14px rgba(255,226,122,.95)) drop-shadow(0 0 34px rgba(255,214,74,.7))!important}
%k nbP{50%{transform:scale(1.04)}}
%m (prefers-reduced-motion:reduce){ @ #coach .crbox.mr-pop .cr-photo img.mr-big{animation:none!important} }
'''.replace('GL', GL)
P = 'html:is(#nbA,#nbB,#nbC,#nbD,#nbI,#nbJ,html) body:is(#nbE,#nbF,#nbG,#nbH,#nbK,#nbL,body) '
css = css.replace('%k', '@keyframes').replace('%m', '@media').replace('@ #', P + '#')
i = s.rfind('</body>'); s = s[:i] + '<style>/* nobox css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nobox ok')
