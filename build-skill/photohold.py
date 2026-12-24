# Skill preview (Dec 24, user, two screenshots: "I don't want the photo position or size to change between these 2 screens", and "Remove rivals text"):
#  Improve -> glow-up: the before/after photo sits at exactly the place, size and crop the photo had on Improve; everything else fits around it.
#  The "Drag to compare" words and the "Photo score" label are gone (the handle and the medal say it), so the +points tag covers nothing.
#  "<photo> is live!": the rivals line is gone, the rays stay behind the words, and Keep voting is on screen without scrolling.
# Usage: python3 build-skill/photohold.py in.html out.html   (preview: after coinclear.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* photohold */' in s: sys.exit('photohold already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)

R("['🐾', `<b>Rivals can grab ${nm}</b> for 4 hours and take its coins. A Guard Dog chases them off.`], ", "")
R("<b class=\"oc-ht\">How ${nm} earns for you</b>", "")
R("`<b>Every vote ${nm} gets earns you coins</b>: 5 now, 10 at Gold (70).`", "`<b>Every vote for ${nm}</b> earns you ${(() => { const q = window.__mrTest ? (window.__mrTest.S().photos || []).find(x => x.s && x.nm === nm) : null; return q && window.__perVote ? window.__perVote(q.s.total) : 5; })()} coins`")
R("'<b>Win cash</b>: today’s top photos share $100 at 8 PM, and Gold photos unlock cash duels.'", "'<b>Top photos</b> share $100 at 8 PM'")

# remember where the photo is just before Improve turns into the glow-up
R("  st.innerHTML = `<div class=\"gl im2 im3 im3r${IM3CTX ? ' im3ctx' : ''}\" ${bg}>", '''  /* photohold */ { const a = st.querySelector('.im3:not(.im3r) .im3-ph'), r = a && a.getBoundingClientRect(), im = a && a.querySelector('img'), c = im && getComputedStyle(im); if (r && r.width > 60) window.__phHold = { l: r.left, t: r.top, w: r.width, h: r.height, op: c.objectPosition, rad: getComputedStyle(a).borderTopLeftRadius }; }
  st.innerHTML = `<div class="gl im2 im3 im3r${IM3CTX ? ' im3ctx' : ''}" ${bg}>''')
R("    sheet.append(rib, ph, card, foot);\n    const inStudio", '''    sheet.append(rib, ph, card, foot);
    const HO = window.__phHold; if (HO) { r.classList.add('phh'); [['w', HO.w + 'px'], ['h', HO.h + 'px'], ['op', HO.op], ['rad', HO.rad]].forEach(([k, v]) => r.style.setProperty('--ph-' + k, v)); let pad = 60, n = 0;
      const al = () => { if (!r.isConnected || !ph.getClientRects().length) return; const b = ph.getBoundingClientRect(), dy = HO.t - b.top + 0; if (Math.abs(dy) > .5) { pad += dy; r.style.setProperty('--ph-pad', pad + 'px'); } const dx = HO.l - ph.getBoundingClientRect().left; if (Math.abs(dx) > .5) { r.style.setProperty('--ph-x', (parseFloat(r.style.getPropertyValue('--ph-x')) || 0) + dx + 'px'); }
        const f = foot.getBoundingClientRect().bottom, over = f + 10 - innerHeight; if (over > 1) { const c = card.getBoundingClientRect().height, z = parseFloat(r.style.getPropertyValue('--ph-z')) || 1; r.style.setProperty('--ph-z', Math.max(.66, z * (c - over) / c).toFixed(3)); } };
      r.style.setProperty('--ph-pad', pad + 'px'); [0, 16, 60, 140, 300, 600, 1200].forEach(t => setTimeout(al, t)); requestAnimationFrame(al); }
    const inStudio''')
k = s.index('</head>')
Z = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) .im3r.stg.phh'
s = s[:k] + '<style>/* photohold */\n' + \
 Z + '{justify-content:flex-start!important;padding-top:var(--ph-pad,60px)!important;padding-bottom:0!important}' + Z + ' .stg-sheet{margin-top:0!important}\n' + \
 Z + ' .stg-ph{width:var(--ph-w)!important;height:var(--ph-h)!important;max-width:none!important;max-height:none!important;transform:none!important;animation:none!important;left:var(--ph-x,0)!important}' + \
 Z + ' .im3-cmp.im3-cmp.im3-cmp{width:100%!important;height:100%!important;max-width:none!important;aspect-ratio:auto!important;margin:0!important;border-radius:var(--ph-rad)!important;animation:none!important;transform:none!important}' + \
 Z + ' .im3-cmp img{object-fit:cover!important;object-position:var(--ph-op)!important;width:100%!important;height:100%!important}\n' + \
 Z + ' .im3-hold,' + Z + ' .stg-lbl{display:none!important}' + Z + ' .im3-card{zoom:var(--ph-z,1)}' + Z + ' .stg-tag{right:-6px!important}\n' + \
 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv .fv-card.live{isolation:isolate}html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv .fv-card.live .stg-glow{z-index:-1!important}html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv .fv-card.live .stg-ph{width:166px!important;height:166px!important}html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv .fv-card.live .stg-panel,html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv .fv-card.live .stl-how,html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv .fv-card.live .stl-top>:not(.stg-rib):not(.stg-ph):not(button){position:relative;z-index:2}html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv .fv-card.live .stg-ph .gm-md.s.ph{top:-6px!important;right:-34px!important;left:auto!important}html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv .fv-card.live .stl-fr,html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv .fv-card.live .stl-fr img{width:100%!important;height:100%!important;max-width:none!important;box-sizing:border-box}html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv .fv-card.live .oc-how{padding:4px 14px!important}html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv .fv-card.live .oc-hr{align-items:center!important;padding:8px 0!important}html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv .fv-card.live .oc-hr:first-child{border-top:0!important}\n</style>\n' + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('photohold ok')
