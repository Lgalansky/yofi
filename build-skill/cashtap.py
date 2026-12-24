"""Start page: "real cash" in the headline is tappable (Dec 24, user: "Make sure real cash text clickable on start"). Runs last, after gallery.py.
usage: python3 cashtap.py in.html out.html
It does the same as "Enter a photo for free", also while the app is still loading."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* cashtap */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
a = "window.__fwGo = t => {"; assert s.count(a) == 1
s = s.replace(a, """/* cashtap */ { const hc = () => document.querySelector('#landing .hh-c'), tag = () => { const e = hc(); if (e && !e.hasAttribute('role')) { e.setAttribute('role', 'button'); e.tabIndex = 0; e.setAttribute('aria-label', 'real cash, enter a photo for free'); } };
    tag(); let k = 0; const iv = setInterval(() => { tag(); if (++k > 40) clearInterval(iv); }, 250);
    document.addEventListener('click', e => { if (e.target.closest && e.target.closest('#landing .hh-c')) { e.preventDefault(); const b = document.querySelector('#landing .hh-go'); if (b) b.click(); else window.__fwGo(); } });
    document.addEventListener('keydown', e => { if ((e.key === 'Enter' || e.key === ' ') && e.target.closest && e.target.closest('#landing .hh-c')) { e.preventDefault(); e.target.click(); } }); }
  window.__fwGo = t => {""")
i = s.index('</head>'); s = s[:i] + '<style>html body #landing .hh-c{position:relative;z-index:3;cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent}html body #landing .hh-c::before{content:"";position:absolute;inset:-6px -12px -12px}html body #landing .hh-c:active{opacity:.6}</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('cashtap ok')
