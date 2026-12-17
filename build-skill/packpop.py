# Skill preview (Dec 17, user: "The pack reveal should be a pop up not a slider").
# The "Pack ready! Tap to reveal" bar that slid over the top of the Vote screen (covering Your mission) is gone.
# When a card pack is ready (every 50 votes) a pop opens on the Vote screen instead: "CARD PACK" kicker, "Pack
# ready!", the pack art, "50 votes earned you a pack of cards for your album.", gold "Reveal my pack" and "Later".
# A finished album gets the same pop: "Album complete!" with "Collect 100 coins".
# It waits while a special tile, a game or another pop is on screen, and shows once per pack (Later keeps the pack
# in Cards, where it was before).
# Usage: python3 build-skill/packpop.py in.html out.html   (preview: after raidwins.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* packpop */' in s: sys.exit('packpop already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)
R("  function chip() { let el = document.getElementById('alChip');",
  """  /* packpop */ let PP_SHOWN = '';
  function packPop(done) { const a = A(), key = done ? 'done' : 'pack:' + (a.got || []).length + ':' + (a.pv || 0) + ':' + (a.lastV || 0 ? Math.floor((a.lastV || 0) / 50) : 0);
    if (PP_SHOWN === key || document.getElementById('ppTile') || document.getElementById('vfTile') || document.body.classList.contains('pp-tiling') || document.getElementById('pp')) return; PP_SHOWN = key;
    pop(`<p class="al-k">${done ? 'ALBUM COMPLETE' : 'CARD PACK'}</p><h3>${done ? 'Album complete!' : 'Pack ready!'}</h3><div class="al-ppk">${PACK}</div><p class="al-t">${done ? `All nine cards collected. Collect your ${REWARD} coins.` : '50 votes earned you a pack of cards for your album.'}</p><button class="al-btn" data-go>${done ? `Collect ${REWARD} coins` : 'Reveal my pack'}</button><button class="al-lk" data-x>Later</button>`,
      (d, close) => { d.querySelector('[data-x]').onclick = close; d.querySelector('[data-go]').onclick = () => { close(); setTimeout(() => { if (done) complete(); else openPack(); }, 230); }; }); }
  function chip() { let el = document.getElementById('alChip');""")
R("""el.style.display = ''; chipVis(true);
    el.innerHTML = `${PACK}<span>${done ? 'Album complete!' : 'Pack ready!'}</span><em>${done ? 'Collect 100' : 'Tap to reveal'}</em>`; el.classList.add('ready');
    el.style.top = (strip.offsetTop - el.offsetHeight - 10) + 'px'; }""",
  """el.style.display = 'none'; chipVis(false); packPop(done); }""")
X = """<style>/* packpop */html body #alChip{display:none!important}html body .al-ppk{display:flex;justify-content:center;margin:6px 0 10px}html body .al-ppk svg,html body .al-ppk img{width:110px!important;height:auto!important;filter:drop-shadow(0 8px 14px rgba(60,30,120,.35));animation:ppkBob 2.2s ease-in-out infinite}@keyframes ppkBob{0%,100%{transform:translateY(0) rotate(-4deg)}50%{transform:translateY(-6px) rotate(4deg)}}@media (prefers-reduced-motion:reduce){html body .al-ppk svg,html body .al-ppk img{animation:none}}</style>
"""
k = s.rfind('</body>'); s = s[:k] + X + s[k:]
open(p, 'w').write(s); print('packpop ok')
