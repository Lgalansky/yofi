"""Records the Daily Quiz host (Dec 30, 16:43, Larry: "We need a voice over for the question"). Run it again when questions in dailyquiz.py change, then run dailyquiz.py.
usage: python3 quizvoice.py <folder with kokoro-v1.0.onnx and voices-v1.0.bin> [voice]
The model is Kokoro v1.0 (Apache 2.0, free for commercial use), from github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0. Needs: pip install kokoro-onnx soundfile, and ffmpeg.
Writes quiz-art/voice/*.mp3: q0-q29 the questions, l0-l29 the line after each answer, y0-y3 / n0-n2 / t the reactions, wel, rules, end."""
import sys, os, re, ast, subprocess, tempfile
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
here = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(here, 'dailyquiz.py'), encoding='utf8').read()
QS = ast.literal_eval(re.search(r'^QS = (\[.*?\]\])$', src, re.S | re.M).group(1)); assert len(QS) == 30
VOICE = sys.argv[2] if len(sys.argv) > 2 else 'am_puck'; out = os.path.join(here, 'quiz-art', 'voice'); os.makedirs(out, exist_ok=True)
SAY = {'He’s a corgi.': 'He’s a corgi!', 'About 100,000.': 'About a hundred thousand.', 'Queen Victoria.': 'Queen Victoria!'}
T = {'wel': 'Welcome to your Daily Quiz!', 'rules': 'Ten photos. Four seconds each.', 'end': 'What a show!', 'y0': 'Yes!', 'y1': 'Got it!', 'y2': 'Correct!', 'y3': 'Well done!', 'n0': 'Not quite.', 'n1': 'Ooh, no.', 'n2': 'Good try.', 't': 'Time’s up!', 'ask': 'Your turn! Can you stump the crowd?', 'own': 'This one’s yours!', 'sent': 'It’s in!', 'inshow': 'You’re in the show!', 'stump': 'You stumped them!', 'knew': 'They knew it!'}  # the last six are for photoquiz.py
for i, q in enumerate(QS): T[f'q{i}'] = q[2]; T[f'l{i}'] = SAY.get(q[6], q[6])
k = Kokoro(os.path.join(sys.argv[1], 'kokoro-v1.0.onnx'), os.path.join(sys.argv[1], 'voices-v1.0.bin')); tot = 0
for n, t in T.items():
    t = t.replace('’', "'"); a, sr = k.create(t, voice=VOICE, speed=1.08, lang='en-us'); e = np.abs(a); on = np.where(e > .012 * max(1e-6, e.max()) + .004)[0]; a = a[max(0, on[0] - int(.02 * sr)):on[-1] + int(.07 * sr)]
    r = np.sqrt((a[np.abs(a) > .02] ** 2).mean()); a = a * min(.16 / r, .97 / np.abs(a).max()); f = int(.02 * sr); a[-f:] *= np.linspace(1, 0, f); tot += len(a) / sr
    w = os.path.join(tempfile.gettempdir(), 'v.wav'); sf.write(w, a, sr); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', w, '-ac', '1', '-ar', '24000', '-b:a', '40k', os.path.join(out, n + '.mp3')], check=True)
    print(n, round(len(a) / sr, 2), t, k.tokenizer.phonemize(t, 'en-us') if n[0] in 'ql' else '')
print('seconds', round(tot, 1))
