# Skill preview (Dec 18, user: "why are coins appearing from mission bar"). The Gallery-map rewrite of galPick (a voter
# somewhere picks one of your photos) paid the coins straight to your balance with a coin burst out of the Your
# mission bar, skipping the Photo Bank. Those coins now drop into the Photo Bank jar (up to its cap) like the rest of
# your photos' earnings, with no burst; you get them when you collect the bank.
# Usage: python3 build-skill/photobank.py in.html out.html   (preview: after shieldone.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* photobank */' in s: sys.exit('photobank already applied')
a = "S.gems += m; save();\n    setTimeout(() => { try { gemExplosion(m, { mid: 1, from: document.querySelector('#gmV') || undefined }); } catch (e) { try { paintGems(); } catch (e2) {} } }, 120); }; } catch (e) {}"
assert s.count(a) == 1
b = "S.gems += m; save(); /* photobank */\n    try { jarAdd(m, p); paintGems(); vgPaint(); return; } catch (e) {}\n    setTimeout(() => { try { gemExplosion(m, { mid: 1, from: document.querySelector('#gmV') || undefined }); } catch (e) { try { paintGems(); } catch (e2) {} } }, 120); }; } catch (e) {}"
s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s); print('photobank ok')
