# Skill preview (Dec 18, user: "use medals"): photo scores on the Gallery map, the destination photo list and the
# duel photo picker are medals like the mission card (silver below 70, gold 70+, blue ribbon tails), not coins.
# Usage: python3 build-skill/galmedals.py in.html out.html   (preview: after stagemeet.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* galmedals */' in s: sys.exit('galmedals already applied')
SEL = ['.gm-ms em', '.gm-rt > b', '.dp-p > b']
JS = """<script>/* galmedals */
setInterval(() => { try { document.querySelectorAll('%s').forEach(b => { const n = parseInt(b.textContent, 10); if (!n) return; const k = n >= 70 ? 'g' : 's'; if (b.dataset.mg !== k) b.dataset.mg = k; }); } catch (e) {} }, 200);
</script>
""" % ', '.join(SEL)
base = ','.join('html:is(#gmZa,#gmZb,html) body:is(#gmZc,body) ' + x + '[data-mg][data-mg]' for x in SEL)
gold = ','.join('html:is(#gmZa,#gmZb,html) body:is(#gmZc,body) ' + x + '[data-mg="g"][data-mg="g"]' for x in SEL)
pseudo = ','.join('html body %s[data-mg]::before,html body %s[data-mg]::after' % (x, x) for x in SEL)
bef = ','.join('html body ' + x + '[data-mg]::before' for x in SEL)
aft = ','.join('html body ' + x + '[data-mg]::after' for x in SEL)
CSS = """<style>/* galmedals */
%s{overflow:visible!important;font-family:Fraunces,Georgia,serif!important;font-weight:900!important;font-style:normal!important;color:#14213D!important;background:radial-gradient(circle at 35%% 28%%,#fff,#E3E7EF 55%%,#B9C0CF)!important;box-shadow:inset 0 0 0 2px #C9CFDB,inset 0 0 0 4px #fff,inset 0 0 0 5px #C9CFDB,0 2px 3px rgba(20,33,61,.35)!important;border:0!important;border-radius:50%%!important}
%s{background:radial-gradient(circle at 35%% 28%%,#FFF7C2,#FFD24A 45%%,#F0A818)!important;box-shadow:inset 0 0 0 2px #E39A12,inset 0 0 0 4px #FFE88A,inset 0 0 0 5px #E39A12,0 2px 3px rgba(20,33,61,.35)!important}
%s{content:""!important;position:absolute!important;z-index:-1;top:72%%;width:24%%;height:38%%;background:#2A5FDC;clip-path:polygon(0 0,100%% 0,100%% 100%%,50%% 75%%,0 100%%);display:block!important;border:0!important;box-shadow:none!important;border-radius:0!important}
%s{left:22%%;transform:rotate(18deg)}
%s{right:22%%;left:auto!important;transform:rotate(-18deg);background:#1C45B5}
</style>
""" % (base, gold, pseudo, bef, aft)
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('galmedals ok')
