"""Sign-up card after the five free votes, from the user's picture (Dec 25, 23:30: "You earned 75 coins!"). Runs last, after photogate.py.
usage: python3 signart.py in.html out.html
- Two pet photos and a coin stack stand behind the ribbon, "5 votes complete!", "Sign up for free to keep your coins.", "Keep voting as a guest". The number is the player's real balance (5 votes at 5 coins, plus the 50 coin gift).
- Art cut from the picture: assets/signup_pets.webp and signup_coin.webp. Only this card changes; "Enter Milo for free" keeps its look."""
import sys, os, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* signart */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
AS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
B = lambda f: 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(AS, f + '.webp'), 'rb').read()).decode()
R("V ? `Keep your ${C} coins` :", "V ? `You earned ${C} coins!` :")
R("""${V ? `<div class="sr-g"><span aria-hidden="true">🎁</span><b>${COIN}+${C}</b></div>` : ''}<p class="say">""", """${V ? `<div class="sga" aria-hidden="true"><i class="gl"></i><img class="pt" src="%s" alt=""><i class="sp a"></i><i class="sp b"></i><img class="cn" src="%s" alt=""></div><h2 class="sgv"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#1741D6"/><path d="M6.800 12.400l3.500 3.500 6.900-7.300" fill="none" stroke="#fff" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"/></svg>5 votes complete!</h2>` : ''}<p class="say">""" % (B('signup_pets'), B('signup_coin')))
R("""'You earned them with 5 votes. Create a free account to keep them.<b class="wlr-nx">Next: match the crowd to win 10</b>'""", "/* signart */ 'Sign up for free to keep your coins.'")
R('id="fvLater">Keep voting without signing up</button>', 'id="fvLater">${V ? \'Keep voting as a guest\' : \'Keep voting without signing up\'}</button>')
P = 'html:is(#sgA,#sgB,#sgC,#sgD,#sgE,#sgF,#sgG,#sgH,html) body:is(#sgI,#sgJ,#sgK,#sgL,#sgM,#sgN,#sgO,#sgP,body)'
C = """
@ #fv .lvn.sn.srv{margin-top:calc(var(--u)*262)!important;padding:calc(var(--u)*262) calc(var(--u)*49) calc(var(--u)*46)!important;background:linear-gradient(#FFF6E6,#FFF4E2)!important}
@ #fv .lvn.srv .rb{top:calc(var(--u)*30)!important;z-index:4}
@ #fv .lvn.srv .x{top:calc(var(--u)*-172)!important;right:calc(var(--u)*14)!important}
@ #fv .sga{position:absolute;left:calc(var(--u)*80);top:calc(var(--u)*-251);width:calc(var(--u)*750);height:calc(var(--u)*330);pointer-events:none}
@ #fv .sga .pt{position:absolute;left:0;top:calc(var(--u)*4);width:100%;z-index:2;display:block;max-width:none;animation:sgUp .5s .05s cubic-bezier(.3,1.5,.5,1) backwards}
@ #fv .sga .cn{position:absolute;z-index:6;left:calc(var(--u)*265);top:calc(var(--u)*144.500);width:calc(var(--u)*168.500);display:block;max-width:none;animation:sgCn .6s .35s cubic-bezier(.3,1.6,.5,1) backwards}
@ #fv .sga .gl{position:absolute;left:calc(var(--u)*215);top:calc(var(--u)*-30);width:calc(var(--u)*330);height:calc(var(--u)*330);background:radial-gradient(closest-side,rgba(255,205,70,.75),rgba(255,190,40,0));z-index:1}
@ #fv .sga .sp{position:absolute;z-index:3;width:calc(var(--u)*42);height:calc(var(--u)*58);left:calc(var(--u)*365);top:calc(var(--u)*52);background:#FFF9DC;clip-path:polygon(50% 0,58% 42%,100% 50%,58% 58%,50% 100%,42% 58%,0 50%,42% 42%);animation:sgTw 1.8s ease-in-out infinite}
@ #fv .sga .sp.b{left:calc(var(--u)*408);top:calc(var(--u)*92);width:calc(var(--u)*34);height:calc(var(--u)*46);animation-delay:.7s}
@ #fv .sgv{display:flex;align-items:center;justify-content:center;gap:calc(var(--u)*20);margin:0 calc(var(--u)*-20) calc(var(--u)*22);font:900 calc(var(--u)*61)/1.1 Fraunces,Georgia,serif;font-variation-settings:'opsz' 9;color:#1741D6;white-space:nowrap}
@ #fv .sgv svg{width:calc(var(--u)*76);height:calc(var(--u)*76);flex:none}
@ #fv .lvn.srv .say{margin:0 calc(var(--u)*-30) calc(var(--u)*46)!important;width:auto!important;padding:0!important;font-size:calc(var(--u)*43)!important;white-space:nowrap}
@ #fv .lvn.srv .fv-18{margin-bottom:calc(var(--u)*40)!important;font-size:calc(var(--u)*47)!important;gap:calc(var(--u)*28)!important}
@ #fv .lvn.srv .fv-18 input{width:calc(var(--u)*64)!important;height:calc(var(--u)*64)!important;border-radius:calc(var(--u)*12)!important;border-width:calc(var(--u)*4)!important}
@ #fv .lvn.srv .fv-sso{height:calc(var(--u)*117)!important;margin-bottom:calc(var(--u)*22)!important;font-size:calc(var(--u)*44)!important}
@ #fv .lvn.srv .fv-sso svg{width:calc(var(--u)*62)!important;height:calc(var(--u)*62)!important}
@ #fv .lvn.srv .lk{margin:calc(var(--u)*38) auto calc(var(--u)*34)!important;font-size:calc(var(--u)*46)!important}
@ #fv .lvn.srv .pv{margin:0 calc(var(--u)*8)!important;padding:calc(var(--u)*20) calc(var(--u)*40) 0!important;border-top:calc(var(--u)*2) solid #E8CFA6!important;font-size:calc(var(--u)*29)!important;line-height:1.25!important;text-wrap:balance}
%k sgUp{from{transform:translateY(40%);opacity:0}}
%k sgCn{from{transform:translateY(-60%) rotate(-50deg) scale(.5);opacity:0}}
%k sgTw{50%{transform:scale(.55) rotate(18deg);opacity:.5}}
%m (prefers-reduced-motion:reduce){ @ #fv .sga *{animation:none!important} }
""".replace('@ ', P + ' ').replace('%k', '@keyframes').replace('%m', '@media')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* signart css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('signart ok')
