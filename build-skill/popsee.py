"""Pop-ups show over Improve again (Dec 30, 19:04, Larry: "Once again the not enough coins pop did not come up as I clicked improve"). Runs last, after grabclear.py.
usage: python3 popsee.py in.html out.html
improveone.py made Improve fill the screen by hiding everything beside the panes, and that also hid every pop-up, sheet and toast. The "285 coins to go!" pop opened but could not be seen. Now only the bars and floating buttons hide.
When testing pop-ups, check what is on top (elementFromPoint), not only that the text is in the page."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* popsee */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
a = '#studio .im3.sti:not(.im3r))>:not(#panes){display:none!important}'
assert s.count(a) == 1, s.count(a)
s = s.replace(a, '#studio .im3.sti:not(.im3r))>:not(:is(#panes,#coach,#dp,#pp,#sheet,#scrim,#flow,#battle,#lv,#ceg,#toast,#stgHost,.jb-pop,.gm-pop)){display:none!important}/* popsee */')
open(sys.argv[2], 'w', encoding='utf8').write(s); print('popsee ok')
