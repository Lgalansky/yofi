"""The 50-coin welcome gift also goes to a player who logs in before adding their first photo (every upload button goes through intake)."""
import sys
src,dst=sys.argv[1:3]
s=open(src,encoding='utf8').read()
import re
pat=re.compile(r"(async function intake\(f\) \{\s*if \(!/\^image\\/[^\n]*?return; \})")
assert len(pat.findall(s))==1,len(pat.findall(s))
s=pat.sub(lambda m:m.group(1)+" /* logingift */ if (S.user && !S.user.guest && !S.fvGift && !S.gift1 && !(S.photos || []).some(x => x.s && !x.card)) { S.fvGift = 1; S.gems = (S.gems || 0) + GIFT; S.firstGift = 0; save(); }",s)
open(dst,'w',encoding='utf8').write(s); print('logingift ok')
