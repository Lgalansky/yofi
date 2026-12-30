"""Daily Quiz icon without the dog (Dec 30, 21:46, Larry: "Remove the dog as it not dog related"). Runs last, after quizcard.py.
usage: python3 quiznodog.py in.html out.html
- The icon is a photo, a gold stopwatch (4 seconds) and the two star paddles (art/quiz-tile.jpg). quizcard.py rebuilt from scratch picks up the same file; this script swaps it in an already built page."""
import sys, re, base64, os
s = open(sys.argv[1], encoding='utf8').read()
IMG = base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art/quiz-tile.jpg'), 'rb').read()).decode()
s, n = re.subn(r"const QZT = 'data:image/jpeg;base64,[A-Za-z0-9+/=]+';", lambda m: f"const QZT = 'data:image/jpeg;base64,{IMG}';", s); assert n == 1, n
open(sys.argv[2], 'w', encoding='utf8').write(s); print('quiznodog ok')
