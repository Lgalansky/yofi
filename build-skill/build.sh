set -e
Y=/home/user/yofi/build-skill
cd /tmp/claude-0/-home-user-yofi/c69be753-0b48-5242-b029-4f4be89f4655/scratchpad/sk/b
python3 $Y/shields.py j.html k.html
python3 $Y/cmpquick.py k.html l.html
python3 $Y/shieldfx.py l.html m.html
python3 $Y/tilefit.py m.html n.html
python3 $Y/jduel.py n.html o.html
python3 $Y/cmpjudge.py o.html p.html
python3 $Y/winback.py p.html q.html
python3 $Y/steal2.py q.html r.html
python3 $Y/awaypop.py r.html s.html
python3 $Y/polish2.py s.html t.html
python3 $Y/rules.py t.html u.html
python3 $Y/sdrace.py u.html v.html
python3 $Y/holdpop.py v.html w.html
python3 $Y/brandfix.py w.html x.html
python3 $Y/photoname.py x.html y.html
python3 $Y/shortcoins.py y.html z.html
python3 $Y/onboard.py z.html z2.html
python3 $Y/vgtint.py z2.html z3.html
python3 $Y/coinlist.py z3.html z4.html
python3 $Y/chestfix.py z4.html z5.html
python3 $Y/tileart.py z5.html z6.html
python3 $Y/goalicon.py z6.html z7.html
python3 $Y/platsafe.py z7.html z8.html
python3 $Y/payfit.py z8.html z9.html
python3 $Y/jpstars.py z9.html z10.html
python3 $Y/cardcta.py z10.html z11.html
python3 $Y/iconfit.py z11.html z12.html
python3 $Y/lockfmt.py z12.html z13.html
python3 $Y/newbjd.py z13.html z14.html
python3 $Y/tutorial.py z14.html z15.html
python3 $Y/rename.py z15.html z16.html
python3 $Y/catfix.py z16.html z17.html
python3 $Y/catcheck.py z17.html z18.html
python3 $Y/dupseed.py z18.html z19.html
python3 $Y/heldslot.py z19.html z20.html
python3 $Y/shieldtip.py z20.html z21.html
python3 $Y/samecat.py z21.html z22.html
python3 $Y/jptile.py z22.html z23.html
python3 $Y/gamesbtn.py z23.html z24.html
python3 $Y/livenow.py z24.html z25.html
python3 $Y/earncard.py z25.html z26.html
python3 $Y/stakelab.py z26.html z27.html
python3 $Y/capone.py z27.html z28.html
python3 $Y/duelpick.py z28.html ../live.html
cd ..
python3 - <<'EOF'
s=open('live.html').read();a='  shownGems = S.gems;\n})();\n})();'
s=s.replace(a,'window.__T = { sd: () => { try { return { rooms: sdRooms(), open: openSdRoom, mk: sdNew }; } catch (e) { return null; } }, S: () => S, save: () => save(), tile: k => vfTile(k), jp: (...a) => jpShow(...a), ss: o => stealSheet(o), lgx: () => lgxPaint(), paint: () => { try { paintWallet(); } catch (e) {} } };\n'+a);open('ltest.html','w').write(s)
EOF
echo built
