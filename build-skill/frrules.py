# frrules (Dec 19, user: "the Free Roll is won when your photo uploaded for that day gets voted top; maybe cut down to
# 50 votes"): Daily Free Roll = enter one photo in today's category + cast 50 votes today (was 100). At 8 PM the most-voted
# photos win: 1st $50, 2nd $30, 3rd $20, 4th–20th 50 coins (was: the voters who matched the crowd most). Every count,
# bar, rule line, toast and the welcome pop say so. The Free Roll page lists "Today's top photos" and your photo's votes
# (simulated: about 60% of your own votes today) or "Not entered".
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* frrules */' in s: sys.exit('frrules already applied')
R = [
 ("DTN = 100, dq = dv >= DTN", "DTN = 50, dq = dv >= DTN", 1),
 ("const dv = Math.max(0, (S.votes || 0) - S.dt.b), N = 100, ok = dv >= N,", "const dv = Math.max(0, (S.votes || 0) - S.dt.b), N = 50, ok = dv >= N,", 1),
 ("const dv = Math.max(0, (S.votes || 0) - S.dt.b), N = 100, c = $('#coach');", "const dv = Math.max(0, (S.votes || 0) - S.dt.b), N = 50, c = $('#coach');", 1),
 ("const N = 100, SPLIT = [", "const N = 50, SPLIT = [", 1),
 ("const n = Math.min(100, window.__frDV()), ok = n >= 100;", "const n = Math.min(50, window.__frDV()), ok = n >= 50;", 1),
 ("r.querySelector('.bar i').style.width = n + '%';\n    const em = r.querySelector('em'), t = ok ? 'Entry earned ✓' : n + '/100 votes';", "r.querySelector('.bar i').style.width = (n * 2) + '%';\n    const em = r.querySelector('em'), t = ok ? 'Votes done ✓' : n + '/50 votes';", 1),
 ("'Enter a photo + cast 100 votes today'", "'Enter today’s photo + cast 50 votes'", 1),
 ("Cast 100 votes in a day and you’re in that day’s Daily Free Roll, free (enter a photo too). At 8 PM the 3 players whose picks matched the crowd most often win $50, $30 and $20, and 4th to 20th win 50 coins each.",
  "Enter one photo in today’s category and cast 50 votes, free. At 8 PM the 3 most-voted photos win $50, $30 and $20, and 4th to 20th win 50 coins each.", 1),
 ("Cast <b>100 votes</b> today to enter free. At 8 PM the voters who matched the crowd most share the $100.", "Enter a photo and cast <b>50 votes</b> today, free. At 8 PM the most-voted photos share the $100.", 1),
 ("toast('Entered! Now cast your 100 votes')", "toast('Entered! Now cast your 50 votes')", 1),
 ("<h4>Cast 100 votes to qualify</h4>", "<h4>Cast 50 votes to qualify</h4>", 1),
 ("'0 / 100'} votes today", "'0 / 50'} votes today", 1),
 ("<li><i>🗳️</i>Cast 100 votes today to qualify</li><li><i>🏆</i>Pick the crowd’s favourite most: top 3 voters win cash, 4th–20th win coins</l",
  "<li><i>🗳️</i>Cast 50 votes today to qualify</li><li><i>🏆</i>The most-voted photos win: top 3 win cash, 4th–20th win coins</l", 1),
 ('<span>💵 Today’s top voters</span></div><p class="frp-note">Only votes for the crowd’s favourite count here.</p>', '<span>💵 Today’s top photos</span></div><p class="frp-note">The most-voted photos at 8 PM win.</p>', 1),
 ('<div class="frp-lr me"><em></em><span class="frp-you">Y</span><b>You</b><span>${mine} votes</span></div>', '<div class="frp-lr me"><em></em><span class="frp-you">Y</span><b>Your photo</b><span>${ent ? Math.max(1, Math.round(dv * 0.6)) + \' votes\' : \'Not entered\'}</span></div>', 1),
 ("text: 'Every day <b>$100 cash</b> goes to the best voters. Vote 100 times today for your free entry.',",
  "text: 'Every day the top photos share <b>$100 cash</b>.<span class=\"frw-steps\">To enter today:<br>📸 &nbsp;Add a photo<br>🗳️ &nbsp;Vote 50 times</span>',", 1),
]
for a, b, n in R:
    c = s.count(a); assert c >= 1, a[:70]; s = s.replace(a, b)
X = """<style>/* frrules */
#coach .crbox.frw .frw-steps{display:block;margin-top:8px;text-align:left;font-weight:800;line-height:1.5}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + X + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('frrules ok')
