# stop50 (Jan 2 2027, 15:53, Larry: "Voting accuracy. I want to move threshold up to 50"). Runs after cityflow.py.
#  Voting coins pause at 50% or lower (was 40% or lower, stop40.py + stopat40.py): same rule, higher line. Dial mark, red zone and "Coins unlock above 50%" follow the same number.
#  The meter still shows at 60% or lower, from the 5th counted vote; missions still pay while paused. The preview's ready-made test player starts at 65% instead of 45%.
#  usage: python3 stop50.py in.html out.html
import sys, re, json
s = open(sys.argv[1], encoding='utf8').read()
a = "const WIN = 20, LOW = 60, STOP = 40,"; assert s.count(a) == 1; s = s.replace(a, "const WIN = 20, LOW = 60, STOP = /* stop50 */ 50,")
H = [1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0]
s, n = re.subn(r'"jgH": \[[01, ]+\]', '"jgH": ' + json.dumps(H), s); assert n == 1, n
open(sys.argv[2], 'w', encoding='utf8').write(s); print('stop50 ok')
