# Skill preview (Dec 23, user: "Improve photo size looks wrong and very stretched"): the photo keeps its own shape and gets the space.
#  The score box is one line (your medal, the bar, the next medal) as on the "is live" page, and the photo fills what's left, never cropped to a strip.
# Usage: python3 build-skill/improvefit.py in.html out.html   (preview: after smallfit.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* improvefit */' in s: sys.exit('improvefit already applied')
i = s.index('<script>/* places: improve fit */'); j = s.index('</script>', i) + 9; s = s[:i] + s[j:]
C = 'html:is(#iwZa,#iwZb,#iwZc,#iwZd,#iwZe,#iwZf,html) body:is(#iwZg,#iwZh,#iwZi,#iwZj,#iwZk,body) .im3.sti'
N = C + ':not(.im3r)'
add = f'''<style>/* improvefit */
{N} .im3-card{{display:grid!important;grid-template-columns:52px minmax(0,1fr) 62px!important;column-gap:10px!important;align-items:center!important;padding:10px 12px 8px!important}}
{N} .im3-card>*{{grid-column:1/-1}}{N} .im3-card .imk-row{{display:contents!important}}{N} .im3-card .imk-ps,{N} .im3-card .imk-dv,{N} .im3-card .imk-gl,{N} .im3-card .im3-shd{{display:none!important}}
{N} .im3-card .imk-m{{grid-row:1!important;margin:0!important;transform-origin:50% 50%}}{N} .im3-card .imk-m.s,{N} .im3-card .imk-m:first-child{{grid-column:1!important;justify-self:center;zoom:.86}}{N} .im3-card .imk-m:last-child{{grid-column:3!important;justify-self:center;zoom:.8}}
{N} .im3-card .im3-goal{{grid-row:1!important;grid-column:2!important;margin:-10px 0 0!important;width:100%!important}}
{N} .im3-card .im3-pay{{margin:4px 0 0!important;padding:0!important;border:0!important}}{N} .im3-card .im3-pay::after{{display:none!important}}{N} .im3-card .im3-pay img{{width:28px!important;height:34px!important;object-fit:cover}}
{N} .im3-foot{{position:static!important;bottom:auto!important;margin-top:0!important;background:none!important}}{N} .im3-ph{{margin:26px auto 10px!important;max-height:none!important}}{N} .im3-ph .im3-hold{{left:50%!important;right:auto!important;transform:translateX(-50%)!important;white-space:nowrap;padding:6px 13px!important;height:auto!important;font-size:13.5px!important}}{N} .im3-ph .im3-hold .im3-hic{{display:none!important}}{N} .im3-ph .im3-step{{max-width:96%;font-size:14px!important;padding:7px 10px!important;overflow:hidden}}{C}:has(.im3-step) .im3-pay{{visibility:hidden}}
</style><script>/* improvefit */setInterval(function(){{try{{var st=document.querySelector('.im3'),ph=st&&st.querySelector('.im3-ph'),im=ph&&ph.querySelector('img'),b=st&&st.querySelector('.im3-foot .im3-go'),n=document.querySelector('nav.seg'),pane=document.getElementById('studio');if(!ph||!im||!b||!n||!pane||pane.scrollTop>2||scrollY>2||!b.getClientRects().length||!im.naturalWidth)return;var nr=n.getBoundingClientRect();if(nr.height<20||nr.top<400)return;var h=ph.getBoundingClientRect().height,over=b.getBoundingClientRect().bottom+12-nr.top,w=ph.parentElement.clientWidth-24,ra=Math.max(1,Math.min(1.5,im.naturalWidth/im.naturalHeight)),H=Math.round(Math.max(120,Math.min(300,w/ra,h-over)));if(Math.abs(H-h)>1.5||ph.dataset.ra!==String(ra)){{ph.dataset.ra=ra;ph.style.aspectRatio='auto';ph.style.setProperty('height',H+'px','important');ph.style.setProperty('width',Math.round(H*ra)+'px','important');}}}}catch(e){{}}}},150);</script>'''
k = s.rindex('</body>'); s = s[:k] + add + s[k:]
open(p, 'w', encoding='utf-8').write(s)
