# Skill test link: open straight on the Vote screen as a player who has just registered (Dec 17, user request).
#  - Seeds the Skill save (yofi.proto.v1) with the state right after first sign-up: Milo (62, Pets) entered,
#    welcome flow done, 0 coins, Photo Bank jar just started. Dates and times are moved to "now" on load.
#  - Seeds only when nothing is saved, so progress sticks while testing; the app's Reset prototype (or ↻)
#    brings you back to this point. Add #fresh to the link to reseed at any time.
#  - Seed file: build-skill/votedemo-seed.json (captured from a play-through of the preview).
# Usage: python3 build-skill/votedemo.py preview.html build-skill/votedemo-seed.json out.html
#        then publish out.html as the separate artifact "Yofi - Skill (Vote test)".
import sys, json
src, seedf, out = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src).read(); seed = json.load(open(seedf))
S = json.loads(seed['yofi.proto.v1'])
T0 = max(v for v in (S.get('lastSeen'), S.get('enAt'), S.get('jarFrom')) if isinstance(v, (int, float)))
JS = '''<script>(function(){try{var K="yofi.proto.v1",T0=%d,S0=%s;
if(localStorage.getItem(K)&&location.hash!=="#fresh")return;
var now=Date.now(),dt=now-T0,d0=new Date(T0),d1=new Date(now);
var iso=function(d){return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")};
var a0=iso(d0),a1=iso(d1),b0=d0.toDateString(),b1=d1.toDateString();
var fix=function(v){if(typeof v==="number"&&v>T0-864e5*30&&v<T0+864e5)return v+dt;if(typeof v==="string"){if(v.indexOf(a0)===0)return a1+v.slice(a0.length);if(v===b0)return b1;return v}
if(Array.isArray(v))return v.map(fix);if(v&&typeof v==="object"){var o={};for(var k in v)o[fix(k)]=fix(v[k]);return o}return v};
var S=fix(S0);S.vgJar=0;S.jarF=0;S.jarFrom=now;S.jarAt=now;S.lastSeen=now;
localStorage.setItem(K,JSON.stringify(S));if(location.hash==="#fresh")history.replaceState(null,"",location.pathname+location.search)}catch(e){}})();</script>''' % (int(T0), json.dumps(S, separators=(',', ':')))
i = s.find('<head>'); assert i >= 0
s = s[:i + 6] + JS + s[i + 6:]
s = s.replace('<title>Yofi - Skill (Preview)</title>', '<title>Yofi - Skill (Vote test)</title>', 1)
open(out, 'w').write(s); print('vote test ->', out)
