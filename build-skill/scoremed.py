"""One look for a photo's score everywhere: the medal (Jan 1, 12:37, Larry: "Make sure we keep consistency of score formatting"). Runs after awayone.py, before soundkit.py.
usage: python3 scoremed.py in.html out.html
- The rule: a photo's own score is always the rosette medal from My gallery (`window.__gxMed`): silver under 70, gold 70+, light blue 80+ (Diamond), purple 90+ (Elite).
- Was: navy pills (gallery strip, Pick your photo), navy circles (Photo Bank), a white pill (duels, challenges), gold-only medals and a plain circle (Improve).
- The big cut-stone medal on the glow-up screen is the same four colours, kept as the one celebration version.
- Not photo scores, so left alone: the 80 / 90 diamonds (levels to reach), percentages, and the gold lock with its matching plate on the Photo Grab bar (the live contest).
- New places: add the element to PLAIN below, or print `window.__gxMed(score)`."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* scoremed */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert 'window.__gxMed = ' in s
H = 'html:is(#ckA,#ckB,#ckC,#ckD,#ckE,#ckF,#ckG,html) body:is(#ckH,#ckI,#ckJ,#ckK,#ckL,#ckM,#ckN,body) '
css = r'''@.smed.smed.smed{position:absolute!important;display:block!important;box-sizing:border-box!important;width:var(--mw,40px)!important;height:auto!important;min-width:0!important;max-width:none!important;margin:0!important;padding:0!important;border:0!important;border-radius:0!important;background:none!important;box-shadow:none!important;transform:none!important;left:auto!important;top:auto!important;right:-7px!important;bottom:-9px!important;z-index:4!important;opacity:1;font-size:calc(var(--mw,40px)*.43)!important;line-height:1!important;letter-spacing:0!important;text-shadow:none!important;overflow:visible!important;animation:none!important}
@.smed::before{display:none!important}@.smed::after{display:none!important}
@.smed .gx-m.gx-m.gx-m{position:relative!important;display:block!important;left:0!important;right:auto!important;top:0!important;bottom:auto!important;width:100%!important;height:auto!important;margin:0!important;font-size:1em!important;filter:drop-shadow(0 2px 3px rgba(20,20,40,.35))}@.smed .gx-m.gx-m svg{display:block!important;position:static!important;width:100%!important;height:auto!important;transform:none!important}
@.smed .gx-m.gx-m.gx-m b{position:absolute!important;left:0!important;right:0!important;top:0!important;bottom:auto!important;width:auto!important;height:auto!important;min-width:0!important;aspect-ratio:1!important;margin:0!important;padding:0!important;border:0!important;border-radius:0!important;transform:none!important;display:grid!important;place-items:center!important;background:none!important;box-shadow:none!important;font:900 1em/1 Fraunces,Georgia,serif!important;letter-spacing:0!important;color:#07123F!important;-webkit-text-stroke:0!important}
@.du2-sc.smed.smed.smed{--mw:50px;left:5px!important;right:auto!important;top:5px!important;bottom:auto!important}@.dx-sc.smed.smed.smed{--mw:46px;right:6px!important;top:6px!important;bottom:auto!important}
@.hs-c>.smed.smed.smed{--mw:42px}@.gx-t .smed.smed.smed{--mw:40px;right:-3px!important;bottom:-5px!important}@.pn-im .smed.smed.smed{--mw:38px}@.cr-score.smed.smed.smed{--mw:66px;right:-14px!important;bottom:-16px!important}@.rh-sc.smed.smed.smed{--mw:58px}@.unl-sc.smed.smed.smed{--mw:58px}
@.im3-tgt.smed.smed.smed{--mw:38px;position:relative!important;display:inline-block!important;right:auto!important;bottom:auto!important;margin:0 2px 0 7px!important;vertical-align:middle!important}
@.gu-old.smed.smed.smed{--mw:58px;right:calc(50% + 88px)!important;top:17px!important;bottom:auto!important}
@.imk-m.smlv{position:relative;background:none!important}@.imk-m.smlv>svg:not(.smsv){display:none!important}@.imk-m.smlv>img{display:none!important}@.imk-m.smlv::before{display:none!important}@.imk-m.smlv::after{display:none!important}@.imk-m.smlv>.smsv{position:absolute!important;left:0;top:0;width:100%!important;height:auto!important;display:block!important;overflow:visible}@.imk-m.smlv>b{position:absolute!important;left:0!important;right:0!important;top:0!important;width:auto!important;aspect-ratio:1;height:auto!important;display:grid!important;place-items:center!important;margin:0!important;color:#07123F!important;z-index:1}'''.replace('@', H)
js = r'''<script>/* scoremed */ (() => {
  const PLAIN = '.gx-t>button>b,.hs-c>b,.pn-im>i,.du2-sc,.dx-sc,.rh-sc,.unl-sc,.cr-score,.im3-tgt,.gu-old', num = t => { t = (t || '').trim(); return /^\d{2}$/.test(t) ? +t : 0; };
  const run = () => { const M = window.__gxMed; if (!M) return; document.querySelectorAll(PLAIN).forEach(e => { const v = num(e.textContent); if (!v) { if (e.classList.contains('smed')) e.classList.remove('smed'); return; } if (e.dataset.smv === String(v) && e.querySelector('.gx-m')) return; e.dataset.smv = v; e.classList.add('smed'); e.innerHTML = M(v); });
    // Improve: the number counts up in place, so its own element stays and only the medal behind it changes
    document.querySelectorAll('.imk-m').forEach(e => { const b = e.querySelector('b'), v = num(b && b.textContent); if (!v || (e.dataset.smv === String(v) && e.querySelector('.smsv'))) return; e.dataset.smv = v; const o = e.querySelector('.smsv'); if (o) o.remove(); const t = document.createElement('template'); t.innerHTML = M(v); const g = t.content.querySelector('svg'); g.classList.add('smsv'); e.insertBefore(g, e.firstChild); e.classList.add('smlv'); }); };
  let on = 0; const mo = new MutationObserver(() => { if (on) return; on = 1; try { run(); } catch (e) {} mo.takeRecords(); on = 0; }); mo.observe(document.body, { childList: true, subtree: true, characterData: true }); run();
})();</script>'''
i = s.rfind('</body>'); s = s[:i] + '<style>/* scoremed css */' + css + '</style>\n' + js + '\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('scoremed ok')
