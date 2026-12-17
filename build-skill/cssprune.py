# Skill preview: remove styling that can never apply (Dec 17, user: "remove unused styling if not used").
# Rules are removed only when they cannot match anything, judged from the page itself:
#  1. The dark 18-24 look: every selector part that needs html.yg. The page always runs the cream look
#     (a later script fixes everyone's age group to 25-34, so setLook() removes "yg"); the <html> tag now
#     starts without "yg" too, so the first paint is already the cream look.
#  2. Selector parts that name a class or id that appears nowhere in the page's HTML or scripts (checked as a
#     whole word, plus built-up names such as `t-${...}` or 'im3-' + x, which keep every class with that prefix).
#     Classes inside :not(...) never count, because :not(.unused) matches everything.
#  3. @keyframes no remaining rule or script uses, and @media / @supports blocks left empty.
# A rule stays if any part of its selector list stays. Nothing else is rewritten.
# Usage: python3 build-skill/cssprune.py in.html out.html   (preview: last step, after smooth.py)
# Needs: pip install tinycss2
import sys, re
import tinycss2
src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* cssprune */' in s: sys.exit('cssprune already applied')

STYLE = re.compile(r'(<style[^>]*>)(.*?)(</style>)', re.S)
nocss = STYLE.sub(' ', s)
words = set(re.findall(r'[A-Za-z_][\w-]*', nocss))
# prefixes of names built in code: "t-${", 'im3-' +, "gx-" + ...
dyn = set(m.group(1) for m in re.finditer(r'([A-Za-z_][\w-]*-)(?:\$\{|[\'"`]\s*\+)', nocss))

def used(tok):
    if tok in words: return True
    return any(tok.startswith(p) for p in dyn)

def strip_not(sel):  # drop the contents of :not(...), nested brackets included
    out, i = [], 0
    while i < len(sel):
        if sel.startswith(':not(', i):
            d, j = 0, i + 4
            while j < len(sel):
                if sel[j] == '(': d += 1
                elif sel[j] == ')':
                    d -= 1
                    if d == 0: break
                j += 1
            i = j + 1; continue
        out.append(sel[i]); i += 1
    return ''.join(out)

def split_top(sel):  # split a selector list on commas outside brackets
    parts, d, cur = [], 0, ''
    for ch in sel:
        if ch in '([': d += 1
        elif ch in ')]': d -= 1
        if ch == ',' and d == 0: parts.append(cur); cur = ''
        else: cur += ch
    parts.append(cur); return parts

YG = re.compile(r'html\.yg(?![\w-])')
def keep_part(p):
    q = strip_not(p)
    q = re.sub(r'\[[^\]]*\]', '', q)          # attribute selectors: leave alone
    q = re.sub(r'url\([^)]*\)', '', q)
    if YG.search(q): return False
    for t in re.findall(r'[.#](-?[A-Za-z_][\w-]*)', q):
        if not used(t): return False
    return True

stats = {'rules': 0, 'dropped': 0, 'parts': 0, 'kf': 0}
def prune(nodes, top=True):
    res = []
    for n in nodes:
        if n.type == 'qualified-rule':
            stats['rules'] += 1
            pre = tinycss2.serialize(n.prelude)
            parts = split_top(pre)
            kept = [p for p in parts if keep_part(p)]
            stats['parts'] += len(parts) - len(kept)
            if not kept: stats['dropped'] += 1; continue
            if len(kept) != len(parts):
                n.prelude = tinycss2.parse_component_value_list(','.join(kept))
            res.append(n)
        elif n.type == 'at-rule' and n.lower_at_keyword in ('media', 'supports', 'container', 'layer') and n.content is not None:
            inner = prune(tinycss2.parse_rule_list(n.content, skip_whitespace=True, skip_comments=True), False)
            if not inner: continue
            n.content = tinycss2.parse_component_value_list(tinycss2.serialize(inner))
            res.append(n)
        elif n.type in ('whitespace', 'comment'):
            continue
        else:
            res.append(n)
    return res

blocks = []
def pass1(m):
    rules = tinycss2.parse_stylesheet(m.group(2), skip_whitespace=True, skip_comments=True)
    rules = prune(rules)
    blocks.append(rules)
    return m.group(1) + '\x00CSS%d\x00' % (len(blocks) - 1) + m.group(3)
s2 = STYLE.sub(pass1, s)

# keyframes: keep only names used by remaining CSS (outside @keyframes) or by scripts
def kf_name(n): return tinycss2.serialize(n.prelude).strip()
css_live = ' '.join(tinycss2.serialize([r for r in b if not (r.type == 'at-rule' and r.lower_at_keyword.endswith('keyframes'))]) for b in blocks)
live_words = set(re.findall(r'[A-Za-z_][\w-]*', css_live)) | words
for i, b in enumerate(blocks):
    nb = []
    for r in b:
        if r.type == 'at-rule' and r.lower_at_keyword.endswith('keyframes') and kf_name(r) not in live_words:
            stats['kf'] += 1; continue
        nb.append(r)
    blocks[i] = nb

before = sum(len(m.group(2)) for m in STYLE.finditer(s))
def put(m): return tinycss2.serialize(blocks[int(m.group(1))])
s2 = re.sub(r'\x00CSS(\d+)\x00', put, s2)
first = STYLE.search(s2); s2 = s2[:first.end(1)] + '/* cssprune */' + s2[first.end(1):]
assert s2.count('<html lang="en" class="yg">') <= 1
s2 = s2.replace('<html lang="en" class="yg">', '<html lang="en" data-theme="light">', 1)
after = sum(len(m.group(2)) for m in STYLE.finditer(s2))
open(out, 'w').write(s2)
print(f"cssprune: {stats['rules']} rules checked, {stats['dropped']} removed, {stats['parts']} selector parts trimmed, "
      f"{stats['kf']} keyframes removed; CSS {before // 1024} KB -> {after // 1024} KB -> {out}")
