# glowfit (Dec 20, user screenshot of the glow-up "Gold unlocked!": "Keep the photo size the same as the first screen"):
#  the glow-up before/after photo uses the Meet screen's size and shape: 174x221 photo in a 9px white tilted frame
#  (192x239), instead of a 182px square. Also, per the design system (blue = free), the free "Enter my photo" button
#  on that screen is glossy blue, not gold.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* glowfit */' in s: sys.exit('glowfit already applied')
css = """<style>/* glowfit */
html body .stg-ph .im3-cmp.im3-cmp{width:174px!important;height:221px!important;aspect-ratio:auto!important;max-height:none!important}
html body #i3Use.gf-blue,html body .im3-go.gf-blue{background:linear-gradient(#4c86f5,#2a5fdc 55%,#1c45b5)!important;color:#fff!important;text-shadow:0 2px 0 rgba(18,50,137,.55)!important;box-shadow:inset 0 2px 0 rgba(255,255,255,.35),0 5px 0 #123289,0 12px 18px -8px rgba(18,50,137,.5)!important;border-color:transparent!important}
html body #i3Use.gf-blue *{color:#fff!important}
</style>
<script>/* glowfit */
setInterval(() => { try { document.querySelectorAll('#i3Use, .im3-go').forEach(b => b.classList.toggle('gf-blue', /Enter my photo/.test(b.textContent))); } catch (e) {} }, 200);
</script>
"""
i = s.rindex('</body>'); s = s[:i] + css + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('glowfit ok')
