# golive (Jan 1 2027, 19:00, Larry: "Push live"): makes the live page from the Skill preview. Run only on "push live".
#  usage: python3 golive.py preview.html ../index.html   (then split.py ../index.html <folder> and update "Yofi - Skill" with its three files,
#  keeping the preview's capability: sample with images)
#  Takes out everything that is only for testing: the "Test: next day" button and its clock (nextstart.py), and the "Test: ..." buttons in Settings.
import sys, re
s = open(sys.argv[1], encoding='utf8').read()
def cut(a, b, keep_b=True):
    global s
    assert s.count(a) == 1, (s.count(a), a); i = s.index(a); j = s.index(b, i); s = s[:i] + s[j if keep_b else j + len(b):]
cut("<script>/* nextstart */(() => {", "})();</script>", False)
cut("/* nextstart */ { const CS", "/* shieldcoin */ const HIT_MAX")
s, n = re.subn(r'(<button class="btn quiet block" id="m\w+")(>)Test: [^<]*(</button>)', r'\1 hidden style="display:none!important"\2\3', s); assert n >= 10, n
assert s.count('<title>Yofi - Skill (Preview)') == 1; s = s.replace('<title>Yofi - Skill (Preview)', '<title>Yofi - Skill')
for x in ('nextstart', '__ndSave', '__ndNext', '__ndAll', 'yofi.nd.bak', 'Test: next day'): assert x not in s, x
open(sys.argv[2], 'w', encoding='utf8').write(s); print('golive ok,', n, 'test buttons out;', 'left:', sorted(set(re.findall(r'Test: [^<\'"`]{2,40}', s))))
