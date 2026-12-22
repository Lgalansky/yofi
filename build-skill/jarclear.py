# Skill preview (Dec 22, user signed off the video and mock-up: "make sure that button doesn't overlay the text"; "How do people even know
#  that's happened?"): collecting the Photo Bank jar now says clearly that 2x coins has started.
#  - Full jar card: "Milo earned / 90 coins" on two lines, so nothing runs under Collect.
#  - Coins fly from the jar (they came from the top-left corner), then one pop: "2x coins is on!", what was collected,
#    "Your next 20 votes pay double", blue "Start voting". It replaces the small dark message.
#  - While it runs, a gold strip sits under the vote photos: "2x coins · 19 votes left", with a bar that empties; at
#    the end it says "2x finished". Each vote's coins carry a "2x coins" label.
# Usage: python3 build-skill/jarclear.py in.html out.html   (preview: after duelend.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* jarclear */' in s: sys.exit('jarclear already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
i = s.index("function jarCollect() {"); a = "document.querySelector('#vgGoal .vg-cta')"; j = s.index(a, i); assert j - i < 200
s = s[:j] + "(document.querySelector('#eaCard .ea-go') || document.querySelector('#eaCard') || " + a + ") /* jarclear */" + s[j + len(a):]
R("const t = n ? `${w.nm} earned ${n} coin${n === 1 ? '' : 's'}` : `${w.nm} ${w.n === 1 ? 'is' : 'are'} earning`;\n    const sub = w.per ?",
  "const t = n ? (full ? `${w.nm} earned` : `${w.nm} earned ${n} coin${n === 1 ? '' : 's'}`) : `${w.nm} ${w.n === 1 ? 'is' : 'are'} earning`;\n    const sub = full ? `<span class=\"jc-n\">${n.toLocaleString()} coins</span>` : w.per ?")
R("const had = (S.vgJar || 0) > 0; const r = _jb.apply(this, arguments);", "const had = (S.vgJar || 0) > 0, got = Math.floor(S.vgJar || 0); const r = _jb.apply(this, arguments);")
R("if (!$('#coach').classList.contains('on')) toast('2× coins on your next 20 votes'); } catch (e) {} }, 2600); }",
  """} catch (e) {} }, 2600);
      S.boostMax = S.boostN; setTimeout(() => { try { if ($('#coach').classList.contains('on') || $('#sheet').classList.contains('on')) return;
        celebrate({ src: '', score: '', title: '2× coins is on!', text: `Your next <b>${S.boostN} votes</b> pay double.`, cta: 'Start voting', onCta: () => {} });
        const b = document.querySelector('#coach .crbox'); b.classList.add('jc-pop'); const cw = b.querySelector('.cr-crown'); if (cw) cw.remove();
        b.querySelector('.cr-photo').innerHTML = `<span class="jc-coin"><b>2×</b></span><span class="jc-got">+${got.toLocaleString()} coins collected</span>`; } catch (e) {} }, 1500); }""")
R("// collecting starts the next 3 hours", """/* jarclear: gold strip under the vote photos while 2x runs */
  let jcWas = 0, jcEnd = 0; setInterval(() => { try { const n = S.boostN || 0, jc = $('#jcard'); if (!jc) return; let e = $('#jcStrip'); if (jcWas > 0 && n === 0) jcEnd = Date.now() + 2600; jcWas = n;
    const on = n > 0 || Date.now() < jcEnd; if (!on) { if (e) e.remove(); return; }
    if (!e || e.previousElementSibling !== jc) { if (e) e.remove(); e = document.createElement('div'); e.id = 'jcStrip'; e.setAttribute('role', 'status'); jc.after(e); }
    const mx = Math.max(S.boostMax || 0, n, 1), h = n > 0 ? `<b><svg class="jc-bolt" viewBox="0 0 20 24" aria-hidden="true"><path d="M12 0 2 14h7l-2 10 11-15h-7z" fill="#2A5FDC"/></svg>2× coins</b><span>${n} vote${n === 1 ? '' : 's'} left</span><i><u style="width:${(n / mx * 100).toFixed(0)}%"></u></i>` : '<b>2× finished</b><span>Fill the jar for more</span>';
    if (e.dataset.h !== h) { e.innerHTML = h; e.dataset.h = h; } } catch (err) {} }, 200);
  // collecting starts the next 3 hours""")
R("b.calls.length > 1 ? `crowd pick${b.x2 ? ' ×2' : ''}` : ''); else _g(total, onCard[1]);", "b.x2 ? '2× coins' : b.calls.length > 1 ? 'crowd pick' : ''); else _g(total, onCard[1]);")
CSS = """<style>/* jarclear */
html body #shell #judge #eaCard .bjx small .jc-n{font:900 17px 'Nunito Sans',sans-serif;color:#8A5A00}
#jcStrip{position:relative;z-index:4;display:grid;grid-template-columns:auto auto;column-gap:10px;row-gap:6px;align-items:baseline;justify-content:center;width:fit-content;min-width:214px;margin:14px auto 0;padding:8px 18px 10px;border-radius:18px;background:linear-gradient(#FFE38A,#FFC93C 55%,#F2A818);color:#1A2A5A;box-shadow:inset 0 0 0 2px #E8A21A,0 0 0 3px #fff,0 8px 16px -6px rgba(120,75,0,.5)}
#jcStrip .jc-bolt{width:15px;height:18px;margin-right:6px;vertical-align:-2px}#jcStrip b{font:900 20px/1 Fraunces,Georgia,serif}#jcStrip span{font:900 16px/1 'Nunito Sans',sans-serif}
#jcStrip i{grid-column:1/-1;display:block;height:7px;border-radius:9px;background:rgba(120,75,0,.22);overflow:hidden}#jcStrip u{display:block;height:100%;border-radius:9px;background:#2A5FDC;transition:width .4s}
html body #coach .crbox.jc-pop .cr-photo{display:flex!important;flex-direction:column;align-items:center;gap:14px;width:auto!important;height:auto!important;background:none!important;box-shadow:none!important;border:0!important;transform:none!important;padding:0!important}
.jc-coin{display:grid;place-items:center;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle at 36% 28%,#FFF6C9,#FFD24A 48%,#E9A514);box-shadow:inset 0 0 0 7px #F6BE2C,inset 0 0 0 11px rgba(255,255,255,.45),0 9px 0 #B87A0A,0 20px 26px -10px rgba(90,55,0,.5)}
.jc-coin b{font:900 66px/1 Fraunces,Georgia,serif;color:#8A4E00;text-shadow:0 2px 0 rgba(255,255,255,.6)}
.jc-got{margin-top:8px;padding:6px 16px;border-radius:99px;background:#FBF1DF;box-shadow:inset 0 0 0 2px #EBD9B4;font:900 18px 'Nunito Sans',sans-serif;color:#14213D}
</style>
"""
k = s.rindex('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('jarclear ok')
