"""A won grab ends like every other duel (Dec 31, 14:55, Larry: "The won celebration is not consistent with everything we have"). Runs after grabduel.py.
usage: python3 grabwin.py in.html out.html
- The shared "You win!" pop (trophy, the coins counting up, "Collect my coins", the coin burst) replaces the grab's own "You won a photo!" card. It shows the photo you won and "Almond blossom for 4 hours".
- The shared pop (all duels) uses the star coin, not the old plain one.
- The confetti that hung over the "You win!" title on the fight screen is gone; the pop has the confetti.
- After collecting you are back on the result: Back to voting, or Back to rivals.
- Winning your own photo back pays no coins, so it has no pop: the fight screen says "You won it back!" with the crown."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* grabwin */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
i = s.index("payLoot(1); try { if (won) celebrateFx(); } catch (e) {} if (won) setTimeout("); j = s.index(" }, 4400); }", i)
assert j - i < 400, j - i
s = s[:i] + """/* grabwin */ if (won && !back) { const n = S.grOwe || 0; S.grOwe = 0; S.gems = (S.gems || 0) + n; save(); setTimeout(() => { if (RV.fx && RV.fx.t === t && $('#panes').dataset.at === 'studio') winPop(n, 'gems', 'Photo Grab win', { src: t.src, note: `<i>${esc(t.nm)}</i> for 4 hours` }); else try { paintGems(); } catch (e) {} }, 1100); } else payLoot(1);""" + s[j:]
R("<p class=\"wp-lbl\">${isCash ? 'Added to your cash' : 'Added to your coins'}</p>", "<p class=\"wp-lbl\">${o.note || (isCash ? 'Added to your cash' : 'Added to your coins')}</p>")
R('''const ic = isCash ? '<span class="wp-bill">$</span>' : gemIcon('wp-ci');\n  const title = o.title ||''', '''const ic = isCash ? '<span class="wp-bill">$</span>' : '<i class="gm-coin wp-star" aria-hidden="true"></i>';\n  const title = o.title ||''')
i = s.rindex('</body>'); s = s[:i] + '<style>/* grabwin */html body #coach#coach .wp-lbl i{font-style:italic;font-weight:900;color:#8E2530}html body #coach#coach .wp-amt .wp-star{width:44px!important;height:44px!important;margin:0 0 0 10px!important;vertical-align:-8px}html body #coach#coach .wp-drop .wp-star{width:26px!important;height:26px!important;margin:0!important}</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('grabwin ok')
