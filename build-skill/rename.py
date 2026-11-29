# Skill preview: "steal" is renamed "capture" in everything the player sees (user decision A).
#  Beat a rival's score and their photo joins your gallery: "Capture a card", "Leo captured Milo!",
#  "Captured cards", "🛡 blocks one capture", "📸 Capturing…" (the 🦝 thief emoji becomes 📸).
#  Done on the rendered text (text, button labels, alt / aria-label / title), so code names such as stealSheet,
#  kind 'steal' and CSS classes keep working. The photo report reason "Not their photo (stolen or copied)" is
#  about real photo theft and keeps its wording.
#  The Steal tile art is relettered CAPTURE (assets/capture.jpg; the STEAL version is kept as steal_v2.jpg).
# Usage: python3 build-skill/rename.py in.html out.html  (run after tutorial.py)
import sys, os, re, base64
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
cap = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(A, 'capture.jpg'), 'rb').read()).decode()
m = set(re.findall(r"\bST_IMG = '(data:image/jpeg;base64,[A-Za-z0-9+/=]+)'", s)); assert m
for x in m: s = s.replace(x, cap)
JS = r'''
// ---- "steal" reads "capture" everywhere the player looks ----
(() => { const RN = [[/\bSTOLEN\b/g, 'CAPTURED'], [/\bSTEALING\b/g, 'CAPTURING'], [/\bSTEAL\b/g, 'CAPTURE'], [/\bStealing\b/g, 'Capturing'], [/\bstealing\b/g, 'capturing'], [/\bStealers?\b/g, 'Rival'], [/\bstealers?\b/g, 'rival'],
    [/\bSteals\b/g, 'Captures'], [/\bsteals\b/g, 'captures'], [/\bSteal\b/g, 'Capture'], [/\bsteal\b/g, 'capture'], [/\bStolen\b/g, 'Captured'], [/\bstolen\b/g, 'captured'], [/\bStole\b/g, 'Captured'], [/\bstole\b/g, 'captured'], [/🦝/g, '📸']];
  const KEEP = /stolen or copied/i, HIT = /steal|stole|🦝/i;
  const fix = t => { if (!t || !HIT.test(t) || KEEP.test(t)) return t; let o = t; for (const [a, b] of RN) o = o.replace(a, b); return o; };
  const attrs = ['alt', 'aria-label', 'title', 'placeholder'];
  const walk = root => { if (!root) return;
    if (root.nodeType === 3) { const v = fix(root.nodeValue); if (v !== root.nodeValue) root.nodeValue = v; return; }
    if (root.nodeType !== 1 || root.tagName === 'SCRIPT' || root.tagName === 'STYLE' || root.tagName === 'TEXTAREA') return;
    for (const a of attrs) { const v = root.getAttribute && root.getAttribute(a); if (v && HIT.test(v)) { const w = fix(v); if (w !== v) root.setAttribute(a, w); } }
    const tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT); let n;
    while ((n = tw.nextNode())) { if (n.nodeType === 3) { if (HIT.test(n.nodeValue)) { const v = fix(n.nodeValue); if (v !== n.nodeValue) n.nodeValue = v; } }
      else if (n.tagName !== 'SCRIPT' && n.tagName !== 'STYLE') for (const a of attrs) { const v = n.getAttribute(a); if (v && HIT.test(v)) { const w = fix(v); if (w !== v) n.setAttribute(a, w); } } } };
  walk(document.body);
  new MutationObserver(ms => { for (const m of ms) { if (m.type === 'characterData') walk(m.target); else if (m.type === 'attributes') walk(m.target); else m.addedNodes.forEach(walk); } })
    .observe(document.body, { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: attrs });
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
s = s.replace(a, JS + a)
open(p, 'w').write(s); print('rename ok')
