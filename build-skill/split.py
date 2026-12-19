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
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(s)
print('split', n, 'script(s);', os.path.getsize(os.path.join(out, 'index.html')), 'bytes html')
