"""A play link that opens one vote before the end of Paris (Jan 2 2027): card pack, 5 votes, "Paris complete!", the flight, Santorini. Demo only, never part of preview.html. Starts over on every open.
usage: python3 enddemo.py preview.html demo.html   (then split.py and update "Yofi - Paris finish demo")"""
import sys, os, json
s = open(sys.argv[1], encoding='utf8').read(); assert '/* cityflow */' in s
# the same ready-made player as the Photo Grab demo (several photos, nothing waiting)
import subprocess, tempfile
here = os.path.dirname(os.path.abspath(__file__)); f = tempfile.mktemp('.html'); subprocess.run([sys.executable, os.path.join(here, 'grabdemo.py'), sys.argv[1], f], check=True); g = open(f, encoding='utf8').read(); os.remove(f)
i = g.index('<script>try{var s=') + 18; sv, _ = json.JSONDecoder().raw_decode(g[i:])
seed = "<script>/* enddemo */try{var s=" + json.dumps(sv, ensure_ascii=False).replace('</', '<\\/') + ",k=new Date(Date.now()-288e5).toDateString(),L=['quiz','roll','pduel','grab','duel','shield','judge'],v=s.votes||0;s.user={h:'larry'};s.lastSeen=Date.now();s.vgJar=0;s.vgD='demo';s.grOwe=0;s.shields=0;s.rdD=k;s.d10={l:v};s.dayPop=new Date().toDateString();s.finOw=null;s.jw=k;var P=(s.photos||[])[0];s.mr=Object.assign({},s.mr,{lv:1,i:0,wl:4,am:1,open:3,ev:{jd:1},dy:{k:k,L:L,i:7,gap:1,v0:v-9,sk:[],dn:L.slice(),first:0,gi:1,vn:40,vr:24,ph:P?{[P.id]:{v:9,c:150}}:{}}});localStorage['yofi.proto.v1']=JSON.stringify(s)}catch(e){}</script>"
i = s.index('<head>') + 6; s = s[:i] + seed + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('enddemo ok')
