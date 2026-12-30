"""A real guard dog, everywhere (Dec 30, 22:43 "Guard dog image needs improvement", 22:52 "Ok use that throughout", Larry). Runs last, after rollicon.py.
usage: python3 newguard.py in.html out.html
- The corgi is replaced by one German shepherd on a gold and blue shield (Canva art, art/guard-src.png; cut out by art/guard-make.py): on the reels, the Guard side of Grabs, "You got a Guard Dog!" (art/guard-reel.webp), "Grab blocked!" where he holds your photo (guard-body, guard-front), and "Shield won!" where he stamps onto the photo (guard-shield).
- The Shield mission has its own tile in the duel style (art/shield-tile.jpg) on the Vote bar, the reveal and the journey.
- Also: the plain "While you were away" pop no longer has two "Back to voting" buttons, and says "from your photos".
- The small blue paw badge on protected photos stays: it is a mark, not a picture of the dog."""
import sys, base64, os
s = open(sys.argv[1], encoding='utf8').read()
if '/* newguard */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
HERE = os.path.dirname(os.path.abspath(__file__)); B = lambda f: base64.b64encode(open(os.path.join(HERE, f), 'rb').read()).decode()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R(B('home-assets/reeltiles/shield.webp'), B('art/guard-reel.webp'), 2)
R(B('assets/away_dog_body.webp'), B('art/guard-body.webp')); R(B('assets/away_dog_front.webp'), B('art/guard-front.webp'))
R("    const DS = {\n", f"    /* newguard */ const SHT = 'data:image/jpeg;base64,{B('art/shield-tile.jpg')}';\n    const DS = {{\n")
R("gift: 1, img: () => RA().shield, rw: 'Yours'", "gift: 1, img: () => SHT, rw: 'Yours'")
R("""<i class="shx-big shb-b">${SH('b')}<i class="shx-gl"></i></i>`);       const co""".replace('       const', '\n      const') if """<i class="shx-gl"></i></i>`);\n      const co""" in s else """<i class="shx-big shb-b">${SH('b')}<i class="shx-gl"></i></i>`);""", """<i class="shx-big shb-b gdx"><img src="data:image/webp;base64,%s" alt=""></i>`);""" % B('art/guard-shield.webp') + ("\n      const co" if """<i class="shx-gl"></i></i>`);\n      const co""" in s else ''))
# the test button "guard dog blocks a grab" works again (since dailyrival.py it opened the plain pop); that plain pop has one way out, not two the same
R("x.heldBy = null; }); stealAway(); awayPop(); return S.awayNews && S.awayNews.st;", "x.heldBy = null; }); stealAway(1); awayPop(); return S.awayNews && S.awayNews.st;")
R("onCta: () => { if (st) stealSheet({ back: st.pid }); }, later: 'Back to voting' }); }", "onCta: () => { if (st) stealSheet({ back: st.pid }); }, later: st ? 'Back to voting' : undefined }); }")
R("earned by your cards · added to your wallet` : ''}", "from your photos` : ''}")
P = 'html:is(#ngA,#ngB,#ngC,#ngD,#ngE,html) body:is(#ngF,#ngG,#ngH,#ngI,#ngJ,body) '
css = P + '#coach .shx-big.gdx{width:104px!important;height:122px!important;top:-26px!important;right:-34px!important}' + P + '#coach .shx-big.gdx img{display:block!important;width:100%!important;height:100%!important;max-width:none!important;border:0!important;border-radius:0!important;box-shadow:none!important;background:none!important;object-fit:contain!important;margin:0!important;transform:none!important}' + P + '.cbk-use{border-top:0!important;padding-top:0!important;margin-top:8px!important;font-size:14px!important}' + P + '.cbk-use svg{display:none!important}@media(max-width:380px){' + P + '.cbk-use{font-size:13px!important}}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* newguard css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('newguard ok')
