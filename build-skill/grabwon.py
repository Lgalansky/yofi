"""A won grab shows what you won (Dec 27, 00:18, user: "When you win a grab. It's not clear what you won. I see this pop after"). Runs last, after packbar.py.
usage: python3 grabwon.py in.html out.html
- After the scores land, the photo you won gets its own reveal: big photo, whose it was, what it pays and for how long.
- Photo Bank: after a grab the jar stays on show and keeps filling. Before, a "You won a photo" line took its place for 15 votes with a Collect button that emptied a part-full jar.
- The 2x pop says its coins come from the Photo Bank."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* grabwon */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("RV.fx.stage = 3; renderGalleries(); try { if (won) celebrateFx(); } catch (e) {} }, 4400); }",
  r"""RV.fx.stage = 3; renderGalleries(); try { if (won) celebrateFx(); } catch (e) {} if (won) setTimeout(() => { if (RV.fx && RV.fx.t === t && $('#panes').dataset.at === 'studio') wonPop(t, back); }, 1100); }, 4400); }
  /* grabwon */ function wonPop(t, back) { if ($('#coach').classList.contains('on')) return; const vote = () => { const b = document.querySelector('#studio .rv-res [data-vote]'); if (b) b.click(); else go('judge'); };
    window.__rgOk = Date.now() + 1500; celebrate({ src: t.src, score: '', title: back ? 'You won it back!' : 'You won a photo!', text: `<b class="gw-n">${esc(t.nm)}</b><span class="gw-f">${back ? 'Yours again, for good' : `from ${esc(rvName(t.h))}`}</span><span class="gw-p"><span><b>${COIN}+${cardRate(t.sc)}</b><small>every vote it gets</small></span><span><b>${back ? 'Yours' : '4 hours'}</b><small>${back ? 'to keep' : 'to earn with it'}</small></span></span>`, cta: 'Back to voting', onCta: vote, later: back ? '' : 'Grab another', onLater: () => { const b = document.querySelector('#studio .rv-res [data-done2]'); if (b && !back) b.click(); else vote(); } });
    const b = document.querySelector('#coach .crbox'); if (b) { b.classList.add('gwp'); b.querySelectorAll('.cr-crown,.cr-score').forEach(x => x.remove()); } }""")
# the jar is always the jar (Dec 27, 00:22, user: "Why can I collect and doesn't not fill the jar ??"): the reveal announces the photo, so the bank goes straight on filling, and Collect works only when it is full
R("fresh = p => !!p.card && (CF[p.id] == null ? ((CF[p.id] = S.votes || 0), true) : (S.votes || 0) - CF[p.id] < 15);", "fresh = () => false;")
R("gc: '', act: () => { try { jarCollect(); } catch (e) {} } };\n    if (n && fr)", "gc: '', act: () => { if (!jarFull()) { toast(`Your jar is still filling. Full in ${jarLeft()}.`); return; } try { jarCollect(); } catch (e) {} } };\n    if (n && fr)")
R("+${got.toLocaleString()} coins collected</span>`", "+${got.toLocaleString()} coins from your Photo Bank</span>`")
css = r'''
@ .gwp .cr-photo{position:relative;width:212px!important;height:212px!important;margin:14px auto 12px!important;padding:8px!important;box-sizing:border-box;border-radius:24px!important;background:linear-gradient(135deg,#FFF3B8,#FFC928 45%,#FFE58A 60%,#E79A0E)!important;box-shadow:0 0 34px 10px rgba(255,205,60,.6),0 10px 18px rgba(80,50,0,.3)!important;transform:rotate(-4deg);animation:gwIn .55s cubic-bezier(.2,1.5,.4,1)} @ .gwp .cr-photo img{display:block;width:100%!important;height:100%!important;object-fit:cover;border:0!important;border-radius:17px!important;box-shadow:none!important}
@ .gwp .gw-n{display:block;font:italic 900 30px/1.1 Fraunces,Georgia,serif!important;color:#8E2530!important} @ .gwp .gw-f{display:block;margin-top:4px;font:800 17px/1.2 "Nunito Sans",sans-serif;color:#2D4E86}
@ .gwp .gw-p{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:14px 0 0} @ .gwp .gw-p>span{padding:10px 4px 9px;border-radius:16px;background:#FFF;box-shadow:inset 0 0 0 2px #EBD9AE} @ .gwp .gw-p b{display:flex;align-items:center;justify-content:center;gap:5px;font:900 23px/1 Fraunces,Georgia,serif!important;color:#14213D!important} @ .gwp .gw-p small{display:block;margin-top:4px;font:800 14.5px/1.15 "Nunito Sans",sans-serif;color:#4A4038} @ .gwp .gw-p i{margin:0!important}
%k gwIn{from{transform:rotate(-16deg) scale(.4);opacity:0}}
%m (max-height:760px){ @ .gwp .cr-photo{width:176px!important;height:176px!important} }
%m (prefers-reduced-motion:reduce){ @ .gwp .cr-photo{animation:none} }
'''
css = css.replace('%k', '@keyframes').replace('%m', '@media').replace('@ .', 'html:is(#gwA,#gwB,#gwC,#gwD,#gwI,#gwJ,html) body:is(#gwE,#gwF,#gwG,#gwH,#gwK,#gwL,body) #coach .')
i = s.rfind('</body>'); s = s[:i] + '<style>/* grabwon css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('grabwon ok')
