"""Improving a photo costs more, and much more near the top (Dec 28, 10:09 "I don't mind you fixing the coins and making them more expensive", 10:59 "I did not see ... costing more"). Runs last, after winright.py.
usage: python3 pricier.py in.html out.html
- Under 70: 50 coins (25 each on a photo you have just added), as before, so everyone can reach Gold.
- 70 to 74: 1,500. 75 to 79: 2,500. 80 to 84: 6,000. 85 to 89: 10,000. About 20,000 coins from 70 to 90 (was 700, or 100 on a new photo).
- The 25-coin welcome price no longer carries on past 70.
- Prices show with a comma."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* pricier */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
R("let x = p.s.total >= 90 ? 6 : p.s.total >= 85 ? 5 : p.s.total >= 80 ? 4 : p.s.total >= 75 ? 3 : p.s.total >= 70 ? 2 : 1; return Math.round(25 * 2 * x / 5) * 5; };", "/* pricier */ const v = p.s.total; return v >= 85 ? 10000 : v >= 80 ? 6000 : v >= 75 ? 2500 : v >= 70 ? 1500 : 50; };")
R("IM3CTX && IM3CTX.push ? { ...o, price: Math.min(o.price, 25) } : o)", "IM3CTX && IM3CTX.push && p.s.total < 70 ? { ...o, price: Math.min(o.price, 25) } : o)")
R('<em><i class="im3-coin"></i>${price}</em>', '<em><i class="im3-coin"></i>${price.toLocaleString("en-US")}</em>')
R('<em><i class="im3-coin"></i>${again.price}</em>', '<em><i class="im3-coin"></i>${again.price.toLocaleString("en-US")}</em>')
R("`Improve ${nm} · ${CN}${best.price}`", "`Improve ${nm} · ${CN}${best.price.toLocaleString('en-US')}`")
R("${have} / ${o.price} ${gemIcon('ia-ci')}", "${have.toLocaleString('en-US')} / ${o.price.toLocaleString('en-US')} ${gemIcon('ia-ci')}")
# bigger numbers still fit and read right
R("b.classList.contains('gx-i') ? `Earn ${need} more` : `🗳 Vote to earn ${need} more 🪙`", "b.classList.contains('gx-i') ? `${need.toLocaleString('en-US')} to go` : `🗳 Vote to earn ${need.toLocaleString('en-US')} more 🪙`")
R("${n ? 'Almost there!' : 'Need more coins?'}", "${n ? n > 500 ? 'Keep voting!' : 'Almost there!' : 'Need more coins?'}")
R('<p class="cpx-need">You need <b>${n}</b> more coins</p>', '<p class="cpx-need">You need <b>${n.toLocaleString("en-US")}</b> more coins</p>')
open(sys.argv[2], 'w', encoding='utf8').write(s); print('pricier ok')
