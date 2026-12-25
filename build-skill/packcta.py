"""Card pack leads to the collection (Dec 25, 14:50, user: "When you on a pack you should have CTA to take you to see our collection", "Yes" to the mock-up). Runs after photofit.py.
usage: python3 packcta.py in.html out.html
- After the cards flip, "See my collection" is the main button and "Keep voting" the link. If a rival can trade or the set is complete, that stays the main button and "See my collection" is the link.
- The collection opens with the pack's new cards glowing and tagged "New" for a few seconds.
- "Album" reads "collection" (or "set") in the card texts players see."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* packcta */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("btn.textContent = full ? `Collect ${REWARD} coins` : tr ? `Trade with ${esc(rvName(o.h))}` : 'Keep voting';", "/* packcta */ btn.textContent = full ? `Collect ${REWARD} coins` : tr ? `Trade with ${esc(rvName(o.h))}` : 'See my collection';")
R("lk.textContent = tr && !full ? 'Keep voting' : 'See my album';", "lk.textContent = full || tr ? 'See my collection' : 'Keep voting';")
R("const vote = () => { close(); try { go('judge'); } catch (e) {} };\n          btn.onclick", "const vote = () => { close(); try { go('judge'); } catch (e) {} }, see = () => { NW = res.filter(r => r[1] === 'New').map(r => r[0]); close(); openAlbum(); clearTimeout(NWt); NWt = setTimeout(() => { NW = []; document.querySelectorAll('.al-c.nw').forEach(c => { c.classList.remove('nw'); const t = c.querySelector('.al-nw'); if (t) t.remove(); }); }, 6000); };\n          btn.onclick")
R("else vote(); }; lk.onclick = tr && !full ? vote : () => { close(); openAlbum(); }; };", "else see(); }; lk.onclick = full || tr ? see : vote; };")
R("  function openAlbum() { try { window.__rvOpen('album'); } catch (e) {} }", "  let NW = [], NWt = 0;\n  function openAlbum() { try { window.__rvOpen('album'); } catch (e) {} }")
R("(have(id) ? `<span class=\"al-c got\">${", "(have(id) ? `<span class=\"al-c got${NW.includes(id) ? ' nw' : ''}\">${NW.includes(id) ? '<em class=\"al-nw\">New</em>' : ''}${")
R('<p class="al-t">Two cards for your album</p>', '<p class="al-t">Two cards for your collection</p>')
R('style="visibility:hidden">See my album</button>', 'style="visibility:hidden">Keep voting</button>')
R('added to your album`', 'added to your collection`')
R("a pack of cards for your album.'", "a pack of cards for your collection.'")
R('data-see>See album<', 'data-see>See my collection<', 2)
for a, b in (('Album complete!', 'Set complete!'), ('>Album complete ·', '>Set complete ·')):
    assert s.count(a), a; s = s.replace(a, b)
P = 'html:is(#pcA,#pcB,#pcC,#pcD,#pcE,#pcF,html) body:is(#pcG,#pcH,#pcI,#pcJ,#pcK,#pcL,body)'
C = """
@ .al-c.nw{position:relative!important;z-index:2;animation:pcGlow .7s ease-in-out infinite alternate}
@ .al-c .al-nw{position:absolute;z-index:4;left:50%;top:-10px;transform:translateX(-50%);padding:3px 10px;border-radius:9px;background:linear-gradient(#3C64A8,#22447F);box-shadow:0 2px 0 #142F6E;color:#fff;font:900 12px/1.2 "Nunito Sans",sans-serif;white-space:nowrap}
%k pcGlow{from{box-shadow:0 0 0 2px #fff,0 0 8px 3px #FFE27A}to{box-shadow:0 0 0 3px #FFE27A,0 0 22px 9px #FFD23F;transform:scale(1.04)}}
%m (prefers-reduced-motion:reduce){ @ .al-c.nw{animation:none;box-shadow:0 0 0 3px #FFE27A,0 0 18px 7px #FFD23F} }
""".replace('@ ', P + ' ').replace('%m', '@media').replace('%k', '@keyframes')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* packcta css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('packcta ok')
