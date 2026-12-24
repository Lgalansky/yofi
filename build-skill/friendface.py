# Skill preview (Dec 24, user: "Yes" to the Challenge a Friend mock-up): both the photo and the person show. The photo in the duel is a square
#  photo in the white frame (it was cut to a circle), with the player's face as a badge on its corner; the friend's side is a blue "?" with an
#  empty + badge (was pink). The invite card carries the same face and "Larry challenges you". Cash challenges now say $1 on the invite and in
#  the WhatsApp message (they said 1 coin).
# Usage: python3 build-skill/friendface.py in.html out.html   (preview: after poptidy.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* friendface */' in s: sys.exit('friendface already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)

R("left: side('me sq', me ? `<img src=\"${me.src}\" alt=\"\">` :", "/* friendface */ left: side('me sq', me ? `<img src=\"${me.src}\" alt=\"\"><span class=\"ff-b\">${youPic()}</span>` :")
R("'<span class=\"dx-q0\"><b>?</b><i>+</i></span>', 'Friend'", "'<b class=\"ff-q\">?</b><span class=\"ff-b e\">+</span>', 'Friend'")
# the invite
R('Send your ${esc(tn)} challenge on WhatsApp.', 'Send it to a friend on WhatsApp.')
R("const msg = `${em} Can you beat my ${tn} photo?${p ? `\\nMy score: ${p.s.total}` : ''}\\nWinner gets ${prize} 🟡\\nJoin with 50 🟡 free\\n${link}`;",
  "const cash = stake.cur === 'cash', pz = cash ? money(prize) : `${prize} 🟡`; const msg = `${em} Can you beat my ${tn} photo?${p ? `\\nMy score: ${p.s.total}` : ''}\\nWinner gets ${pz}\\nJoin with 50 🟡 free\\n${link}`;")
R("<b>${stake.amt} ${coin} each</b></div><div><small>Winner gets</small><b>${prize} ${coin}</b>", "<b>${cash ? '$' + stake.amt : `${stake.amt} ${coin}`} each</b></div><div><small>Winner gets</small><b>${cash ? money(prize) : `${prize} ${coin}`}</b>")
R("<div class=\"i2-body\"><h3>Can you beat my photo?</h3><div class=\"i2-nums\"><div><small>Entry</small><b>${cash", "<div class=\"i2-body\"><span class=\"ff-b inv\">${S.user && /^(data:|blob:|http|\\.|\\/)/.test(S.user.pic || '') ? `<img src=\"${S.user.pic}\" alt=\"\">` : `<b>${esc(String(me).charAt(0).toUpperCase())}</b>`}</span><p class=\"ff-w\"><b>${esc(String(me).charAt(0).toUpperCase() + String(me).slice(1))}</b> challenges you</p><h3>Can you beat my photo?</h3><div class=\"i2-nums\"><div><small>Entry</small><b>${cash")
k = s.index('</head>')
Z = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) '
F = Z + '.dxk-fr .dx-fig '
s = s[:k] + '<style>/* friendface */\n' + \
 F + '.dx-fr{position:relative;overflow:visible!important}' + F + '.dx-fr>img{border-radius:3px!important;object-fit:cover!important;object-position:50% 35%!important}\n' + \
 F + ".ff-q{display:grid!important;place-items:center;width:100%;aspect-ratio:1;border-radius:3px!important;background:#E3EDFF!important;font:900 78px/1 Fraunces,Georgia,serif!important;color:#2A5FDC!important}\n" + \
 Z + '.ff-b{position:absolute;left:-10px;top:-12px;z-index:9;display:grid;place-items:center;width:54px!important;height:54px!important;min-width:0!important;aspect-ratio:auto!important;box-sizing:border-box;border-radius:50%;border:3px solid #fff;background:#2A5FDC;box-shadow:0 3px 8px rgba(10,20,60,.4);overflow:hidden}' + Z + ".ff-b.e{left:auto;right:-10px;border:3px dashed #2A5FDC;background:#fff;font:900 26px/1 'Nunito Sans',sans-serif;color:#2A5FDC}" + \
 Z + '.ff-b img{display:block!important;width:100%!important;height:100%!important;margin:0!important;border:0!important;border-radius:50%!important;object-fit:cover!important}' + Z + '.ff-b b{display:grid!important;place-items:center;width:100%!important;height:100%!important;margin:0!important;border:0!important;background:none!important;font:900 25px/1 Fraunces,Georgia,serif!important;color:#fff!important}\n' + \
 Z + '.i2-body:has(>.ff-b){position:relative;padding-top:42px!important;text-align:center}' + Z + '.i2-card:has(.ff-b){overflow:hidden}' + Z + '.i2-card:has(.ff-b) .i2-ph{width:100%!important;max-width:none!important;aspect-ratio:auto!important;height:250px!important}' + Z + '.i2-card .i2-ph .shb{display:none!important}' + Z + '.i2-card:has(.ff-b) .i2-ph>img{height:100%!important;object-fit:cover!important;object-position:50% 35%!important}' + Z + '.ff-b.inv{left:50%;top:-38px;width:74px!important;height:74px!important;margin-left:-37px}' + Z + ".ff-w{margin:0 0 2px!important;font:800 17px/1.2 'Nunito Sans',sans-serif!important;color:#14213D!important}" + Z + '.ff-w b{color:#2D4E86}\n</style>\n' + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('friendface ok')
