# split (Dec 20): on the user's iPhone the preview's main app script (one ~6.7 MB inline <script>) never ran, while
#  small inline scripts did. For publishing, inline scripts over 1 MB move to their own .js files next to the page,
#  loaded in the same place and order with <script src>. Usage: python3 split.py preview.html outdir
import sys, re, os
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
s = open(src, encoding='utf-8').read(); n = 0
def rep(m):
    global n
    attr, body = m.group(1), m.group(2)
    if len(body) < 1_000_000 or 'src=' in attr: return m.group(0)
    n += 1; name = f'app{n}.js'
    open(os.path.join(out, name), 'w', encoding='utf-8').write(body)
    return f'<script{attr} src="{name}"></script>'
s = re.sub(r'<script([^>]*)>(.*?)</script>', rep, s, flags=re.S)
# styles after the big script move in front of it, in the same order, so the start page is styled while it downloads (Dec 30)
k = s.find(f'<script src="app{n}.js">') if n else -1
if k > 0:
    head, tail = s[:k], s[k:]; css = []
    # skip scripts, so a "<style>" inside a script's text is left alone
    tail = re.sub(r'<script[^>]*>.*?</script>|<style[^>]*>.*?</style>', lambda m: (css.append(m.group(0)) or '') if m.group(0).startswith('<style') else m.group(0), tail, flags=re.S)
    # and the start page's own two scripts (layout and tagline), so the finished page shows straight away
    js = []
    for tag in ('/* startpick */', '/* siteclean */'):
        m = [m for m in re.finditer(r'<script>(.*?)</script>', tail, re.S) if m.group(1).lstrip().startswith(tag)]
        assert len(m) == 1, (tag, len(m)); js.append(m[0].group(0)); tail = tail[:m[0].start()] + tail[m[0].end():]
    js.append("<script>if (document.querySelector('#landing .lnp-on')) document.documentElement.classList.remove('fv-boot');</script>")
    s = head + ''.join(css) + ''.join(js) + tail; print('moved', len(css), 'styles,', len(js), 'scripts')
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(s)
print('split', n, 'script(s);', os.path.getsize(os.path.join(out, 'index.html')), 'bytes html')
