"""Challenge a friend from the quiz results (Dec 31, 12:57, Larry: "I like the idea of daily quizz when you see your results to have a challenge you friend link"). Runs after openjourney.py.
usage: python3 quizfriend.py in.html out.html
- "Share my score" under the score is now "Challenge a friend" (same words and icon as Games). It opens the score card with "Can you beat me?" and "Send challenge", then back to the score.
- The message has the score, not the answers. There is no web address in it yet: add one when Yofi has a public link."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* quizfriend */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
i = s.index("function finish(now) { const g = D()"); j = s.index("function share(m)", i); f = s[i:j]; n = f.count('Share my score'); assert n >= 4, n
f = f.replace('Share my score', '👥 Challenge a friend'); k = s.index("window.__d10 = {", j); h = s[j:k]
a = "<button type=\"button\" class=\"dt-b\">Send to a friend</button><button type=\"button\" class=\"dt-l\">Back to voting</button>`);"
assert h.count(a) == 1, h.count(a)
h = h.replace(a, "<button type=\"button\" class=\"dt-b\">Send challenge</button><button type=\"button\" class=\"dt-l\">${mine() ? 'Back to my score' : 'Back to voting'}</button>`); /* quizfriend */")
assert h.count("on(d, '.dt-l', vote); on(d, '.dt-b', async") == 1
h = h.replace("on(d, '.dt-l', vote); on(d, '.dt-b', async", "on(d, '.dt-l', () => mine() ? finish() : vote()); on(d, '.dt-b', async")
h = h.replace("Score copied. Paste it to a friend.", "Challenge copied. Paste it to a friend.")
h = h.replace("${m.me} out of ${N}${rk}\\nCan you beat me?`", "I got ${m.me} out of ${N}${rk}\\nCan you beat me?`")
s = s[:i] + f + h + s[k:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('quizfriend ok')
