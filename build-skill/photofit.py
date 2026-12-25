"""Improve and glow-up: the frame fits the photo, and one solid blue bar (Dec 25, 13:28, user: "The photo side space should not be there / The green part of progress bar makes no sense"; 13:40 picked mock-up "B": whole photo). Runs last, after lastspin.py.
usage: python3 photofit.py in.html out.html
- No blurred sides: the frame takes the photo's own shape, nothing is trimmed, centred. Tall photos use the spare height; wide ones the full width.
- The glow-up screen copies the Improve frame (photohold), so the photo stays the same size and place.
- Narrow frames say "Compare" instead of "Hold to compare" so it fits beside Crop; very narrow ones show Crop as an icon.
- Progress bar: no green. Improve shows the score now; the glow-up fills in blue from the old score to the new one."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* photofit */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
L = '<span class="pf-l">Hold to </span><span class="pf-c">compare</span>'
R('<button class="im3-hold" id="i3Hold"><i class="im3-hic">‹|›</i>Hold to compare</button>', '<button class="im3-hold" id="i3Hold"><i class="im3-hic">‹|›</i>' + L + '</button>')
R("h.innerHTML = raw ? 'Before' : '<i class=\"im3-hic\">‹|›</i>Hold to compare'", "h.innerHTML = raw ? 'Before' : '<i class=\"im3-hic\">‹|›</i>" + L + "'")
R('stroke-linecap="round" stroke-linejoin="round"/></svg>Crop</button>', 'stroke-linecap="round" stroke-linejoin="round"/></svg><span class="pf-x">Crop</span></button>')
J = r"""<script>/* photofit */
(() => {
  const AR = new Map(), key = u => u.length + u.slice(-90);
  const fit = ph => {
    const im = ph.querySelector('#i3Img'), box = ph.parentElement; if (!im || !box) return;
    const k = key(im.src); let a = im.naturalWidth ? im.naturalWidth / im.naturalHeight : AR.get(k);
    if (!a) { im.addEventListener('load', () => fit(ph), { once: true }); return; }
    AR.set(k, a); a = Math.max(.5, Math.min(2.4, a));
    const cs = getComputedStyle(box), W = box.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight); if (W < 80) return;
    const set = H => { const w = Math.min(W, H * a); ph.style.setProperty('--pf-w', w.toFixed(1) + 'px'); ph.style.setProperty('--pf-h', (w / a).toFixed(1) + 'px'); ph.classList.toggle('pf-n', w < 260); ph.classList.toggle('pf-s', w < 190); };
    let H = Math.max(190, Math.min(300, 280 - (820 - innerHeight) * .66)); set(H); ph.classList.add('pf');
    const ft = box.querySelector('.im3-foot'), over = ft ? ft.getBoundingClientRect().bottom + 14 - innerHeight : 0;
    if (over > 0 && over < 120 && !ph.dataset.pfo) { ph.dataset.pfo = 1; set(Math.max(170, H - over)); }
  };
  const scan = () => document.querySelectorAll('.im3:not(.im3r) .im3-ph:not(.pf)').forEach(fit);
  new MutationObserver(scan).observe(document.documentElement, { childList: true, subtree: true });
  addEventListener('resize', () => document.querySelectorAll('.im3-ph.pf').forEach(p => { delete p.dataset.pfo; fit(p); }));
})();
</script>
"""
P = 'html:is(#pfA,#pfB,#pfC,#pfD,#pfE,#pfF,#pfG,#pfH,html) body:is(#pfI,#pfJ,#pfK,#pfL,#pfM,#pfN,#pfO,#pfP,body)'
C = """
@ .im3.im3 .im3-ph .i3bg{display:none!important}
@ .im3.im3:not(.im3r) .im3-ph.pf{width:var(--pf-w)!important;height:var(--pf-h)!important;min-width:0!important;max-width:none!important;max-height:none!important;aspect-ratio:auto!important;margin-left:auto!important;margin-right:auto!important;align-self:center!important;flex:none!important;background:none!important}
@ .im3.im3:not(.im3r) .im3-ph.pf #i3Img{object-fit:cover!important}
@ .im3.im3r .im3-cmp.i3w.i3w{background:none!important}
@ .im3.im3r .im3-cmp.i3w.i3w::before,@ .im3.im3r .im3-cmp.i3w.i3w::after{display:none!important}
@ .im3.im3r .im3-cmp.i3w.i3w>img{object-fit:cover!important}
@ .im3 .im3-ph.pf-n .pf-l{display:none!important} @ .im3 .im3-ph.pf-n .pf-c{display:inline-block} @ .im3 .im3-ph.pf-n .pf-c::first-letter{text-transform:uppercase}
@ .im3 .im3-ph.pf-n .im3-hold{padding:6px 11px!important;min-width:0!important;width:auto!important}
@ .im3 .im3-ph.pf-n .i3crop{padding:0 11px!important}
@ .im3 .im3-ph.pf-s .pf-x{display:none!important}
@ .im3 .im3-ph.pf-n .im3-step{white-space:normal!important;width:max-content!important;max-width:88%!important;line-height:1.15!important;text-align:center}
@ .im3-bar s{display:none!important}
@ .stg-bar s{box-sizing:content-box!important;margin-left:-16px!important;padding-left:16px!important;background:linear-gradient(#5B92FF,#2A5FDC 55%,#1C45B5)!important;border-radius:0 99px 99px 0!important}
""".replace('@ ', P + ' ')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* photofit css */' + C + '</style>\n' + J + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('photofit ok')
