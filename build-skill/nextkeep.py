# nextkeep (Jan 2 2027, 14:44, Larry: "I click next day and I get the 5 free votes again"). TEST ONLY, like nextstart.py: golive.py takes all of it out. Runs after rolltime.py, last.
#  Cause: "Test: next day" kept the day in sessionStorage. A phone that drops it on the reload opened as a brand new player, so the five opening votes came back.
#  Now it is also kept in localStorage for 10 minutes (`yofi.nd.go`). The test player is signed up (was a guest, who got the sign-up card) and stopped at mission 4 of 7 in Paris.
#  usage: python3 nextkeep.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("try { o = JSON.parse(sessionStorage[K] || 'null'); } catch (e) {}", "try { o = JSON.parse(sessionStorage[K] || 'null'); } catch (e) {} if (!o) try { const g = JSON.parse(localStorage['yofi.nd.go'] || 'null'); if (g && RD.now() - g.t < 6e5) { o = g.o; sessionStorage[K] = JSON.stringify(o); } else localStorage.removeItem('yofi.nd.go'); } catch (e) {}")
R("try { sessionStorage[K] = JSON.stringify(o); } catch (e) {} location.reload();", "try { localStorage['yofi.nd.go'] = JSON.stringify({ o, t: RD.now() }); } catch (e) {} try { sessionStorage[K] = JSON.stringify(o); } catch (e) {} location.reload();")
R('"L": [], "i": 0, "gap": 1, "v0": 0, "sk": [], "dn": [], "fin": 1}', '"L": ["quiz", "roll", "pduel", "grab", "duel", "shield", "judge"], "i": 4, "gap": 1, "v0": 6, "sk": [], "dn": ["quiz", "roll", "pduel", "grab"]}')
R('"user": {"h": "guest2146", "guest": 1}', '"user": {"h": "larry"}')
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nextkeep ok')
