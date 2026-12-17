# Skill preview (Dec 17, user screenshot: Raid James → "Add a photo first." with nothing to tap).
# Picking a rival's photo to raid with no photo of your own now shows a proper card: the rival's photo, "You need a
# photo to raid", "Your photo's score has to beat theirs.", a navy "Add a photo" button (opens the photo picker) and
# a "Back to rivals" link. (Your photos that are raided or won cards don't count, as before.)
# Usage: python3 build-skill/raidempty.py in.html out.html   (preview: after misszero.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* raidempty */' in s: sys.exit('raidempty already applied')
a = "if (!list.length) return `${backTo}<p class=\"rv-sub\">Add a photo first.</p>`;"
b = ("if (!list.length) return `${backTo}<h2 class=\"rv-h top sm\">You need a photo</h2><div class=\"rv-card pk rv-empty\">/* raidempty */"
     "<span class=\"rv-ee\"><img src=\"${t.src}\" alt=\"\"><em>${esc(t.nm)}</em></span>"
     "<p class=\"rv-big\">Raid with your own photo</p><p class=\"rv-pz\">Its score has to beat ${esc(rvName(t.h))}’s photo to win it.</p>"
     "<button class=\"rv-btn navy\" data-rvadd>Add a photo</button><button class=\"rv-lk\" data-rvt=\"rivals\">Back to rivals</button></div>`;")
assert s.count(a) == 1, s.count(a)
s = s.replace(a, b).replace('/* raidempty */', '')
X = """<style>/* raidempty */html body #studio .rv-empty{text-align:center}html body #studio .rv-ee{position:relative;display:block;width:150px;margin:4px auto 10px}html body #studio .rv-ee img{width:150px;height:150px;object-fit:cover;border-radius:18px;box-shadow:0 0 0 4px #fff,0 6px 14px rgba(20,33,61,.2)}html body #studio .rv-ee em{display:block;margin-top:8px;font:900 italic 1rem 'Nunito Sans',sans-serif;color:#8E2530}</style>
<script>document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-rvadd]');if(!b)return;e.preventDefault();try{document.getElementById('segStudio');}catch(x){}window.__rvAddPhoto&&window.__rvAddPhoto();},true);</script>
"""
k = s.rfind('</body>'); s = s[:k] + X + s[k:]
a2 = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a2) == 1
s = s.replace(a2, "\nwindow.__rvAddPhoto = () => { try { pickPhoto(false); } catch (e) { try { go('studio'); } catch (e2) {} } };\n" + a2)
s = s.replace("<!--raidempty-marker-->", "")
s = s.replace('</head>', '<!-- raidempty --></head>', 1) if '/* raidempty */' not in s else s
open(p, 'w').write(s); print('raidempty ok')
