"""A real shield on "Grab blocked!" (Dec 25, 22:44, user: "Grab blocked needs a shield too"). Runs last, after comebackart.py.
usage: python3 awayshield.py in.html out.html
- A big shield (cut from the user's picture, assets/away_shield.webp) stamps onto the photo with a flash as the guard dog lands.
- A blue "Guard Dog used" pill sits where the grab panel has its countdown: a blocked grab uses up that photo's shield, which wasn't said anywhere."""
import sys, os, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* awayshield */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'away_shield.webp')
R("/* comebackart */ RB = ", "/* awayshield */ SHD = 'data:image/webp;base64,%s', /* comebackart */ RB = " % base64.b64encode(open(f, 'rb').read()).decode())
R("""<img class="cbk-ft" src="${g ? RF : DF}" alt=""></div></div>""", """<img class="cbk-ft" src="${g ? RF : DF}" alt="">${bk ? `<span class="cbk-shd"><img src="${SHD}" alt=""></span>` : ''}</div></div>""")
R("""safe from ${esc(rvName(bk.h))}.</small>`; fitT(); };""", """safe from ${esc(rvName(bk.h))}.</small><span class="cbk-pill shu">Guard Dog used</span>`; fitT(); };""")
P = 'html:is(#ckA,#ckB,#ckC,#ckD,#ckE,#ckF,#ckG,html) body:is(#ckH,#ckI,#ckJ,#ckK,#ckL,#ckM,#ckN,body)'
C = """
@ #dp.cbk .cbk-shd{position:absolute;left:138px;top:102px;width:62px;height:69px;opacity:0}
@ #dp.cbk .cbk-shd img{width:100%;height:100%;display:block;filter:drop-shadow(0 3px 5px rgba(10,30,90,.45))}
@ #dp.cbk .cbk-shd::before{content:"";position:absolute;inset:-14px;border-radius:50%;background:radial-gradient(#fff,rgba(255,255,255,0) 68%);opacity:0}
@ #dp.cbk .saved .cbk-shd{opacity:1;animation:asStp .42s .12s cubic-bezier(.3,1.5,.5,1) backwards}
@ #dp.cbk .saved .cbk-shd::before{animation:asFl .6s .3s ease-out}
@ #dp.cbk .b .cbk-say{left:200px;right:6px}
@ #dp.cbk .b .cbk-big{font-size:32px}
@ #dp.cbk .b .cbk-say small{margin-top:4px;line-height:1.25}
@ #dp.cbk .cbk-pill.shu{width:150px;height:34px;white-space:nowrap;background:linear-gradient(#2F6BE8,#1746B8);font:900 17px/1 "Nunito Sans",sans-serif;color:#fff;gap:6px}
%k asStp{from{transform:scale(3) rotate(18deg);opacity:0}}
%k asFl{0%{opacity:.95;transform:scale(.5)}100%{opacity:0;transform:scale(1.7)}}
""".replace('@ ', P + ' ').replace('%k', '@keyframes')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* awayshield css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('awayshield ok')
