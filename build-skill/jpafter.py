# jpafter (Jan 2 2027, 08:41, Larry: "What about jackpot duel, it's similar to photo duel? It's not on missions" -> "Ok" to a mock-up). Runs after finowed.py.
#  A WON coin Photo Duel offers Best of Category with the photo that just won, in place of "Play for cash · win $1.70": "Now beat the best travel photo" / "Most stars share $366 tonight." / "Challenge · $1" / "Back to voting".
#  Only with a 70+ photo of your own in a jackpot category, and 18+. A lost or drawn duel, and every other duel, keep "Play for cash".
#  Photos uploaded for a Free Roll theme (Scenery, Love, Festive, Food) now count in their matching category (Nature, Family, Kitchen); before, they could not play any jackpot.
#  usage: python3 jpafter.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("/* losscash */ /* lostimprove */ if (!won && CASH", """/* jpafter */ if (won && !CASH && !JD && !free && !opt.revenge && !nx && !S.minor && U('.pen')) try { const p = (S.photos || []).find(x => x.id === mine.id), k = p && !p.card && !p.heldBy && p.s && p.s.total >= CFG.QUALIFY ? (JPC[p.cat] || (CATS8.includes(p.cat) ? p.cat : CAT_MAP[p.cat])) : '';
        if (k && k !== 'any') { const b = $('#gbCash'), pot = Math.round(lgS().jp[k] || 0); U('.pen').classList.add('jpa'); U('.pen p').insertAdjacentHTML('afterend', `<div class="jpa-l"><b>${lgHold(k).h === 'you' ? `Now defend your ${BC.nm(k)} trophy!` : `Now beat the best ${{ pets: 'pet', night: 'nature', food: 'kitchen', travel: 'travel', fitness: 'garden', selfie: 'family', style: 'home' }[k]} photo!`}</b><span>Most stars share <em>$${pot.toLocaleString('en-US')}</em> tonight.</span></div>`);
          U('.ppr').innerHTML = `<b class="jpa-w">You win! ${ICO()}+${AMT(prize)}</b>`; U('.pen h4').remove(); U('.pen p').remove();
          b.textContent = `Challenge · $${LG_FEE}`; b.onclick = () => { closeSheet(); S.jpPick = S.jpPick || {}; S.jpPick[k] = p.id; save(); setTimeout(() => { goCash(); lgCat(k); }, 280); }; } } catch (e) { console.error('jpafter', e); }
      /* losscash */ /* lostimprove */ if (!won && CASH""")
# photos uploaded for a Free Roll theme (Scenery, Love, Festive, Food) fit their matching jackpot category, as duels already match them (BATTLE_POOL)
R("const fitsTheme = (p, th) => !p.card && (th === 'any' || p.cat === th", "const JPC = { sscenery: 'night', slove: 'selfie', sfestive: 'selfie', sfood: 'food' }; const fitsTheme = (p, th) => !p.card && (th === 'any' || p.cat === th || JPC[p.cat] === th")
R("const mine = all.filter(p => p.cat === k).sort", "const mine = all.filter(p => p.cat === k || JPC[p.cat] === k).sort")
c = "html:is(#d2A,#d2B,#d2C,html) body:is(#d2D,#d2E,#d2F,body) #sheet#sheet #gb .pdu .pen.jpa "
i = s.rindex('</body>'); s = s[:i] + f"<style>/* jpafter */html body #sheet#sheet #gb .pdu .ppr .jpa-w{{display:inline-flex;align-items:center;gap:6px;font:900 25px/1.1 Fraunces,Georgia,serif!important;font-variation-settings:'opsz' 20;color:#0B1650;white-space:nowrap}}html body #sheet#sheet #gb .pdu .ppr .jpa-w :is(img,svg,i){{width:28px!important;height:28px!important;flex:none}}{c}.jpa-l{{margin:0 0 12px;text-align:center;color:#0B1650}}{c}.jpa-l b{{display:block;font:900 22px/1.15 Fraunces,Georgia,serif;font-variation-settings:'opsz' 20;letter-spacing:-.3px;white-space:nowrap}}{c}.jpa-l span{{display:block;margin-top:3px;font:800 18px/1.2 'Nunito Sans',sans-serif}}{c}.jpa-l em{{font-style:normal;font-weight:900;color:#1B7A42}}</style>\n" + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('jpafter ok')
