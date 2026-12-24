"""Original raid screen with the new Photo Raid logo (Dec 25, 08:54, user: "Keep the original but use the new photo raid logo with 3 elements"). Runs last, after raidreels.py.
usage: python3 raidlogo.py in.html out.html
When three raccoons land, the Rivals screen opens with the tilted "Photo Raid!" sign over three raccoons in the gold frame, in place of the "Your rivals" title. Opened from the Gallery it keeps its normal title."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* raidlogo */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
R("`<h2 class=\"rv-h top\">Your rivals</h2><p class=\"rv-sub\">", "`${RV.win ? `<div class=\"rlg\" role=\"heading\" aria-level=\"2\" aria-label=\"Photo Raid!\"><b>Photo Raid!</b><span>${`<i><img src=\"${(window.__reelArt || {}).steal || ''}\" alt=\"\"></i>`.repeat(3)}</span></div>` : '<h2 class=\"rv-h top\">Your rivals</h2>'}<p class=\"rv-sub\">")
R("VF_BUSY = 0; window.__rvOpen('rivals'); setTimeout(() => { try { toast('Bonus raid! Pick a rival to raid'); } catch (e) {} }, 400); };", "VF_BUSY = 0; RV.win = 1; /* raidlogo */ window.__rvOpen('rivals'); };")
R("if (at !== 'studio' && RV.tab !== 'week') { RV.tab = 'week';", "if (at !== 'studio') RV.win = 0; if (at !== 'studio' && RV.tab !== 'week') { RV.tab = 'week';")
P = 'html:is(#lgA,#lgB,#lgC,#lgD,html) body:is(#lgE,#lgF,#lgG,#lgH,body)'
C = """
@ .rlg{display:flex;flex-direction:column;align-items:center;margin:10px auto 8px;animation:lgPop .45s cubic-bezier(.3,1.6,.5,1)}
@ .rlg>b{position:relative;z-index:1;font:900 28px/1 Fraunces,serif;font-variation-settings:'opsz' 9;color:#fff;background:linear-gradient(#1B3FD0,#0A249E);border:4px solid #FFD02B;border-radius:99px;padding:9px 23px 11px;transform:rotate(-3deg);box-shadow:0 0 0 1.500px #B87408,0 5px 12px rgba(20,30,70,.4);text-shadow:0 2px 2px rgba(0,0,30,.5);white-space:nowrap}
@ .rlg>span{display:flex;gap:4px;padding:6px;margin-top:-4px;border-radius:22px;background:linear-gradient(#FFE04A,#F5B60D 55%,#D98C05);box-shadow:inset 0 2px 1px rgba(255,255,255,.75),0 4px 0 #A8690A,0 10px 18px rgba(20,30,70,.3)}
@ .rlg i{display:block;width:76px;height:75px;border-radius:16px;overflow:hidden;box-shadow:0 0 0 1.500px #C27C0C} @ .rlg img{width:100%;height:100%;object-fit:cover;display:block}
@media (max-height:780px){ @ .rlg i{width:62px;height:61px} @ .rlg>b{font-size:24px;padding:7px 19px 9px} }
@media (prefers-reduced-motion:reduce){ @ .rlg{animation:none} }
@keyframes lgPop{from{transform:scale(.5)}}
""".replace('@media', '%m').replace('@keyframes', '%k').replace('@ ', P + ' ').replace('%m', '@media').replace('%k', '@keyframes')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* raidlogo css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('raidlogo ok')
