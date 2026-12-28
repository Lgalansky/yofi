"""One Improve screen everywhere (Dec 28, 13:38, Larry: "He pop up improve click takes you to old improve screen with smaller photo"). Runs last, after nobigwords.py.
usage: python3 improveone.py in.html out.html
- Improve from any pop, mission, lost duel, Photo Bank or the Gallery now uses the same full-height card and big photo as the new-photo step: top bar and bottom menu step aside while it is open, and come back when it closes.
- The photo sizes itself (photofit) to the room this gives, so there is no second size to keep in step."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* improveone css */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
A = 'html:is(#ioA,#ioB,#ioC,#ioD,#ioE,#ioF,#ioG,#ioH,#ioI,#ioJ,html) body:is(#ioK,#ioL,#ioM,#ioN,#ioO,#ioP,#ioQ,#ioR,#ioS,#ioT,body) '
SH = A + '#shell#shell#shell#shell:has(>#panes[data-at="studio"] #studio .im3.sti:not(.im3r))'
css = f'''{SH}>:not(#panes){{display:none!important}}
{SH} #studio#studio{{background:linear-gradient(#7F95B5,#6E87AB)!important;padding:0!important;overflow-y:auto!important}}
{SH} #studio#studio::before,{SH} #studio#studio::after{{display:none!important}}
{SH} #studio#studio .im3.sti{{margin:56px 14px 16px!important;padding:8px 10px 14px!important;border:0!important;border-radius:30px!important;box-shadow:0 0 0 3px #fff,0 8px 0 -2px rgba(255,255,255,.55),0 18px 30px rgba(20,35,80,.35)!important}}
{SH} #studio#studio .im3.sti .im3-foot{{padding-bottom:0!important;margin-bottom:0!important;min-height:0!important;height:auto!important}}
{SH} #studio#studio .im3.sti .im3-bk{{top:-6px!important;right:-4px!important;width:40px!important;height:40px!important}} {SH} #studio#studio .im3.sti .im3-bk::after{{line-height:40px;width:40px;font-size:17px}}
'''
R("if(nr.height<20||nr.top<400)return;", "if(st.closest('#studio')&&nr.height<20)nr={top:innerHeight-28,height:80};/* the menu is hidden */if(nr.height<20||nr.top<400)return;")
R("im.naturalWidth)return;var nr=n.getBoundingClientRect()", "im.naturalWidth)return;var nr=n.getBoundingClientRect()")
i = s.rfind('</body>'); s = s[:i] + '<style>/* improveone css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('improveone ok')
