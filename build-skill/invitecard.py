"""The friend invite page on the shared duel card (Dec 31, 17:15, Larry approved the mock-up: "Good"). Runs after duelsame.py.
usage: python3 invitecard.py in.html out.html
- What the friend will see (photo, score, "Can you beat my photo?", entry and prize), 50 free coins for new players, "Send on WhatsApp", "Copy link instead". Fits one screen.
- The WhatsApp message preview is gone from the page; the message now reads "Can you beat my photo?" (it said "my Best  photo"), and says coins in words."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* invitecard */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
i = s.index('  openSheet(`<div class="inv inv2"><button class="i2-x"'); e = "<b>Copy invite link</b></button></div>`, { full: true, cover: true });"; j = s.index(e, i) + len(e); assert j - i < 4500, j - i
s = s[:i] + r"""  const D = window.__D2, nm = String(me).charAt(0).toUpperCase() + String(me).slice(1), W2 = cash ? money(prize).replace(/\.00$/, '') : prize;
  openSheet(D.card('k-inv', 'Challenge a Friend', `<p class="du2-l">Your friend will see this:</p>
    <div class="iv-c">${p ? `<div class="iv-p"><img src="${p.src}" alt=""><em class="du2-sc">${p.s.total}</em></div>` : ''}<p class="iv-w"><b>${esc(nm)}</b> challenges you</p><h3 class="iv-h">Can you beat my photo?</h3><div class="iv-n"><span><small>Entry each</small><b>${cash ? '$' + stake.amt : stake.amt + D.coin}</b></span><span><small>Winner gets</small><b class="w">${cash ? W2 : W2 + D.coin}</b></span></div></div>
    <div class="du2-sf jp"><b>🎁</b><p>New to Yofi?<br>They get 50 coins free.</p></div>
    <a class="du2-go ${cash ? 'green' : 'gold'}" id="invWa" href="${p ? wa : '#'}" target="_blank" rel="noopener">${D.wa}Send on WhatsApp</a>
    <button type="button" class="du2-k" id="invCopy" ${p ? '' : 'disabled'}>Copy link instead</button>`), { full: true, cover: true });
  document.querySelector('#sheetBody .du2-x').onclick = () => closeSheet();""" + s[j:]
a = "const msg = `${em} Can you beat my ${tn} photo?"; assert s.count(a) == 1; k = s.index(a); m = s.index("\\n${link}`;", k); g = s[k:m]
g = g.replace("my ${tn} photo?", "my ${String(tn).replace(/^Best\\b/, '').trim().toLowerCase()} photo?").replace("free", "free", 1).replace("50 🟡 free", "50 free coins")
s = s[:k] + g.replace("const msg = ", "const msg = (") + "\\n${link}`).replace(/ {2,}/g, ' ');" + s[m + len("\\n${link}`;"):]
a = "pz = cash ? money(prize) : `${prize} 🟡`; const msg"; assert s.count(a) == 1; s = s.replace(a, "pz = cash ? money(prize) : `${prize} coins`; const msg")
P = 'html:is(#d2A,#d2B,#d2C,html) body:is(#d2D,#d2E,#d2F,body) #sheet#sheet .du2.du2 '; F = 'font-family:Fraunces,Georgia,serif!important;font-variation-settings:"opsz" 20;font-weight:900!important;'
r = [('.iv-c', 'margin:12px 4px 0;padding:9px 9px 15px;border-radius:20px;background:#fff;box-shadow:0 1px 2px rgba(70,45,5,.18),0 9px 15px -4px rgba(70,45,5,.36)'), ('.iv-p', 'position:relative;height:178px;border-radius:14px;overflow:hidden'), ('.iv-p img', 'display:block;width:100%;height:100%;object-fit:cover'),
 ('.iv-w', 'margin:12px 0 0;font:800 17px/1.2 "Nunito Sans",sans-serif;color:#061750'), ('.iv-w b', 'font-weight:900;color:#1440DC'), ('.iv-h', F + 'margin:4px 0 0;font-size:min(25.500px,6.500vw);white-space:nowrap;line-height:1.1;letter-spacing:-.7px;color:#061750'), ('.iv-n', 'display:flex;gap:10px;margin:12px 4px 0'), ('.iv-n span', 'flex:1;padding:8px 4px;border-radius:14px;background:#EAF1FF;box-shadow:inset 0 0 0 1.500px #C6DAFB'), ('.iv-n small', 'display:block;font:800 14.500px/1.2 "Nunito Sans",sans-serif;color:#061750'), ('.iv-n b', F + 'display:block;font-size:26px;line-height:1.15;color:#061750;font-variant-numeric:lining-nums'), ('.iv-n b.w', 'color:#0F3FE0'), ('.iv-n .du2-ci', 'position:static;display:inline-block;width:23px;height:23px;margin:0 0 -3px 5px'),
 ('a.du2-go', 'text-decoration:none;font-size:27px')]
i = s.rindex('</body>'); s = s[:i] + '<style>/* invitecard */' + ''.join(P + x + '{' + y + '}' for x, y in r) + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('invitecard ok')
