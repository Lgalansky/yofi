"""A play link that opens straight on the Daily Quiz (Dec 30, 16:40, Larry: "Send me link to play that game"). Demo only, never part of preview.html.
usage: python3 quizdemo.py preview.html demo.html   (then split.py and update "Yofi - Daily Quiz demo")
Starts from a ready-made player (quiz-art/demo-save.json). Every open starts a fresh quiz with the next 10 questions, at any time of day."""
import sys, os, json
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:100]); s = s.replace(a, b)
sv = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quiz-art', 'demo-save.json'), encoding='utf8')); sv['mr'] = {**sv['mr'], 'lv': 2, 'i': 1, 'v0': sv['votes'], 'ev': {}, 'wl': 4, 'am': 1, 'open': 1}; sv.pop('d10', None)
seed = "<script>try{var s=localStorage['yofi.proto.v1'];s=s?JSON.parse(s):" + json.dumps(sv, ensure_ascii=False).replace('</', '<\\/') + ";if(!s.user||s.user.guest)s.user={h:'guest'};s.lastSeen=Date.now()-6e4;if(s.finOw===undefined)s.finOw=null;s.dayPop=new Date().toDateString();localStorage['yofi.proto.v1']=JSON.stringify(s)}catch(e){}</script>"
i = s.index('<head>') + 6; s = s[:i] + seed + s[i:]
R("played = () => Math.round(crowdN(today()) * Math.min(1, .15 + (hr() - OPEN) / 16 * .85));", "played = () => Math.round(crowdN(today()) * Math.min(1, .15 + Math.max(0, hr() - OPEN) / 16 * .85));")
R("  window.__d10Test = () => {", "  { let n = 0; const t = setInterval(() => { if (++n > 200) return clearInterval(t); try { if (!S || !S.user || !window.__fd || window.__fd.feed().length < 31 || document.readyState !== 'complete') return; clearInterval(t); S.d10o = (S.d10o == null ? 0 : S.d10o + 1); S.d10 = {}; window.__qDemo = 1; if (S.qm && S.qm.d) { S.qm.sk = (S.qm.sk || 0) + 1; } save(); const nw = news(); nw === 'in' ? picked() : nw === 'res' ? result() : start(); } catch (e) {} }, 100); }\n  window.__d10Test = () => {")
R('<title>', '<title>Yofi - Daily Quiz demo</title><!--', s.count('<title>')) if False else None
open(sys.argv[2], 'w', encoding='utf8').write(s); print('quizdemo ok')
