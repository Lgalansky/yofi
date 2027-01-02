# How the Skill app (index.html) is built

The Skill app is generated from `skill-base.html` (the older single-look Skill app) by these scripts, run in order:

1. `ca50.py` – light theme, categories, gentler words, landing hero
2. `ff.py` – Fall Fair palette and fonts, blue ribbon, stars and coins, age and interest sign-up (uses `words.py` and `cssfix.py`)
3. `more.py` – landing sections, reviews, quick answers, colour fixes, tickets panel
4. `combine.py` – one app with two looks: 18 to 24 get the original dark Yofi, 25+ get Fall Fair; Skill save (`yofi.proto.v1`)
5. `simplify.py` – simpler Vote page, energy and loot boxes, coin swap for a Freeroll ticket (1 an hour), Freerolls in the tournament schedule, new-category bonus

The scripts use absolute paths from the session they were written in: update `d=` at the top of each before re-running. The output of step 5 (`yofi-simple.html`) is the Skill preview; for live, copy it to `index.html` with the title "Yofi - Skill".

## Real Money build

The horse-racing features (Podium Pick, the instant 1 v 1 Podium Pick, hourly races, heats, My stable) live in `racing.py` and are only for Real Money. `simplify.py` runs them when the build is started with `YOFI_BUILD=real`:

```bash
YOFI_BUILD=real python3 simplify.py
```

The Skill build (no `YOFI_BUILD`) leaves them out.

Then `realmoney.py` turns that output into Yofi - Real Money (`yofi-real.html`): its own saved data (`yofi.real.v1`), the "Real money" badge, mystery tournaments (a spin sets the winner's prize) and shared prizes on big spins. Copy `yofi-real.html` to `index.html` on the `real-money` branch.

```bash
python3 combine.py
```

```bash
YOFI_BUILD=real python3 simplify.py
```

```bash
python3 realmoney.py
```

Then `rmrace.py` adds the horse-racing game to `yofi-real.html`: 9-runner hourly race with bets ($1–$20, paid by stake), a perfect 1-2-3 jackpot, a free $1 bet for coin players (500 coins), qualification gates every 10 votes (pick 3 of 5, free with a $1 real version), and fewer voting pops.

```bash
python3 rmrace.py
```

Finally `rmshow.py` swaps racing and betting words for dog-show words (Best in Show, group judging, entries, rosettes, exhibitors, show catalogue, my show entries).

```bash
python3 rmshow.py
```

Then `rmv2.py`: Best in Show with 6 finalists (3 groups, top 2 go through) and big photos, only Pets / Nature & landscapes / Garden & flowers / Food shows (Food waits for sample photos), the group judging prize table, entering a photo costs 200 coins (first free), cash prizes for exhibitors, and the My show tab.

```bash
python3 rmv2.py
```

Then `rmv3.py`: shows whether you are a coin or real money player (account menu and My show) with a testing switch, a Friends pop to challenge friends (coins for coin players, real money for cash players), and friend challenges paid straight away with no club pot or blue ribbon.

```bash
python3 rmv3.py
```

Then `rmv4.py`: group judging is called Qualifiers ("Qualifiers · 3pm Pets"), the Lock in button is always active, and qualifier results no longer offer "Enter the Best in Show".

```bash
python3 rmv4.py
```

Then `rmv5.py`: a free qualifier for cash players too (with the $1 real upsell), and the owner of the 1st place photo in a qualifier gets 10% of its real entries.

```bash
python3 rmv5.py
```

Then `rmv6.py`: a creator earnings ledger (every qualifier win and Best in Show place, with photo, show, time and amount) on My show, in an earnings pop, and per photo.
Then `rmv7.py`: names. The 3-of-5 voting rounds are Qualifiers, the hourly 6-photo show is the Final (the knockout tournament keeps "Best in Show" for its last round), and My show is now Gallery.
Then `rmv8.py`: photo entries are free (3 photos in play, 3 qualifier tries each, an extra spot for every 20 votes, bank up to 3), and the free $1 Final entry costs 250 coins with a progress bar on the Vote screen for coin players.
Then `rmv9.py`: entering a photo costs 100 coins (first one free), and 250 coins buys a free $1 qualifier (pick 3 of 5, cash prizes), max 2 per hour. This replaces the free $1 Final entry.
Then `rmv10.py`: coin players asked to add a category photo see coin challenges, not the cash blue ribbon pot.
Then `rmv11.py`: no "Touch up a photo" row in the coins menu, and the coin challenge costs 100 coins (win 200).
Then `rmv12.py`: the agreed loop. Qualifiers are free-only (no paid fixed-payout version); photos enter free at 70+ (touch up with coins); 250 coins buys a free $1 Final pick, 2 an hour; the Final pool splits 78% top pickers, 10% finalists' creators, 12% Yofi; fixed $25 perfect bonus; coin players see coin games, depositors cash games; "Final pick" wording.
Then `rmv13.py`: design pass from the mock-ups: qualifier pick (Predict the top 3, prize chips, 1st/2nd/3rd slots), qualifier result (crowd's top 3 vs your picks with labels), Finalists card (big prize pool, countdown, Explore the finalists).
Then `rmv14.py`: newbie flow shows the core loop: when a photo reaches 70+, "Ready to compete!" enters it in the qualifiers (free) instead of offering a free first coin challenge.
Then `rmv15.py`: vote-first tutorial. Landing leads with "Start voting · free"; new players open on Vote; first qualifier after 5 votes (qualifiers no longer need a photo); first Final pick free; the first Final result offers "Get your own photo in a Final"; a player's first photo enters a qualifier free without needing 70+.
Then `rmv16.py`: "Next Finals" strip (time and category of the next 3 Finals) on the landing page, the end-of-tutorial card and Gallery; the first-photo pop names the Final it's going for; "Add a photo" opens the next Final's category.
Then `rmv17.py`: landing page category tiles are the Final categories (Pets, Nature & landscapes, Garden & flowers), each with its next Final time and prize pool, in time order.
Then `rmv18.py`: landing (no "Free to start"; Start voting / Enter with your own photo and win the prize / Watch the hourly Final live; next 6 Finals in a sideways row); no interest picker; category picker shows only Final categories; every upload is asked for a name; vote cards show photo names; first photo gets 150 coins and, once improved, goes straight into the next Final in its category; Final pick shows photo name, @username and 🔥 popularity; no real-money button for coin players on the pick screen.
Then `rmv19.py`: landing page redesign from the mock-up (headline, 1st/2nd/3rd podium, Earn a free pick, Enter your photo, Meet the contenders cards with prize pools and times, Watch the hourly Final).
Then `rmv20.py`: new-photo flow fixes: Enter your photo asks the Final category instead of guessing; name and first-photo prompts can show over the touch-up screen; the 150 coins are the sign-up welcome bonus (no double gift); first photo's status says "Touch up to go straight to the Final"; no Skill "first challenge free" pop for it; landing "How it works" (upload, improve to qualify, pick the top 3 of 6).
Then `rmv21.py`: landing page = the "PhotoPicks" mock-up (title, podium, Judge photos section, Your photo could win the Final with 3 coloured step cards, Enter your photo, Meet the contenders).
Then `rmv22.py`: Real Money is branded PhotoPicks everywhere players see it (logo, page title, text, invite links); landing heading "Pick the winning photos. Win real cash."; smaller header logo so the header fits.
Then `rmv23.py`: PhotoPicks logo in a handwritten script (Pacifico), maroon, smaller, top left on the landing page and in the app header.
Then `rmv24.py`: "Enter your photo" / "Add a photo" / Gallery "Enter a new photo" first open a "Choose your Final" page (categories with next Final time and prize pool); tapping one opens the photo picker for that category.
Then `rmv25.py`: no free-pick bar on the Vote screen; coins menu row reads "Free Final pick" (no $1).
Then `rmv26.py`: qualifier "Coming up" item and pops say "Upcoming qualifier" (no time) with a ⚖️ scales icon.
Then `rmv27.py`: coins menu adds Quick Sprint (100 coins, win 160) next to Coin challenge and drops "Enter a photo"; a photo never goes straight into the Final: once the first photo improves it enters the qualifiers for its category's next Final.
Then `rmv28.py`: new players' judging has no qualifiers; Coming up shows "Free Final pick · in 15 votes" and the free pick opens after 15 votes; qualifiers start once it's used.
Then `rmv29.py`: "You've got N coins!" nudge offers the free Final pick first (250+ coins, pick left this hour); Quick Sprint idea has a photo.
Then `rmv30.py`: after every Final result (when you have no photo in play) an "Enter your own photo" card to qualify for an upcoming Final; Final picks cost $2 / $5 / $10 / $20 / $50, and the free pick is a free $2 pick.
Then `rmv31.py`: all Final prize money comes from the pool (no fixed $10/$5/$2; creators share 10% by place); the Final result shows the pool, what the top pickers shared, the creators' 10%, and how far you were from cash.
Then `rmv32.py`: Final picks pay by score, not rank: everyone on 15+ points shares the pickers' 78%, by pick size x score weight (15 pts x1, 20 pts x2, exact 1-2-3 x6), so about 40% of pickers win and a higher score always pays more; result screen shows each score group.
Then `rmv33.py`: landing photo step 3 is "Win a share of the prize" (creators share 10% of the pool); new "Pick the winners every hour" section with the live Final, pool, closing time and "Pick the Final · from $2".
Then `rmv34.py`: Final picks without points: 3 correct / 2 correct / 1 correct / all 3 in the top 3 in another order ("correct" = right photo, right place), weighted 10 / 2.5 / 1 / 1.2; the pick screen shows "pays about N×" for each, worked out from that Final.
Then `rmv35.py`: a guest's Final picks are kept through sign-up, and the free pick is placed straight after.
Then `rmv36.py`: "You have unused coins" pop opens the coins menu (Open my coins); new players' free ticket waits there as "Free ticket earned · Use" and opens the Final picker; the 250-coin nudge does the same.
Then `rmv37.py`: Final pick screen from the mock-up: "Win a share of $X · Cash prize pool" header, "Pick your 1st, 2nd & 3rd", pool reminder above a green button that reads "Choose your top 3" until 3 are picked.
Then `rmv38.py`: new players don't see Quick Sprint or the coin challenge until their first free Final pick is used.
Then `rmv39.py`: third new-player journey: landing "Pick the Final · from $2" opens the live Final's picker with cash amounts even for a guest; they choose, then sign up and add cash before paying; the pick is kept and "Your pick is in" shows after payment.
Then `rmv40.py`: live Final board highlights your picks (green row, medal on photo, "Your 1st pick"), bigger photos; no "Add a free $2" for players who haven't deposited.
Then `rmv41.py`: qualifier pick and result screens from the mock-ups (Pick the top 3, 3 exact / 2 exact prizes, medal slots; N of 3 matched, Finalist / Finished 2nd / Exact match tags, Through to the Final box, Pick the Final winner).
Then `rmv42.py`: while a Final pick is running, Coming up shows "Your pick is live" with your 1st pick's place and minutes to results (tap opens the live board), and judging shows a toast when one of your picks moves up.
Then `rmv43.py`: after a player's first Final pick, the Vote screen shows the last Final's creator earnings ("@luna_loves earned $37.92 with ...") and, if they have no photo in play, "Got a pet photo? The 1am Pets Final pays creators 10% of a $840 pool · Enter it" (✕ hides it for 20 votes).
Then `rmv44.py`: flow is judge -> pick -> create: the creator prompts come off the Vote screen; the Final result's "Enter your own photo" card now opens with the winning creator's earnings.
Then `rmv45.py`: qualifier groups use only the Final's own category; Final result screen from the mock-ups (headline, position chip, cash won, winner, crowd's top 3 vs your picks with Picked/Finished tags, rule, pool and winners stats, creators line, View payouts table, View next Final, Judge photos).
Then `rmv46.py`: qualifier result for returning players: coin players without a free pick see coin progress and Keep judging; with a free pick ready, "Use your free pick" for the live Final; depositors get "Pick the <live> Final · from $2"; "picks open at" time for the Final the qualifier feeds.
Then `rmv47.py`: suspense and hero moments: "Counting the votes…" with live bars, 3rd/2nd/1st revealed one by one with your pick for each ("✓ Spot on!"), skip; wins get a confetti hero screen ("+50 coins" / "You won $6.45") before the results.
Then `rmv48.py`: first-ever cash win gets a bigger one-off celebration; your own photo in a Final gets a reveal and a creator-earnings hero; near-miss chip on Final results; live Final board shows "If it ended now" winnings, a ticking countdown, ▲/▼ moves and a new-leader flash.
Then `rmv49.py`: the new-player flow ends when the first free pick's result is seen; until then no qualifiers, side games, 250-coin pick row or coin nudges (coins menu shows "Your free pick is live"); after it, the coins menu shows every option and a one-time "Unlocked" note points to the coins.
Then `rmv50.py`: coin players' qualifier result never offers the Final; with 250+ coins it says "You have enough for a free Final pick · it's in your coins" and the button is Keep judging.
Then `rmv51.py`: the results reveal ends on a "Continue →" button instead of jumping on automatically.
Then `rmv52.py`: one navy-blue style for every pop (navy headings, kickers, buttons, selected borders, links; light-blue chips; gold prize strips and medals; cash amounts green); qualifier pick matches the mock-up ("Your top 3 is ready", photo slots, "Judge photos").
Then `rmv53.py`: invite friends to judge: coins menu row and pop (WhatsApp / copy link, invite list Sent -> Joined -> +100); you get 100 coins when a friend judges 15 photos (friend starts with 50, up to 10 paid invites); "Friend bonus +100 coins" pop. Prototype simulates the friend joining and judging.
Then `rmv54.py`: qualifiers pay for every exact match (1 exact 10, 2 exact 25, 3 exact 50 coins); the result screen leads with "+10 coins · 195 → 205 coins", the photo comparison folds under "See the full result".
Then `rmv55.py`: green "play for real" upsells, picker first then deposit: free pick win shows "A $10 pick would have won $X" ($2/$5/$10 tiles, at most every 30 min) and a green button; free pick loss gets a quiet green outline button; Quick Sprint coin win says "Same game for real: $2 wins $3.20"; every real-money button is green.
Then `rmv56.py`: "2 in the top 3" (any order) now wins a small Final share; rule is "1+ in its exact spot, or 2+ in the top 3"; the reveal ends with the same summary and win amount as the result screen.
Then `rmv57.py`: qualifier pick screen from the mock-up: "Win up to 50 coins" with a big gold coin and three prize cards (50 / 25 / 10 coins for 3 / 2 / 1 exact matches).
Then `rmv58.py`: invite pop from the mock-up ("Earn 100 coins for every friend you invite", coin stack, "Earn up to 1,000 coins · 10 friends", icon steps, friends start with 50 coins, WhatsApp / Copy link buttons, invites list, rewards count).

Then `rmv59.py`: framing replaces touch-ups. Name and frame a photo (200 coins, first frame free) to enter its category qualifiers; framed photos race again free. Gallery rebuilt: upcoming Finals by category, the framed wall (gold frame, name plate, prize money, Finals, best finish, qualifiers, form), "Ready to frame" photos, earnings. Touch-ups tab hidden.

Then `rmv60.py`: the Final reveal matches the result screen (same stored player count and prize pool, same "X of your photos in the top 3 · Y in the exact spot" line, and a "Your picks" row with Exact / Finished / Outside top 3).

Then `rmv61.py`: Final result creator card from the mock-up ("Your photo could win real cash", winner card with photo and earnings, creators shared line, two steps, "Enter your photo — free").

Then `rmv62.py`: Gallery from the mock-up ("My gallery" hero with three tilted photos, Upcoming Finals rows with creators' share, How your photo wins, One frame callout, creator prize fold, Your photos, green Photo earnings box).

Then `rmv63.py`: qualifier reveal and result use the same words ("X of 3 in the exact spot", "Top 2 go through to the Xpm Final", what 1 exact spot pays); the repeated "See the full result" fold is removed.

Then `rmv64.py`: reveal podium reads 1st · 2nd · 3rd, lined up with Your picks; in qualifiers non-exact picks show a muted "✗ Finished 3rd" / "✗ Not in top 3".

Then `rmv65.py`: reveal podium labelled "The crowd’s top 3"; photos you picked carry a "Your 1st pick" tag (navy when in the exact spot).

Then `rmv66.py`: reveal end state from the mock-up (story headline such as "You picked the winner!", navy "YOU WON $X" box with gold amount, pool line, gold-ruled labels, "✓ Exact match" chips, gold border on matched photos).

Then `rmv67.py`: qualifier pick screen ignores taps for 900 ms after it opens (stray voting taps were picking a top 3) and opens scrolled to the top; coin icon redrawn as a minted coin with rim and star.

Then `rmv68.py`: reveal drops 1st, 2nd, then 3rd; the 50-coin prize card is no longer highlighted; qualifier result is a full page (Spot on! / Not this time, YOU WON box, crowd's top 3 with Finalist and your-pick tags, Your picks, Through to the Final, coins balance).

Then `rmv69.py`: run-through fixes. "Add cash" (green) replaces "Get more coins" and the shop copy talks about Finals; pops wait until nothing is open and 2.5 s after a close, and a due Final result goes before a waiting qualifier; the extra "Winner!" pop is gone (kept for the first cash win); PhotoPicks 18+ age screen with navy button; clearer free-pick line; "Form" label and legend on Final pick tiles.

Then `rmv70.py`: live pick page: ticket-style "Free pick confirmed" card with your 1st/2nd/3rd, big green prize pool and navy "Results in m:ss" countdown; results open from this page at 0 (they used to wait for the pop to close); stale "Results at" line removed.

Then `rmv71.py`: Final result no longer repeats the reveal (crowd's top 3, your picks and rule line removed; winner line hidden when the creator card shows the winner).

Then `rmv72.py`: the "Your photo could win real cash" card shows on every Final result (it hid once you had a photo racing); button says "Enter another photo" when you already have a framed photo.

Then `rmv73.py`: qualifier result drops the repeated crowd's top 3 and your picks and gains the "Your photo could win real cash" card (Enter your photo → Choose your Final); qualifier pick screen loses the 1st/2nd/3rd slot row.

Then `rmv74.py`: photo card message is "Qualify for the Final" + "Earn a share of 10%" (the top-2 qualifier step is not the headline because it pays nothing).

Then `rmv75.py`: qualifier result trimmed to headline + photo card + Keep voting (exact-spot line, YOU WON box, coin line, Through to the Final and the free-pick note removed; the reveal already shows what was won).

Then `rmv76.py`: review fixes part 1: invite headline no longer clipped (single coin), no 'undefined' in earnings or account, unsolicited pops kept 90 s apart and daily rewards wait until the new-player journey ends.

Then `rmv77.py`: the Tournaments tab becomes a Finals tab (live Final with pool, countdown, finalists, green cash pick and navy free pick; coming-up Finals by category; your picks; recent results; how Finals work). Gallery tab title fixed (was 'Friends').

Then `rmv78.py`: landing clean-up: navy free buttons and green 'Pick the Final · from $2'; navy headings and links; 'From camera roll to cash' removed; realistic recent picker wins; testimonials and FAQ rewritten for Finals, picks and framing.

Then `rmv79.py`: align screens: voting uses only Final-category photos and names the category; coins menu drops the score-based Coin challenge; Finalists page uses the framing message; account shows Prize money and Framed photos, Finals button, no Coin store.

Then `rmv80.py`: payouts rebalanced: win with 2 photos in the top 3, at least 1 in its exact spot (~46% of pickers); 3 correct ~5x, 2 correct ~2x, 1 correct + another in the top 3 at least 1.1x (floor); rule text, payout table, near-miss chip and loss reveal updated.

Then `rmv81.py`: new-player fixes 1-4: cash pick lands ~1.6 s after paying with a toast, green 'Add $10' deposit; touch-up screen never shows and a new photo goes straight to one name+frame step; shared celebration pops in navy with no scores; 'Free pick unlocked!' opens the pick screen directly.

Then `rmv82.py`: new-player improvements 5-9: upload success pop (save photo / vote to watch it race); lucky boxes replaced by fixed streak rewards (+20/+40/+80); free pick after 10 votes with other counters hidden for new players; sign-up names the pick; first-pick guarantee (one more free pick in the next Final if the first loses).

Then `rmv83.py`: new player's first Final result pushes photo entry: 'Your turn: add a photo' card moves up under the result with the next Final and pool; cash upsell held back on that screen; guarantee pick stays on top on a loss; confetti null guard.

Then `rmv84.py`: free pick opens the live page at once (was ~9 s waiting for the pick screen to close); live status explains the rule from your picks (in top 3, exact, what is still needed) and each highlighted row shows where that pick needs to finish.

Then `rmv85.py`: streak boxes return as a fixed-value reveal: Bronze 20 / Silver 40 / Gold 80 for 3 / 6 / 10 right in a row, prize shown before opening, tap to open with shake and burst; new players get the coin burst only.

Then `rmv86.py`: streak bar names the boxes ('2 in a row · 1 more for a Bronze box') with bronze/silver/gold markers and shows for new players too; photo names on voting cards readable (white on navy).

Then `rmv87.py`: free pick unlock goes through a guided coins menu: 'Open my coins' → intro line on what coins are for, Free pick row first with gold highlight and pulse, others dimmed → tap → pick screen.

Then `rmv88.py`: results reveal scrolls on shorter screens (card no longer clips its content) and Continue stays pinned to the bottom.

Then `rmv89.py`: touch-up card removed from the Vote screen; Gallery tab always renders the new Gallery (no old 'photo challenges'); framing is a big reveal (photo fades in, thick gold frame closes round it, brass plaque with name, category and date slides up, shine and confetti, 'See your photo framed').

Then `rmv90.py`: first-pick guarantee removed; on every Final result the 'Your photo could win real cash' card sits straight under the result, with the prize split (pool, players who won, payouts) below it.

Then `rmv91.py`: Gallery becomes a creator page once you have a framed photo: record strip, each framed photo (gold frame + plaque) with record and live status (qualifier tries, next qualifier in N votes, its Final, Vote to move it along / Watch / Enter again), ready to frame, earnings, compact Add another photo, upcoming Finals, prize-share fold. No framed photo: intro page as before.

Then `rmv92.py`: games rotate after the first Final (qualifier, then Quick Sprint, every 10 votes; strip names the next one; old Sprint nudge and the score-based coin battle switched off); streak boxes pay coins with a burst, no pop; no toasts per qualifier try or 'in the ring now' for your photo.

Then `rmv93.py`: uploading never shows the old improve flow: short 'Preparing your photo…' then straight to the Gallery and Frame your photo (old score result / touch-up screen skipped); coin nudges never open over an upload or any open screen; sign-up text has no photo scores.

Then `rmv94.py`: three-game rotation every 15 votes (qualifier → Quick Sprint → free Final pick), unaffordable games skipped, never two qualifiers in a row (short of coins: qualifier alternates with a quiet slot); strip names the next game or shows progress to a free pick.

Then `rmv95.py`: every new player gets the free-pick journey once: framing a photo or placing a paid pick no longer ends it; it ends with the first free-pick result.

Then `rmv96.py`: Quick Sprint costs 25 coins and wins 40 (was 100/160) so it appears in the rotation for low-coin players; rotation slot 3 is the 'You have unused coins' pop leading to the guided coins menu with the free Final pick highlighted.

Then `rmv97.py`: the live Final is a race: six lanes with finalists' photos running to a chequered finish line as votes come in, your picks ringed gold/silver/bronze, current place on each runner, commentary line (lead changes, your picks climbing or dropping), photo-finish pulse in the last 20 seconds; replaces the standings list.

Then `rmv98.py`: 'Call the crowd' voting: after each vote both photos fill to the crowd's share with big percentages, and a banner lands ('You called it! +5 coins · 2 in a row' in green, or 'The crowd went the other way' in navy with a shake); streak line updates at once; old chips hidden; old 'Invite a friend… blue ribbons' pop off.

Then `rmv99.py`: the pick-3-of-5 coin game is renamed Coin Pick (chip, strip, reveal, result, win label); Call the crowd shows percentages only, no shading or fading on the photos; 'The crowd went the other way' without the ✕.

Then `rmv100.py`: back to 'Qualifier' for the coin game (Qualifier · Round 1 of 3); Call the crowd shows no percentages on the photo tiles, the banner carries the result ('62% agreed · +5 coins · 2 in a row').

Then `rmv101.py`: coin game named Coin Pick again (strip, round chip, reveal, result, win label); photo side keeps 'qualifiers'; vote tiles stay clean.

Then `rmv102.py`: vote reveal: big percentages back on both photo tiles (no shading); the called-it / other-way banner removed.

Then `rmv103.py`: vote reveal climbing fill back: each photo fills from the bottom to its crowd share (green for the crowd's pick, navy for the other) under the big percentage; no banner.

Then `rmv104.py`: winning effect on every vote you call right: pulsing gold glow and sparkle burst on your photo, coin burst (+5) flying from the photo to the balance, and a streak chip on 2+ in a row; misses stay quiet.

Then `rmv105.py`: Coming-up strip reads 'Coin Pick · pick 3 of 5 · free' with no category name.

Then `rmv106.py`: Coin Pick screen drops the 'Win up to · 50 coins' headline; the prize cards show what you can win.

Then `rmv107.py`: your photo's journey: track Framed → Qualifiers (3 tries with places) → Finalist → Final → Paid with the framed thumbnail on its stage; slim row under the streak bar on the Vote screen with a bar filling to the next qualifier; moving-forward moment (glow, sparkle, '3rd in its qualifier · 1 try left' / 'Through to the Final!'); full track on Gallery cards; your own photo's lane marked in the live race.

Then `rmv108.py`: Coming-up strip while a pick is live just says 'Your pick is live' (results-in button stays).

Then `rmv109.py`: Final result: prize pool, players who won cash and View payouts sit straight under the result; the 'Your photo could win real cash' card follows.

Then `rmv110.py`: 'Your photo could win real cash' card after every quick game: added to Quick Sprint results (Coin Pick and Final results already had it); Sprint result pop scrolls when taller than the screen.

Then `rmv111.py`: Coming-up strip no longer shows your photo (next qualifier / in the ring); the journey card under the streak bar covers it; strip shows the next game or your live pick.

Then `rmv112.py`: coins menu shows coin games to every player incl. after a deposit (Free Final pick, new Coin Pick row, Quick Sprint); unused-coins pop fires when the balance crosses 250 and at session start after the 3rd vote if 250+, max once per 15 votes, old milestone nudge off.

Then `rmv113.py`: 'Pick the winner' pool next to the Top 3: Top 3 | Winner tabs on the pick screen, live odds and share of winner picks on each photo, cash from $2 or free pick (250 coins), confirmation with pool, countdown and race, reveal and payout at closing odds.

Then `rmv114.py`: winner pick can always be placed: every player gets the stake row and green 'Pick to win' cash button, plus the free-pick button when they have 250 coins (otherwise a line says how many more coins).

Then `rmv115.py`: coins can't be used on Final pick screens: Top 3 and Winner are cash-only when opened normally; the free ticket comes only from the coins menu's Free Final pick row (or a new player's ticket) and shows 'Use your free ticket'; Finals tab free-pick button removed.

Then `rmv116.py`: one new-player journey: landing's main button is 'Start playing' (judge → free pick → result → add your photo); photo section's big button becomes a small 'Got a photo? Enter it now' link; green cash pick stays.

Then `rmv117.py`: all your picks on one race: lanes show every tag (Your 1st pick · Your winner · Your photo); 'Your picks in this Final' panel under the race updates live (Top 3 status/estimate, Winner odds/position, your photo's position); add-the-other-pick button when you have only one.

Then `rmv118.py`: Finals named by category with no clock time ('The Pets Final'); times only as countdowns; upcoming Finals show 'Starts when 6 finalists are in · 3 of 6 in'; no 'every hour' / 'hourly' copy; coin players get one free pick per Final (Top 3 or Winner). Simulated: Finals still run on the hourly timer behind the scenes.

Then `rmv119.py`: 'View next Final' opens an Up next card (finalists in x of 6, pool so far, vote / enter your photo) instead of reopening the finished race; results interrupt any open pop as soon as a Final ends (blocked only mid-pick, mid-upload or during a reveal); landing 'Enter your photo' opens the app Gallery before the photo picker.

Then `rmv120.py`: Photo picker always opens over your Gallery: pickPhoto moves you to the Gallery (closing pops and the Finals tab) from any entry point first. Finals 'How Finals work' no longer says 'Every hour'.

Then `rmv121.py`: No screen jump when the photo picker opens: Choose your Final stays up with the chosen category highlighted ('Choose your photo…'); the screen changes only once a photo is chosen. Brand-new players from the landing page answer the age question before the list appears.

Then `rmv122.py`: Version number on the account page ('PhotoPicks v122' under Reset prototype); taken from the newest rmvN.py, so it moves on with every step.

Then `rmv123.py`: Fix live pick page flashing back to voting: an interrupted result reveal no longer leaves the Final stuck half-way (which made the 1-second result check close every pop); interrupted results replay, stale marks cleared on load.

Then `rmv124.py`: Pick screens keep their scroll position when you tap a photo or stake (Top 3 and Winner). Bigger pick medals on a white disc; bigger Form chips; popularity % moved onto the photo as a chip like the Winner odds.

Then `rmv125.py`: Pick medals without the white disc (it covered the photo); big size kept with a drop shadow.

Then `rmv126.py`: County-fair prize rosettes for picks (gold/silver/bronze, gold star for Winner) in the photo's top-left corner, coloured border and 'Your 1st pick' strip, others fade once 3 are picked; chips off the photos (🔥% on the handle line, odds next to the name); pin bounce + sparkle, bigger burst on the 3rd pick; glide to the pick button which shows what a full win pays; same rosettes on live race lanes, race card, live ticket and picks panel.

Then `rmv127.py`: Picks get navy ticket tags ('My pick 1st'), rosettes are earned only in the result reveal when a pick lands in its exact spot (pinned onto the podium photo with a burst). No badges on race avatars; small 'Pick 1st' tags on the live ticket and picks panel, one pick per line.

Then `rmv128.py`: Rosettes for your own photos: navy Finalist rosette when a photo qualifies, gold/silver/bronze when it finishes top 3 in a Final; pinned onto the photo in the result pop, hung on its frame in the Gallery with a plaque record ('2 gold · 1 finalist').

Then `rmv129.py`: Slim one-line streak strip (flame count, track with three drawn chests, '1 more → Bronze box'; next chest wiggles when one away). Hitting a box plays a drawn chest opening over the photos with light rays and coins flying to the balance; fixed values kept (Bronze 20, Silver 40, Gold 80). Renamed to chestBurst so it never triggers the old random 'Big chest' pop.

Then `rmv130.py`: Pick result reveal: one signal per fact. Rosettes removed from picks (place label + 'Your 2nd pick' + gold border on the podium; 'Exact match' once, under Your picks). Rosettes stay for your own photos only.

Then `rmv131.py`: Result bugs: one reveal settles Top 3 + Winner picks on the same Final (total won with a line per pick; Winner pick waits for the Top 3 result so the result page isn't closed). Coin Pick page after the reveal no longer repeats 'Spot on!' ('+10 coins in your balance'). 'of your photos in the top 3' → 'of your picks'. Final result page states the Winner pick outcome.

Then `rmv132.py`: Winner odds locked when you pick: pick screen 'pays $X if it wins · 🔒 Odds locked when you pick', live page and picks panel 'locked at N× · pays $X', settlement uses the locked odds (fallback to closing odds for older picks); rules line updated.

Then `rmv133.py`: Every screen stays inside one category: Garden & flowers parked as 'coming soon' (no garden photos in the library), Nature & landscapes without the tiger, Finals never fill from other categories, voting pairs share one category and its label, Coin Pick uses 5 photos from the category with the crowd deciding the order (no 'top 2 reach the Final'); copy and entry checks list live categories.

Then `rmv134.py`: Quick Sprint pairs: both photos from the same live category; crowd share follows hidden photo appeal plus noise (stronger photo wins ~72%), replacing the 50/50 coin flip; nothing from the Finals feeds Sprint results.

Then `rmv135.py`: Photo Derby: 4-rider skill race on the same 10 photo pairs; coins or $1/$2/$5/$10 entry, 15% fee shown, 1st 70% / 2nd 30% of the pool; lobby, live horses, results with Rematch / Step up. Opponents simulated. Card on the Finals tab and in the coins menu.

Then `rmv136.py`: Three more skill games on the Derby engine: Match Race (1v1, win 1.7×), Grand National (50 riders, 1st 15× / 2nd 8× / 3rd 5.5× / 4th–10th 2×), Hot Streak (4 players, one wrong ends your run, longest run wins, opponents' streaks shown as targets). Coins or $1–$10, 15% fee shown, Rematch / Step up / Other games. Games row on the Finals tab, 'Photo games' in the coins menu. Opponents simulated.

Then `rmv137.py`: Stage 1 of 'your photos earn money': Final picks (cash and coins), Winner odds, free Final pick ticket, the free-pick newbie journey, Coin Pick, Quick Sprint, game rotation and unused-coins pop removed from reach (entry points lead to Photo games). New players: 10 votes → free coin Match Race. Finals tab → Play (Photo games + live Final to watch/vote). Framing free. Landing, coins menu, Add cash, FAQ reworded; example stories labelled as prototype.

Then `rmv138.py`: Stage 2 real-play funnel: coin players see coin games only plus 'Your first real game is on us' (free $1 Match Race, switches to real play for good); real players see $0.50–$10 only; Bonus Cash spent first, then $1 tickets, then cash; 'Add $5, get $10 Bonus Cash' after the first real game and on the add-cash screen; out-of-money screen; coins buy a free $1 ticket (500, 1 a day); simulated winners feed; green real-money buttons.

Then `rmv139.py`: Newbie run-through fixes: no age form on arrival (asked once, right before anything with cash); Fall Fair look when no age given; free real game account screen 'Your free $1 game is waiting · real-cash games are for adults 18+'; real-only switches on at the first deposit (non-depositors keep coin games, results offer 'Add cash to play again'); coin players' header shows coins and streak only.

Then `rmv140.py`: Stage 3: photo moment after the first game (upload, or try a starter photo · coins only), 'Collecting its first votes…' then an instant verdict (68% picked it · better than 7 in 10), every vote you cast adds a view to your photos, Gallery → My Photos with views/verdict per photo, 7-day reward calendar, notifications opt-in after the first win, frame screen wording updated.

Then `rmv141.py`: Stage 4: Play Pool (photos picked by 60%+ at their verdict), simulated royalties 0.7¢ per play to the cash balance (starter photos 1 coin), earnings card on My Photos (this week, plays, Play Pool count, top earner, how it works), per-photo plays and earnings, 'While you were away' pop with plays and earnings, every 5th vote is a live Final pair tagged 'your vote counts'.

Then `rmv142.py`: Stage 5 daily photo contests (no sponsors): per live category, a free daily (guaranteed $10/$6/$4) and a $2 cash daily (85% of entries, top 10% paid, stepped prizes that add up to the pool), closing at midnight. Pick your photo, enter; live position on My Photos; result with cash prize and a rosette for top 3. Cards on My Photos and Play, 'Enter today's contest' on a verdict. Entrants/rankings simulated; demo results 10 min after entering.

Then `rmv143.py`: Hidden fair matching: daily contests split into groups of similar-strength photos (under 60% / 60–70% / 70%+) — entries, prizes and position are for your group; one line tells the player they're matched with photos like theirs. Free daily $6/$4/$2 per group. New ⚡ Quick contest: 10 photos, $1, top 3 paid $4/$2.50/$2, result within the hour (demo ~5 min). Better-mixed random draws for entry results.

Then `rmv144.py`: First-session pacing: first game matched with newer (weaker simulated) players; free real game offer waits until after the photo verdict (or a skipped photo moment) and arrives as its own 'Now race for real cash' moment; starter photo auto-framed (3 screens to the verdict); daily reward only in the first 90 s of a later session; Play tab shows games only.

Then `rmv145.py`: Four of the owner's own photos added to the library: Pets 'Morning run' (Labrador on the dunes); Nature 'Golden cliff', 'Sea of flowers', 'Desert pause'. Cropped to 3:4 portrait. Pets now 7 photos, Nature 11.

Then `rmv146.py`: Newbie fixes: cash winnings ($0.50+) unlock real games without a deposit; starter photo scores 72%, joins the Play Pool and shows first plays within a minute; first-ever game against a newcomer (simulated 32%); earnings card shows how to start earning instead of zeros, and coins earned for a starter-only pool.

Then `rmv147.py`: Creative-director fun pass: race countdown 3·2·1·GO, live race caller (lead changes, neck and neck, final stretch), bigger horses, PHOTO FINISH flash before results; verdict % counts up with a meter marking the 60% Play Pool line, then the result and confetti; My Photos drops zero boxes (Fresh entry only for photos with no plays) and shows views/plays/earnings in a side panel with a live dot; Play cards show live player counts (simulated).

Then `rmv148.py`: Voting fun pass: hot-streak glow on the vote tiles at 3/5/10 in a row with banners (On fire! / Hot streak! / Crowd whisperer!); 🔮 Crowd Call bonus pair about every 20 votes (3× coins if right, nothing lost if wrong; never on a live-Final pair); race caller adds 'First past the post!' / 'Pipped at the post!'.

Then `rmv149.py`: Voting in rounds of 10: round bar (score, dots), stakes on about 1 in 3 pairs ('Today's Pets contest · fighting for 4th place'), your photo's strip with score and the 60% Play Pool line; end-of-round card with score, dots, 'you beat X% of voters', coins (100/60/40/25/10), rounds-in-a-row, what your votes did and your photo's move (can cross into the Play Pool); Next round / Race with this eye / Check on your photo; first round leads to the free first Match Race. Race clock fixed during the countdown.

Then `rmv150.py`: Judge 3 rounds to earn your photo entry: round bar shows 'Round 2 of 3 · earn your photo entry'; every 3rd round 'You qualified!' with an entry ticket and 'Enter your photo · free' as the main button; free daily needs a ticket ('🔒 Judge'), Quick contest takes a ticket instead of $1, cash $2 entries need none; contest screen shows tickets or rounds to go.

Then `rmv151.py`: Calmer voting: streak meter, streak chests and On-fire banners removed; rounds of 6 pairs (an entry costs 18 votes, not 30); round bar shows '🎟️ 2 rounds to your next photo entry' with 3 progress pips and '1 ready to use' when a ticket waits; bar repaints after each round.

Then `rmv152.py`: The photo loop: newbies start by entering a photo; each photo plays a 15 head-to-head qualifier (8 wins = finalist, 8 losses = out) that advances as you judge, shown live under the pair; finalists get a rosette + 50 coins and 'Race it in a Final · $1' (cash only); 6-photo live race with photo finish, 1st $3.50 / 2nd $1.60, top-3 rosettes; first entry free, then judge 3 rounds per entry; My Photos shows photos in play and tickets; Play Pool, royalties, contest cards and newbie Match Race offers removed from the path.

Then `rmv153.py`: Per-photo progress viewer at the top of voting: 'Your photos in play' with stage tracker (Qualifier › Final › Prize), wins bar to 8 with finish flag, won/lost counts, wins to go and losses to spare, last matchup, coins won per photo (+5 per win, +50 for qualifying), finalist Race $1 button, raced place and cash won; compact rows when 2+ photos.

Then `rmv154.py`: watch your photo's qualifier matches live at the top of the Vote screen (7-vote matches, countdown, verdict).

Then `rmv155.py`: the Final is a $2 one-on-one duel (winner takes $3.40), watched live on the Vote screen, with win streaks.

Then `rmv156.py`: free coin predictions on other players' live duels (+20 coins if right; cash stays with photo owners).

Then `rmv157.py`: My Photos rebuilt as photo hero cards (rosette on the frame, one next-step button, last duel); old 6-photo Final leftovers removed.

Then `rmv158.py`: the qualifier is 15 crowd votes (win 8), shown vote by vote; rounds 1-2 end with a banner, only the ticket round opens a popup.

Then `rmv159.py`: live duels shown inside judging (every 5th pair is a live $2 duel); prediction card removed; finished photos leave the panel.

Then `rmv160.py`: the 6-photo race Final is back ($1, 1st $3.50, 2nd $1.60); duel retired; wording restored everywhere.

Then `rmv161.py`: live-Final banner above the pair removed.

Then `rmv162.py`: simple loop: 100-coin photo entries, swipeable photo cards on the Vote screen, your votes move your photo to the Final, full-screen rivals + $2/$5/$10/$20 entry + race.

Then `rmv163.py`: watch your photo qualify full screen: at 7 wins the deciding votes play out live, then Qualified! with rosette.

Then `rmv164.py`: full-screen start line when a photo enters its qualifier (Sterling is in!).

Then `rmv165.py`: no 100-coin pop; free retry when a photo goes out; first two entries strongly favoured to qualify.

Then `rmv166.py`: loop for photos that miss: free tune-up, training head-to-heads for coins and form, then free re-entry.

Then `rmv167.py`: accuracy counter removed from the Vote screen; round bar shows only coins to the next photo entry.

Then `rmv168.py`: Play tab becomes your Stable: train photos head-to-head for coins and form, cash head-to-heads ($2/$5) for qualified photos, Finals and re-entry from each horse's card.

Then `rmv169.py`: old qualifier popups switched off; big rival photos; coin countdown removed from the Vote screen.

Then `rmv170.py`: free photo entries (5 a day, several at once); training costs 20 coins a match, 3 wins before 3 losses = cash-ready for good (Finals + cash head-to-heads).

Then `rmv171.py`: your 10 votes start a photo's qualifier; the qualifier is a full-screen live 2-horse race (first to 11 votes).

Then `rmv172.py`: 3 correct votes in a row move your photo 1 step (3 steps to the qualifier, 3 more to the Final); 3-2-1 head-to-head intro before the qualifier race.

Then `rmv173.py`: on 2 in a row the third streak dot pulses with '1 more for a step!'.

Then `rmv174.py`: 2 correct in a row moves a photo a step; votes move one photo at a time (the card you're on); cash and coin balances always shown.

Then `rmv175.py`: when no photo is in play, the Vote screen shows an empty-lane card promoting a free photo entry (or the stable).

Then `rmv176.py`: sign-up after the first framed photo; slower qualifier race with each voter shown; prize up front on the race and rivals screens.

Then `rmv177.py`: Qualified! screen shows the Final and what 1st could win.

Then `rmv178.py`: coins sheet is now Train for Cash Races (your photos with training progress); training costs 50 coins a match.

Then `rmv179.py`: "cash-ready (for good)" renamed to "Ready for Cash Races" everywhere.

Then `rmv180.py`: encourage 2 photos: entry tip, 'Add a second photo' on the start line, +25 coins for two in play, Name it on auto-named photos; start line matches the streak rule.

Then `rmv181.py`: navy & gold redesign of the live qualifier (Race to 11), You're in the final!, and the Final lobby, from the owner's mock-ups.

Then `rmv182.py`: every race has a goal, 3-2-1, suspense and a celebration: stable head-to-heads rebuilt as navy Race to 8; 3-2-1 before the 6-photo Final.

Then `rmv183.py`: head-to-head in the owner's mock-up style: story headlines (One vote from victory), Winner takes, 15-vote counting bar, You won + net win, New challenge.

Then `rmv184.py`: the 3-2-1 before every race rebuilt: Get ready, prize in gold, big photos with VS, gold countdown ring, green GO!.

Then `rmv185.py`: the Stable in the owner's mock-up style: hero cards for photos unlocked for cash races, training cards with Wins/Losses, Add a photo.

Then `rmv186.py`: Train for Cash Races sheet in the owner's navy mock-up style.

Then `rmv187.py`: finalist cards no longer get stuck at Step 3 of 3: they show Into the Final! with Meet your finalists & race.

Then `rmv188.py`: qualifier is a real 2-horse race on a track; full-screen 3-2-1; clearer step label.

Then `rmv189.py`: first Final free ($2 entry); vote pairs match your qualifying photo's category; daily-rewards pop held until first qualifier; finalist card says Your Final is waiting.

Then `rmv190.py`: winning the qualifier sends you back to voting; 3 voting-streak steps take the photo to its Final.

Then `rmv191.py`: free first Final switched off; all Final entries paid.

Then `rmv192.py`: My Photos rebuilt as your trophy wall: earnings banner, framed photos with rosettes, record row, one current status line per photo.

Then `rmv193.py`: 300 coins = a free $2 Final entry (lobby button + coins sheet).

Then `rmv194.py`: one-tap rematch on results: Race again, Step up, and Race again free with 300 coins; Step up on head-to-heads.

Then `rmv195.py`: challenges while you're away: other players challenge your race-ready photos; While you were away card, Stable Challenges box, Play tab count.

Then `rmv196.py`: lost qualifier loop: near-miss coins, free rematch on a timer, train now to skip the wait; free Final entry 250 coins; challenges only after first cash race.

Then `rmv197.py`: consistency pass: all full-screen moments share one navy and one gold wordmark; one green / navy / gold button system; stray blues removed.

Then `rmv198.py`: head-to-head entries of $2/$5/$10/$20 with step-up through each level.

Then `rmv199.py`: every extra photo you pick gets its own name-and-frame step before it joins the race.

Then `rmv200.py`: pinned main buttons on all navy screens; old coins popup, 3-in-a-row toast and prize-pool figure removed; landing page rewritten to the real loop.

Then `rmv201.py`: coin entry is one per player (account required); Bonus Cash spent first, kept separate, shown beside cash.

Then `rmv202.py`: honest money lines (lobby pool/prizes/fee, net result, head-to-head fee); simpler Stable cards; Form hidden; one rosette rule.

Then `rmv203.py`: one Welcome back screen on return (rematch, Final, challenges, daily reward); reopen on Vote; My Photos banner and rematch status fixed.

Then `rmv204.py`: Your cash sheet with withdrawal (min $10, bank or PayPal, demo only); Bonus Cash shown as not withdrawable.

Then `rmv205.py`: the + on the cash balance opens the Your cash sheet.

Then `rmv206.py`: rmv206: Daily Cup. 100 coins enters one race-ready photo into a daily $100 fixed prize pot (top of the Stable).

Then `rmv207.py`: rmv207: Tell me when it's ready (rematch and Daily Cup) and sign-up titles that match the moment.

Then `rmv208.py`: rmv208: cash entries with too little cash open Add cash, not the coins pop.

Then `rmv209.py`: rmv209: navy Add cash sheet that names the entry, sizes the offer to cover it and enters straight after paying.

Then `rmv210.py`: rmv210: clear path after a missed qualifier (free rematch or train for 50 coins, straight into the match).

Then `rmv211.py`: rmv211: one-tap Train again with wins and coins left.

Then `rmv212.py`: rmv212: Ready for Cash Races celebration after the third training win.

Then `rmv213.py`: rmv213: tap-through audit fixes (Final buttons say Vote N steps, photos return to voting after a Final, no instant Final replays, low-coin training, invite sheet, picker wording, one Add cash sheet).

Then `rmv214.py`: rmv214: route cards (steps > qualifier race > steps > Final), stacked Stable buttons, head-to-heads as live horse races.

Then `rmv215.py`: rmv215: age group asked at sign-up (and once on open for older accounts), not before the Final.

Then `rmv216.py`: rmv216: one Final per run; Race it again from the qualifier (free); head-to-heads stay open.

Then `rmv217.py`: rmv217: simpler Vote cards (name, route, one goal line) and a short button-led coins sheet.

Then `rmv218.py`: rmv218: coins sheet buttons show the coin cost, right aligned.

Then `rmv219.py`: rmv219: Vote card shows Steps n/3 and Streak n/2 with feedback on every vote.

Then `rmv220.py`: rmv220: fun pass (visible vote verdict + coin float, sounds and haptics with mute, race emoji, playable landing guess, winners ticker).

Then `rmv221.py`: rmv221: vote reveal starts at 50/50 and slides to the real split.

Then `rmv222.py`: rmv222: landing page from the mock-up (crowd-favourite guess, navy Live races card, vote link), copy corrected.

Then `rmv223.py`: rmv223: train-only way back after a missed qualifier, training as replays of earned votes, shorter races (7 and 5), horse ladder to cash challenges in Play.

Then `rmv224.py`: rmv224: first Final free with one button; Final result goes to the stable; ladder shows the Final; 250-coin entry retired.

Then `rmv225.py`: rmv225: one required sign-up right after framing; no walls later.

Then `rmv226.py`: rmv226: navy & gold sign-up showing the framed photo.

Then `rmv227.py`: rmv227: no coin bonus at sign-up.

Then `rmv228.py`: rmv228: Play for Real welcome popup at the Final (deposit $10 get $5), Welcome back with big streak, navy training screen, no tune-up, Cup teaser, simpler Stable card.

Then `rmv229.py`: rmv229: first Final is free only; welcome offer moves to the next Final.

Then `rmv230.py`: rmv230: 2-option head-to-head result, navy qualifier start screen, simpler Daily Cup tile, Done/Now/Still-to-do progress.

Then `rmv231.py`: rmv231: two actions per Stable card and qualifier screen.

Then `rmv232.py`: rmv232: So close with low coins offers Enter another photo as the second option.

Then `rmv233.py`: rmv233: button colour rule (green = real money, gold = coins, navy/cream = free).

Then `rmv234.py`: rmv234: free buttons pick navy or cream from the colour behind them.

Then `rmv235.py`: Survivor coin game ($100 house prize), Coin games toggle in Play, one yellow coin icon everywhere.

Then `rmv236.py`: Survivor polish: coin icon sizing, Coin games heading, Survivor on the coins sheet.

Then `rmv237.py`: Simple Ready for Cash Races popup (one button to the stable); stable card shows Trained, buttons under Now, challenge as the green button.

Then `rmv238.py`: Stable card: 5-stop progression track (Framed, Qualifier, Training, Cash games, Final) + Real games / Coin games buttons; Real games sheet.

Then `rmv224.py`: rmv224: first Final free with one button; Final result goes to the stable; ladder shows the Final; 250-coin entry retired.

```bash
python3 rmv6.py
python3 rmv7.py
python3 rmv8.py
python3 rmv9.py
python3 rmv10.py
python3 rmv11.py
python3 rmv12.py
python3 rmv13.py
python3 rmv14.py
python3 rmv15.py
python3 rmv16.py
python3 rmv17.py
python3 rmv18.py
python3 rmv19.py
python3 rmv20.py
python3 rmv21.py
python3 rmv22.py
python3 rmv23.py
python3 rmv24.py
python3 rmv25.py
python3 rmv26.py
python3 rmv27.py
python3 rmv28.py
python3 rmv29.py
python3 rmv30.py
python3 rmv31.py
python3 rmv32.py
python3 rmv33.py
python3 rmv34.py
python3 rmv35.py
python3 rmv36.py
python3 rmv37.py
python3 rmv38.py
python3 rmv39.py
python3 rmv40.py
python3 rmv41.py
python3 rmv42.py
python3 rmv43.py
python3 rmv44.py
python3 rmv45.py
python3 rmv46.py
python3 rmv47.py
python3 rmv48.py
python3 rmv49.py
python3 rmv50.py
python3 rmv51.py
python3 rmv52.py
python3 rmv53.py
python3 rmv54.py
python3 rmv55.py
python3 rmv56.py
python3 rmv57.py
python3 rmv58.py
python3 rmv59.py
python3 rmv60.py
python3 rmv61.py
python3 rmv62.py
python3 rmv63.py
python3 rmv64.py
python3 rmv65.py
python3 rmv66.py
python3 rmv67.py
python3 rmv68.py
python3 rmv69.py
python3 rmv70.py
python3 rmv71.py
python3 rmv72.py
python3 rmv73.py
python3 rmv74.py
python3 rmv75.py
python3 rmv76.py
python3 rmv77.py
python3 rmv78.py
python3 rmv79.py
python3 rmv80.py
python3 rmv81.py
python3 rmv82.py
python3 rmv83.py
python3 rmv84.py
python3 rmv85.py
python3 rmv86.py
python3 rmv87.py
python3 rmv88.py
python3 rmv89.py
python3 rmv90.py
python3 rmv91.py
python3 rmv92.py
python3 rmv93.py
python3 rmv94.py
python3 rmv95.py
python3 rmv96.py
python3 rmv97.py
python3 rmv98.py
python3 rmv99.py
python3 rmv100.py
python3 rmv101.py
python3 rmv102.py
python3 rmv103.py
python3 rmv104.py
python3 rmv105.py
python3 rmv106.py
python3 rmv107.py
python3 rmv108.py
python3 rmv109.py
python3 rmv110.py
python3 rmv111.py
python3 rmv112.py
python3 rmv113.py
python3 rmv114.py
python3 rmv115.py
python3 rmv116.py
python3 rmv117.py
python3 rmv118.py
python3 rmv119.py
python3 rmv120.py
python3 rmv121.py
python3 rmv122.py
python3 rmv123.py
python3 rmv124.py
python3 rmv125.py
python3 rmv126.py
python3 rmv127.py
python3 rmv128.py
python3 rmv129.py
python3 rmv130.py
python3 rmv131.py
python3 rmv132.py
python3 rmv133.py
python3 rmv134.py
python3 rmv135.py
python3 rmv136.py
python3 rmv137.py
python3 rmv138.py
python3 rmv139.py
python3 rmv140.py
python3 rmv141.py
python3 rmv142.py
python3 rmv143.py
python3 rmv144.py
python3 rmv145.py
python3 rmv146.py
python3 rmv147.py
python3 rmv148.py
python3 rmv149.py
python3 rmv150.py
python3 rmv151.py
python3 rmv152.py
python3 rmv153.py
python3 rmv154.py
python3 rmv155.py
python3 rmv156.py
python3 rmv157.py
python3 rmv158.py
python3 rmv159.py
python3 rmv160.py
python3 rmv161.py
python3 rmv162.py
python3 rmv163.py
python3 rmv164.py
python3 rmv165.py
python3 rmv166.py
python3 rmv167.py
python3 rmv168.py
python3 rmv169.py
python3 rmv170.py
python3 rmv171.py
python3 rmv172.py
python3 rmv173.py
python3 rmv174.py
python3 rmv175.py
python3 rmv176.py
python3 rmv177.py
python3 rmv178.py
python3 rmv179.py
python3 rmv180.py
python3 rmv181.py
python3 rmv182.py
python3 rmv183.py
python3 rmv184.py
python3 rmv185.py
python3 rmv186.py
python3 rmv187.py
python3 rmv188.py
python3 rmv189.py
python3 rmv190.py
python3 rmv191.py
python3 rmv192.py
python3 rmv193.py
python3 rmv194.py
python3 rmv195.py
python3 rmv196.py
python3 rmv197.py
python3 rmv198.py
python3 rmv199.py
python3 rmv200.py
python3 rmv201.py
python3 rmv202.py
python3 rmv203.py
python3 rmv204.py
python3 rmv205.py
python3 rmv206.py
python3 rmv207.py
python3 rmv208.py
python3 rmv209.py
python3 rmv210.py
python3 rmv211.py
python3 rmv212.py
python3 rmv213.py
python3 rmv214.py
python3 rmv215.py
python3 rmv216.py
python3 rmv217.py
python3 rmv218.py
python3 rmv219.py
python3 rmv220.py
python3 rmv221.py
python3 rmv222.py
python3 rmv223.py
python3 rmv224.py
python3 rmv225.py
python3 rmv226.py
python3 rmv227.py
python3 rmv228.py
python3 rmv229.py
python3 rmv230.py
python3 rmv231.py
python3 rmv232.py
python3 rmv233.py
python3 rmv234.py
python3 rmv235.py
python3 rmv236.py
python3 rmv237.py
python3 rmv238.py
python3 rmv224.py
```

## Skill only

`freech.py` replaces the Freeroll with a free cash challenge (300 coins, once an hour: a quick 1 v 1 photo battle, free, that pays $1.60 real cash on a win). `simplify.py` runs it for Skill and skips it when `YOFI_BUILD=real`, so Real Money keeps its Freeroll.

## Winner pop (Skill)

`winpop.py` gives every challenge win (coin challenge, head-to-head, friend and rivalry challenges, Quick Sprint, free cash challenge, bounty, showdown, tournament) one celebration pop: confetti, falling coins (or notes for cash), the winning photo with a trophy badge, the prize counting up, and a "Collect" button that flies the coins or cash into the balance.

```bash
python3 build-skill/winpop.py index.html skill-preview.html   # preview copy
python3 build-skill/winpop.py                                  # on "push live": patch index.html in place
```

## Upload hint (Skill)

`uploadhint.py`: if tapping an upload button opens no photo picker within ~1.5 s (some in-app browsers, such as the Claude app viewer, Facebook and Instagram, block it), a hint appears under the button pointing to the sample photos and to opening the page in Safari or Chrome. Run after `winpop.py`, same arguments.

## Upload read fix (Skill)

`uploadread.py`: chosen photos are read as data URLs instead of `blob:` links, which some hosts (the Claude app viewer) block, so photos picked from the library never appeared. Run after `uploadhint.py`, same arguments.

## Galleries (Skill preview)

`galleries.py` adds Gallery and Improve tabs to Touch-ups: a room of 3 frames per category (Pets → Travel → Nature → Family → Garden → Baking → Home), room tier set by its lowest photo (Gold 70, Diamond 80, Platinum 90), the next room opens at Gold, and hanging photos earn 2 coins × their rate when voters pick them. It also renames the photo levels to Gold / Diamond / Platinum / Masterpiece. Build the preview from the live `index.html`:

Then `album.py` shows the Gallery as a card album (binder page with sleeves, holographic tier foil, named photo cards, a big card view):

```bash
python3 build-skill/galleries.py index.html sp-g.html
python3 build-skill/album.py sp-g.html sp-a.html
python3 build-skill/album2.py sp-a.html sp-a2.html
python3 build-skill/improve2.py sp-a2.html sp-i2.html
python3 build-skill/votegoal.py sp-i2.html sp-v.html
python3 build-skill/votecash.py sp-v.html sp-c.html
python3 build-skill/noenergy.py sp-c.html sp-n.html
python3 build-skill/samples.py sp-n.html sp-s.html
python3 build-skill/compete.py sp-s.html sp-x.html
python3 build-skill/nowow.py sp-x.html sp-w.html
python3 build-skill/stakes.py sp-w.html sp-k.html
python3 build-skill/collect.py sp-k.html sp-j.html
python3 build-skill/jarfull.py sp-j.html sp-f.html
python3 build-skill/judge.py sp-f.html sp-u.html
python3 build-skill/jackpot.py sp-u.html sp-p.html
python3 build-skill/polish.py sp-p.html sp-m.html
python3 build-skill/map.py sp-m.html sp-q.html
python3 build-skill/potsheet.py sp-q.html sp-r.html
python3 build-skill/cmp2.py sp-r.html sp-c2.html
python3 build-skill/games.py sp-c2.html sp-g.html2
python3 build-skill/results.py sp-g.html2 sp-rs.html
python3 build-skill/places.py sp-rs.html sp-pl.html
python3 build-skill/coins.py sp-pl.html sp-co.html
python3 build-skill/friends.py sp-co.html sp-fr.html
python3 build-skill/upflow.py sp-fr.html sp-uf.html
python3 build-skill/tourlive.py sp-uf.html sp-tl.html
python3 build-skill/steal.py sp-tl.html sp-st.html
python3 build-skill/cmp3.py sp-st.html sp-c3.html
python3 build-skill/cardfix.py sp-c3.html sp-cf.html
python3 build-skill/winall.py sp-cf.html sp-wa.html
python3 build-skill/losetip.py sp-wa.html sp-lt.html
python3 build-skill/vreset.py sp-lt.html sp-vr.html
python3 build-skill/livegames.py sp-vr.html sp-lg.html
python3 build-skill/choose.py sp-lg.html sp-chs.html
python3 build-skill/jarpop.py sp-chs.html sp-jpp.html
python3 build-skill/votefx.py sp-jpp.html sp-vf.html
python3 build-skill/cpfix.py sp-vf.html sp-cp.html
python3 build-skill/screens.py sp-cp.html sp-sc.html
python3 build-skill/gstyle.py sp-sc.html sp-gs.html
python3 build-skill/ctafix.py sp-gs.html sp-ct.html
python3 build-skill/sprintic.py sp-ct.html sp-si.html
python3 build-skill/h2hopen.py sp-si.html sp-ho.html
python3 build-skill/qsicon.py sp-ho.html sp-qi.html
python3 build-skill/names.py sp-qi.html sp-nm.html
python3 build-skill/jartext.py sp-nm.html sp-jt.html
python3 build-skill/judgecard.py sp-jt.html sp-jc.html
python3 build-skill/galfix.py sp-jc.html sp-gf.html
python3 build-skill/audit1.py sp-gf.html sp-a1.html
python3 build-skill/signup.py sp-a1.html sp-su.html
python3 build-skill/shields.py sp-su.html sp-sh.html
python3 build-skill/cmpquick.py sp-sh.html sp-cq.html
python3 build-skill/shieldfx.py sp-cq.html sp-sf.html
python3 build-skill/tilefit.py sp-sf.html sp-tf.html
python3 build-skill/jduel.py sp-tf.html sp-jd.html
python3 build-skill/cmpjudge.py sp-jd.html sp-cj.html
python3 build-skill/winback.py sp-cj.html sp-wb.html
python3 build-skill/steal2.py sp-wb.html sp-s2.html
python3 build-skill/awaypop.py sp-s2.html sp-ap.html
python3 build-skill/polish2.py sp-ap.html sp-p2.html
python3 build-skill/rules.py sp-p2.html sp-ru.html
python3 build-skill/sdrace.py sp-ru.html sp-sr.html
python3 build-skill/holdpop.py sp-sr.html sp-hp.html
python3 build-skill/brandfix.py sp-hp.html sp-bf.html
python3 build-skill/photoname.py sp-bf.html sp-pn.html
python3 build-skill/shortcoins.py sp-pn.html sp-sc2.html
python3 build-skill/onboard.py sp-sc2.html sp-ob.html
python3 build-skill/vgtint.py sp-ob.html sp-vt.html
python3 build-skill/coinlist.py sp-vt.html sp-cl.html
python3 build-skill/chestfix.py sp-cl.html sp-cf.html
python3 build-skill/tileart.py sp-cf.html sp-ta.html
python3 build-skill/goalicon.py sp-ta.html sp-gi.html
python3 build-skill/platsafe.py sp-gi.html sp-ps.html
python3 build-skill/payfit.py sp-ps.html sp-pf.html
python3 build-skill/jpstars.py sp-pf.html sp-js.html
python3 build-skill/cardcta.py sp-js.html sp-cc.html
python3 build-skill/iconfit.py sp-cc.html sp-if.html
python3 build-skill/lockfmt.py sp-if.html sp-lf.html
python3 build-skill/newbjd.py sp-lf.html sp-nj.html
python3 build-skill/tutorial.py sp-nj.html sp-tu.html
python3 build-skill/rename.py sp-tu.html sp-rn.html
python3 build-skill/catfix.py sp-rn.html sp-cf.html
python3 build-skill/catcheck.py sp-cf.html sp-cc2.html
python3 build-skill/dupseed.py sp-cc2.html sp-ds.html
python3 build-skill/heldslot.py sp-ds.html sp-hs.html
python3 build-skill/shieldtip.py sp-hs.html sp-st.html
python3 build-skill/samecat.py sp-st.html sp-sc.html
python3 build-skill/jptile.py sp-sc.html sp-jt.html
python3 build-skill/gamesbtn.py sp-jt.html sp-gb.html
python3 build-skill/livenow.py sp-gb.html sp-ln.html
python3 build-skill/earncard.py sp-ln.html sp-ec.html
python3 build-skill/stakelab.py sp-ec.html sp-sl.html
python3 build-skill/capone.py sp-sl.html skill-preview.html
```

`votecash.py` lays out Vote as goal bar → "Which is better?" with a small streak widget → photos → one cash card (a friend's challenge, else the category champion and the next tournament taking turns) and the "Head-to-head in N votes" line.

`votegoal.py` puts a goal bar at the top of Vote (in place of the "Coming up" chip): coins to the next touch-up of the photo holding back your collection, "upgrade is ready", or "add 2 more Pets photos"; tapping it opens that photo's card.

`noenergy.py` removes energy from the screen (votes were already unlimited): no energy bar, button, sheets, or "+N energy" rewards.

`album2.py` restyles the Gallery list: icon pills, "Pets collection" with a filled/tier badge, stitched binder, tier-foil cards with a burgundy "2x coins per vote / +20 today" band, the next collection as a picture sleeve, progress dots and one big button.

`improve2.py` replaces the Improve tab with the card-style screen: the photo card with a burgundy band previewing coins per vote, four touch-ups (Fix lighting, Boost colour, Sharpen details, Soften background) with projected scores, premium filters from 80, and Apply with the price set into the button. Touch-ups raise the matching part score so the overall score stays the average of the five, and the look is saved into the photo.

`samples.py` swaps the six Pets sample photos for the owner's dog photos in `samples/pets/` (600x800; dog-only, collar tag blurred).

`compete.py` merges the Compete and Tournaments buttons into one Compete menu with Challenges | Tournaments tabs.

`nowow.py` drops Wow factor: the overall score is the average of the four touch-up scores; existing photos are rescored once on load.

`stakes.py` lets players pick $1, $2 or $5 per daily photo challenge; a cash win earns 1 star per $1 (rematch doubles), 80% of the stake goes into the pot, and your stars for each category show on the front of its challenge photo. Players with 3+ stars share the 70% in proportion to their stars.

## Live (galleries build)

The live `index.html` now includes the galleries steps. Their input is the earlier live app, kept as `build-skill/pre-galleries.html`: run the chain from `galleries.py pre-galleries.html sp-g.html` through `gstyle.py`, then copy the result to `index.html` with the title "Yofi - Skill".

`collect.py` puts the coins your photos earn from voters' picks (and while you are away) into a jar on the top Vote card: "3 voters picked Milo", with a pulsing gold "+12" button that ticks up on each pick. Tap to collect and the coins fly into your balance. With nothing to collect, the earnings card reads "Milo earns 4 coins a pick" and "Earn more" opens Improve. It also sets the one status line on every photo screen to say what a voter's pick pays ("Earns you 2 🟡 per vote · 🥇 Gold earns 4", "🥇 Gold photos earn you 4 🟡 per vote"), and gallery sleeves show coins per vote instead of "2×". Each level pays one rate (unranked 2, Gold 4, Diamond 8, Platinum 12 coins per vote). Gallery photos show their level icon by the score, a gold "+N today" pill on the photo and "Earns N per vote" underneath. Reaching a new level shows a celebration with the new rate ("Milo is Gold! now earns you 4 🟡 per vote").

`jarfull.py` makes the coin jar fill over time from votes on your hung photos (replacing the one-off "while you were away" credit). It holds 8 hours of earnings; the Vote card shows a fill bar and "Jar full in 5h 0m", and once full it reads "Your coin jar is full!" and stops filling until collected. The Vote tab shows a gold "+N" badge for coins waiting, or a pulsing "FULL". The app always opens on Vote (signed-in players used to land on Compete). Completing a collection at a new level pays a free $1 cash challenge entry (S.cashTix), shown as a ticket on the celebration pop; "Play my free challenge" opens that category's daily challenge with the $1 stake marked FREE.

`judge.py` adds a judge score: how often your vote matches the crowd over your last 50 votes. The 🔥 pill still shows only streak days; a thin gold ring around the flame fills towards the next judge level and "+1 ✓" pops on a match. Tapping the pill opens the judge card: level (Good Eye, Sharp Eye 65%+, Expert 75%+ pays +1 coin a correct vote, Master 85%+ pays +2), a progress bar, two goals (8 of your next 10 right = +20 coins; reach the next level) and a 3-row league of players with a similar number of votes (simulated). The score shows after 20 votes; a level only drops when you fall 3% below it. The old "Daily rewards" pop (4 sessions a day) is gone: the streak is now one line in the judge card ("🔥 3-day streak · Vote 2 more today to keep it"), a streak day is 3 votes that day, and nothing pops up by itself.

`jackpot.py` gives the daily jackpot challenges (Today's photo challenges) every other turn in the green real-money card on Vote: "$2,855 Pet jackpot · You 0/3 ⭐ · from $1 · daily" with a green Play button that opens that category's challenge with the $1/$2/$5 stake picker. Categories you have a 70+ photo for take turns. Every 4th turn is Quick Sprint (1 v 1, pick the crowd's photo in 10 pairs) sold with your judge score: "Your 75% eye vs a 73% rival". An incoming friend challenge still comes first.

`polish.py` fixes the wrong-vote overlay (now a light card with navy text) and the score screen after an upload: all bar rows line up, rows and the button use the four touch-up names from Improve, and the button is gold because it spends coins.

`map.py` adds the collection map: a full-screen road of the 7 collections (finished stops gold with a tick, the current one bobbing under a "You are here" pin, locked ones grey; each shows its 3 slots and its 🎟️ reward). Stops pop in, the road marches, clouds drift. It shows the first time Gallery opens (S.mapSeen), from the collection badge ("🗺 1/3 filled"), and from the collection-complete pop ("See Travel on the map"), where the next stop unlocks with confetti. One button: "Fill Travel · 2 to go".

`potsheet.py` rebuilds the daily jackpot challenge screen: "🐾 Pet jackpot", the pot counting up with "Pays in 5h 35m", your star count ("Win a ⭐ to get a share" / "★ 5 · Your share now: about $9.28"), the ribbon holder vs your photo, the $1/$2/$5 chips, one green "Challenge · $2" button with "Win: +2 ⭐ and take the ribbon", and a "How it works" link. Under 70 the button becomes "✨ Touch up Coast to 70" (opens Improve). Rival photos never use one of your own photos. Every star now shares the 70% (no 3-star minimum), and all screens show your star count instead of "0/3".

`cmp2.py` turns Compete into two tabs by what competes. 📷 Your photo: Daily jackpots (a pot card per category, yours first), 1 v 1 now (Head-to-head, Beat the champion, Challenge a friend), Tournaments: Sprint (the one knockout: pyramid icon, 16 photos, starts when 16 have joined; $2 entry, winner $25, finalist $2.20, $4.80 rake) and Showdown, then Clubs. Big Cup is removed (a bigger field would cost too many live votes). 🎯 Your eye (shows your judge score): your judge card, Quick Sprint and Crowd Championship. Picture-led: jackpots are a swipeable row of photo cards (pot, your stars, green Play), 1 v 1 games are photo tiles (your photo VS a rival, the champion, a friend) with "$1 → $1.70" pills, tournaments are navy banners with countdown chips, and Your eye shows your score as a ring and Quick Sprint as your ring VS a rival ring. Green pills always show the entry price. Rivals never show your own photos. Coin Cup is no longer listed in Compete. The tournament list and Clubs keep the same two tabs on top.

`games.py` gives every cash game the same screen: name + one line, a green prize box (what you can win + when), a VS picture (rival left, you right: photos, eye rings, a room of 5, or "the field"), 3 stake chips that each say what they win (or one outlined chip when the stake is fixed), one big green "Play · $2" button and one small link. Games: Daily jackpot, Head-to-head (with "Challenge a friend instead"), incoming friend challenges (Accept · $1 / Decline, stake set by the friend), Quick Sprint, Showdown, Big Cup / Sprint and Crowd Championship. Champion is cut (the jackpot ribbon holder plays that role). The Vote card and Compete open these screens; an incoming challenge shows at the top of 1 v 1 and on the Vote card as "🤝 @mike challenged you".

`results.py` gives jackpot, head-to-head and friend challenges one result screen in the same style as the game screen: name + "Pet · Final result", a headline ("You won!" / "@mike won", by N votes), a prize box (green "+2 ⭐ · Your share now" or "$1.70 · Added to your cash"; neutral "You lost $1" with one tip), the VS photos with a WINNER tag and votes, the vote bar, one green "Play again · $2" / "Rematch" button and a "Back to voting" link. It also shows your stars today ("★ 2 TODAY") big and gold on the Compete jackpot photos.

`places.py` brings Quick Sprint, Showdown, Crowd Championship and knockout tournaments into the same result frame. 1 v 1 games (Quick Sprint) show VS (your score ring vs theirs); games with many players show your place in a list: the top places, a dashed "paid" line, you highlighted with the players either side, "+N more". Crowd Championship shows standings so far when your run ends ("11/15 right · You’re 23rd of 205 so far", results at the hour). Tournament "Play · $1" now joins in one tap, and Sprint says "Starts 1 min after you join" instead of a countdown that never moved.

`coins.py` rebuilds the coin balance drop-down ("Your coins · 180 🟡"): Touch-ups first, then "Practise for coins" with Quick Sprint · coins and Head-to-head · coins (same names as the cash games; one marked Suggested: Quick Sprint once your judge score is 70%+), and a green line to the cash versions. The coin game screen is titled "Head-to-head · coins". The usual celebration pop ("You’ve got 260 coins" · Use my coins / Keep voting) shows only at high milestones (250, 500, 1,000, 2,500 coins; the top card already nudges touch-ups); each once (S.coinPop), at most once per visit, only on Vote with nothing else open.

`friends.py` makes friend challenges work in coins and cash (they bring new players in). The friend challenge screen has a Coins | Cash toggle: 100 / 250 / 500 🟡 (gold, winner takes double) or $1 / $2 / $5 (green, into the club pot); the WhatsApp button says what it costs. The coin drop-down offers Challenge a friend · coins (Suggested) and Quick Sprint · coins; Head-to-head · coins is gone because it used live votes on strangers' matches. Compete › Your photo › 1 v 1 has a "Challenge a friend" tile next to Head-to-head.

`upflow.py` puts the upload journey in order: pick a photo (or a sample) → "Name your photo" with the photo shown (button "Score my photo") → the scan → straight onto Improve with the score counting up from 0. The first photo comes with a welcome gift of coins that covers its first touch-up (S.firstGift). The Improve button uses the touch-up name ("Soften background") and is gold. The old "Touch up your photo" result screen no longer flashes for new uploads, and the collection map waits until the next Gallery visit.

`tourlive.py` restyles the live knockout (Sprint) screen: pyramid icon with "Sprint · Knockout of 16 · live", a calm "You’re out · Level 1" box, framed photos with names underneath (not over the photos), counts by each name under the vote bar, a small "20 votes to go" chip, and "Keep voting". The lobby shows "15/16 joined" with a fill bar instead of a countdown, and "It starts when 16 have joined".

`steal.py` adds card stealing. Gallery photos are cards that earn per vote. After 2h+ away, a (simulated) rival may steal one card (you keep what it earned; its slot is empty until you win it back). On return the usual key-moment pop shows "While you were away · +40 🟡 earned by your cards" (the jar is collected) and "1 card stolen · Emma won 5–4" with "Win Falls back". Steal battles (win back, or steal a rival's card from Compete › Your photo › Cards): risk one of your cards, first to 5 votes wins both cards, 3 a day, navy buttons (no money at stake). A stolen card joins your collection ("🃏 Won from Zara") and earns for you; it is never entered in cash games. Platinum cards (90+) can't be stolen or risked and show a "🛡 Safe" tag.

`cmp3.py` lays out Compete › Your photo as agreed: Daily jackpots (photo cards with "From $1" / "Add photo", "Ends in" timer), Head-to-head (VS photo card, "Entry $1 · Win $1.70", green "View matchup"), Challenge a friend (WhatsApp row, green "Invite"), Card challenges panel ("Win Falls back · Emma won 5–4" + navy "Rematch"; "Steal a card"), Tournaments as full-width navy rows (gold "Win $25", green "Entry $2"), then Clubs.

`cardfix.py` tidies three things: the Improve button uses the shared gold coin button (centred "Fix lighting · 50 🟡"); the first photo's welcome gift is a small coin fly-in plus one gold line under the score ("🎁 Welcome gift · first touch-up on us"), and big "+N" coin banners stay on screen; cards won in a steal show "🃏 Won from Maya" in the bottom pill instead of over the score.

`winall.py` makes every game win pause on the winner pop before the result screen (jackpot, head-to-head, friend, Quick Sprint, Showdown, Sprint, Crowd Championship, card steals). Cash and coin prizes say "Collect" and fly into the balance; stars and cards say "See result". If a game already fired its own winner pop, that one is kept, so there is only ever one pop per win.

`losetip.py` keeps a lost game to two actions. If the photo you played with scores under 75, the main button is gold "✨ Touch up <name>" (opens Improve on it) and the rematch becomes the link; otherwise it's the rematch button and the Back link. Card steals are left out.

Card steals are now free to try (like Steal a Brainrot): a steal or win-back battle never risks one of your cards. Lose and nothing is taken; it just uses one of your 3 daily tries ("Not this time · Nothing lost · 2 of 3 tries left today", with "Try again"). Cards are only lost to overnight steals, and Platinum cards stay safe from those.

`vreset.py` clears each photo's vote record once (votes, coins earned from votes, lost games and the out-of-lives flag) on the next open. Scores, cards, coins and the judge score stay.

`livegames.py` puts a "Live games" row under the vote, replacing the single green card. Tiles use short fixed lines so every word shows (chip on the photo, big "Win …" line, one small detail line, entry button: green cash, navy free). What just happened leads in gold (a friend's challenge, a stolen card, a jackpot where your photo won stars today), then Jackpot, Head-to-head, Challenge a friend, Sprint and Steal. "See all ›" opens Compete.

Live games tiles: each tile has a third small detail line ("Result in minutes", "Starts at 16", "3 of 3 tries left") and a one-line entry button ("Play · $1", "Join · $2", "Play · free"); tile photos are 96px tall (doubled at the user's request), so the buttons sit just below the fold and show with a short scroll.

Compete › Your photo: the Your photo | Your eye tabs scroll with the page instead of floating over the jackpot cards. With no photo at 70+, Head-to-head shows the VS card with a rival photo and your best photo ("62 → 70" badge), "Get Milo to 70 to play · Entry $1 · Win $1.70" and a gold "Improve" button that opens Improve on that photo (navy "Add photo" if you have none).

Live games moment tiles: 5+ right votes in a row adds a gold "🔥 N right · Win $3.20 · Quick Sprint · Play · $2" tile (gone after you play it or miss a vote); a Crowd Championship starting within 15 minutes adds a gold "⏱ N min · 1st wins $X · Join · $2" tile (gone once you join).

`choose.py` lets players choose their next collection: when a collection reaches Gold, the pop says "Pick any collection to open next" with a navy "Choose your next collection" button. The picker lists every locked collection with "N of your photos fit" (ones you can fill first, in gold). The pick moves into the next spot and plays the map unlock reveal; the order is saved in `S.galPath`. If the pop is closed, the map offers the choice (pulsing locked stops, "Choose your next collection" button).
Tapping a locked category in the Gallery opens the collection map (or the picker when a choice is waiting), instead of the old "opens when all 3 … reach Gold" toast.

The coin jar now holds 3 hours of earnings and fills in 3 hours (`JAR_HRS = 3` in `jarfull.py`; same coins per hour, so more frequent, smaller collects).


`jarpop.py` adds the coin jar receipt. One tap still collects (coins fly in at once); then a pop shows what each photo earned since your last collect ("+68 collected · since 2h 36m ago"): your photos with tier and +coins, cards you stole in gold ("won from Maya +14", "Stolen cards earned you +14 extra", or a "Steal a card" teaser if you have none), and cards taken from you in red ("Emma has it · missed ~22"). One navy button ("Win Tidepool back" or "Steal a card · free try") and "Done". Only shows when you tap the jar yourself.

The Steal button under the vote photos was removed (user decision); stealing stays in the Live games row (Steal / Stolen tiles), the coin jar receipt, and Compete.

Stolen cards always earn into the coin jar, on top of your collections, even when their collection is locked or full (`jarHung` in `jarfull.py`). The jar receipt lists every stolen card you own, even at +0.
The jar receipt reads as a payday: a gold "💰 PAYDAY" badge, "+67" counting up, "🗳 Voters picked your photos in the last 2h", rows sliding in with each amount counting up, "📸 Your photos earned" / "🃏 Stolen cards · bonus" / "😤 Taken from you" sections, "🎉 Stealing earned you +18 extra", and confetti.
The jar receipt always offers stealing when there is a rival card: "Steal a card · 3 free tries left", or "Steal a card · new tries tomorrow" when the day's 3 are used. The "Steal a card" teaser row is tappable too.

`votefx.py` makes voting exciting: right votes burst coins towards you; now and then one of the two vote photos is a face-down "✨ Special" tile (the other photo waits) that flips in place when tapped: 🃏 Joker +20/+50/+100 coins (60/30/10%), 🛡 Shield (blocks one overnight steal, hold up to 3, 🛡 pill in the header), or every 10–15 votes 🦝 Steal, which switches straight to a Raid. The raid is a full-screen heist (flash, slam, rotating rays, sparkles, a rival's wall of 3 spot-lit framed photos; best of 3 live votes with bursts and a "Deciding vote!" moment; win = gold flash, confetti, coin rain, the photo spins in as a NEW CARD; lose = "So close!", nothing lost), then "Back to voting". Raids are free and don't use the 3 daily steal tries.
After a raid win, "Back to voting" flies the stolen card into the earnings card at the top of Vote, which turns gold for 7 seconds with a shimmer: "<name> is earning for you · 🃏 Stolen card · in your collection" and a "+8 a vote" chip, then goes back to normal.
The special tile cracks open in 3 taps: tap 1 shudders it and a glowing crack appears ("Again!"), tap 2 adds cracks and it glows gold (Joker), blue (Steal) or silver (Shield) ("One more!"), tap 3 bursts it open in place with sparks (no flip) and the prize appears one piece at a time: the icon, then the title, then the amount. A Joker's amount (random 20/50/100) slams in with glowing rays and sparks: "Joker! +20", "Big Joker! +50" (bigger number, double burst), "MEGA Joker! +100" (red giant number, gold flash, screen shake), then the coins fly to your balance.
Joker reveals use the user's card art (`build-skill/assets/joker20.jpg`, `joker50.jpg`, `joker100.jpg`: teal / purple / red), embedded by `votefx.py`. The special tile follows its vote photo every frame, so it stays lined up if the page shifts or scrolls.
Steal reveals use the user's Steal card art (`build-skill/assets/steal.jpg`) with a green glow and sparks, held for a moment before the raid opens.

The raid is now called Steal everywhere a player sees it ("STEAL!" banner, "another steal is coming").
Special tiles fit their vote photo exactly: the tile re-finds the current photo every frame (photos can be rebuilt or pushed down by the jar card), positions are measured from the real containing block, nothing tilts (the face-down tile pulses its glow instead of wiggling), and the Joker/Steal art fills the whole photo.

`cpfix.py`: tournaments that need other players (Crowd Championship, Sprint) are no longer offered in the Live games row on Vote, only in Compete. Crowd Championship and Quick Sprint picks stamp "✓ Right!" / "✗ Missed" on your photo (sparks on a right pick), the progress dots turn green/red, the Championship tip reads "Everyone gets the same 15 pairs · top 20% share the prize", and a finished Championship run opens a celebration pop ("You're in the money!" / "Great eye!" / "Run complete!", "9/15", place so far, results time) before the standings.
Vote screen: the crowd's % is bold in the "So close! / Missed it" box ("**57%** picked the other one").

Challenge special tile: about 1 in 25 right votes (when you have a photo at 70+) the special tile holds the Challenge card art (`build-skill/assets/challenge.jpg`, red hint glow on tap 2); after the reveal the head-to-head offer opens and the player chooses whether to play. Steal votes show as numbered 1 2 3 slots that fill with the photo that won each vote (gold ring = rival, blue = you), with the tally in screen order (rival – you). Lost results show the "You lost" box in soft red.

Every steal uses the same full-screen Steal (Live games tile, Payday receipt, Compete, win-backs); the old first-to-5 sheet is no longer used. Button-started steals use one of the 3 daily tries; Steal tiles while voting are free. Win-backs go straight to the vote: "WON BACK! · back in your gallery".

Live games row: Steal / Stolen tiles removed; the jackpot tile chip reads "💰 Pet challenge"; the Friend tile is WhatsApp green with a white icon.

`screens.py` redoes two screens to the user's mock-ups. Rematch: "REMATCH?", both photos with "Score 84" pills (tap yours to change photo), "<part> made the difference", "Choose your entry" $1/$2/$5 with the stars a win earns (doubled for a rematch), one gold Touch up row, green "Rematch for $2", "Win to earn 4 stars · double for a rematch". Quick Sprint: illustrated rival / you avatars (`assets/av_rival.jpg`, `av_you.jpg`; your profile photo replaces yours when set) with the eye % in a red / navy pill.

The Challenge special tile uses the user's head-to-head card art (`assets/challenge.jpg`). The 1 v 1 tile is gone from the Live games row (head-to-head now comes from the tile reveal); the row is Pet challenge and Friend.
Live games row: "💰 Pet challenge" and "🤝 Friend challenge".

Steals are a score face-off instead of a vote: the rival wall hides scores ("?", "Score hidden"); you pick the photo you think scores lowest; your best photo's score shows, theirs shakes as "?" then slams in with a flash and sparks; match or beat it to steal it ("79 beats 76!"). Win-backs compare your best photo with your held card the same way.

Payday receipt rows show each photo's tier and multiplier, for your photos and stolen cards: "💎 Diamond ×4 · 8 🟡 a vote" ("No tier ×1" under 70).

The Live games jackpot tile follows the category being voted on: voting "Best Nature & Seasons" shows "Nature challenge", "Best Pet" shows "Pet challenge".

`gstyle.py` restyles the Gallery to the user's binder mock-up: navy leather binder with gold stitching and round gold rings, cream page with "Pets Collection" + "1/3 filled" and a gold rule, gold-framed photo cards with a round score medallion and a name / tier / per-vote plaque inside the card, glossy empty sleeves, and the next collection as a navy leather card (photo, gold lock, "Travel Collection", "Opens at Gold").
Gallery binder rings are angled gold loops from the leather spine into a punched hole in the page margin.

Losing a steal shows a gold "✨ Touch up Milo · beat 77" button (opens Improve on your best photo) and a "Back to voting" link. Live games labels sit above the tile image instead of over it, and the "⚔️ 1 v 1 challenge" (head-to-head) tile is back in the row.

`ctafix.py`: the touch-up keeps one name from Improve to Before and after. While the welcome gift covers the first touch-up, the gold Improve button reads "Boost colour · Free 🎁" (not the 50-coin price); the selected touch-up row shows "↑" instead of a projected score the result rarely matched; the Before and after button reads "Use Boost colour · Gold 🥇" (was "Touch up · Unlock Gold") and stays navy because nothing more is spent there. Live `index.html` input: run it after `gstyle.py`.

`sprintic.py`: Sprint uses the pyramid icon everywhere (4 levels of 1 v 1): next to the title on its game screen (was a stopwatch), on the field tile (was a trophy) and on the Compete › Tournaments row. The game line reads "4 rounds of 1 v 1 · 16 photos".

`h2hopen.py`: no score locks on higher stakes. Head-to-head $5 and $10 (and tournament tiers) are open to any photo; the "🔒 80+ / 90+" chips are gone.

Lost games (`losetip.py`) now always lead with the gold "✨ Touch up <name>" button whenever the photo can still be touched up (was only under 75); "Play again" moves to the link. The Payday receipt (`jarpop.py`) no longer shows the "×2" multiplier badge next to "4 🪙 a vote".

Shield reveals use the user's navy Shield card art (`build-skill/assets/shield.jpg`, embedded by `votefx.py`), fitted inside the tile on a navy background. Showdown uses a race icon (5 pins racing to a chequered finish line, from the user's mock-up) on its Compete row, game screen and result (`sprintic.py`); the row reads "5 entries · top vote wins".

Live games Friend tile shows your own best photo (the one you'd play with) with a small green WhatsApp badge in the corner, instead of the plain green WhatsApp tile (`livegames.py`).

`qsicon.py`: Quick Sprint uses its rival / you avatars everywhere. Compete › Your eye shows the two avatars with their eye % pills on the Quick Sprint button (was two score rings), and Vote › Live games has a Quick Sprint tile after the 1 v 1 tile (avatars VS, "Win $3.20", "Your eye vs a rival", "Play · $2"); it is left out while the 🔥 streak Quick Sprint tile is showing.

Live games: the 1 v 1 tile is now called "⚔️ Head-to-head" (same name as its game screen and Compete) and always shows when you have a photo. Under 70 it reads "Get Milo to 70 · Then play for $1" with a gold "✨ Touch up" button that opens Improve; a photo already in a game reads "Milo is in a game" with a navy "See game". Sprint stays out of Live games because it isn't instant (`qsicon.py`).

`names.py`: games are named by what competes (user chose option A). Your photo competes: Head-to-head is now **Photo Duel**, Sprint is now **Photo Knockout**. Your judging competes: Quick Sprint is now **Judge Duel**. "Crowd Sprint" labels read Crowd Championship. It swaps the text across the whole app (code comparisons change on both sides); lower-case ids such as `'sprint'` are untouched. Run it last.

Compete tabs use the game families: "📷 Photo games | 🎯 Judge games" (was Your photo | Your eye), and the judge card's label reads "Your judge score" (`names.py`). The Judge Duel avatars on the Compete button sit in round frames (`qsicon.py`).

`jartext.py`: the coin jar card on Vote says plainly whose photo earned what (user chose option A): "Milo earned you 16 coins" / "Players voted for it" / fill bar / "Full in 1h 5m", a "Your photo" label on the picture, and the gold button reads "Collect +16" (was "A voter picked Milo · Jar full in …").

Judge Duel result screen uses the same rival / you avatars as its game screen (score such as "6/10" in each pill, gold WINNER tag on top) instead of score rings; the loss tip reads "Vote more to sharpen your judging" (`qsicon.py`).

The upgrade card on Vote matches the coin jar card: "Milo can reach Diamond" / "71 → 80 · 8 coins a vote", a "Your photo" label on the picture, and a gold "Improve" button with the cost ("120 🪙") under it (was "Milo’s upgrade is ready · 71 → 80 for Diamond · 120 c…") (`jartext.py`).

The "Your photo" label on the coin jar and upgrade cards was removed (user decision).

`judgecard.py`: the judge card (tap the 🔥 pill) follows the user's "Judge status" mock-up: a Current rank card (medallion, rank, "34% accuracy", "You picked the crowd favourite in 11 of your last 32 votes."), a Rank progression ladder of the four ranks (Good Eye 👁️, Sharp Eye 🦅 65%, Expert 🏅 75% +1 coin a correct vote, Master 👑 85% +2) marked Current / Next / Top rank, League position and Judging streak tiles, and one navy "Keep voting" button. The goal rows and 3-row league list are gone; the 8-of-10 bonus still pays.

`galfix.py`: a Gallery binder page with no photos yet keeps its layout. The empty sleeves on the first row had no height, so their "+ Add a home photo" labels sat on the page title; empty sleeves now keep a filled card's height.

The coin jar card was simplified (user mark-up): no "Players voted for it" line, and the button reads just "Collect" because the amount is already in the title (`jartext.py`).

The Photo Duel special-tile card art now reads "PHOTO DUEL · Your photo vs a rival's" (was "HEAD OR HEAD · Face a rival in a duel"): `build-skill/assets/challenge.jpg` was relettered; the original art is kept as `assets/challenge_original.jpg`. Its alt text matches (`names.py`).

The Collect and Improve buttons on the Vote top card use the app's shared button font ("Nunito Sans" bold, like the other buttons in that spot) instead of the serif title font (`jartext.py`).

`audit1.py`: fixes from the full play-through audit against the style guide in CLAUDE.md: pop-up buttons in the shared button font (no serif capitals); navy Continue on the age question; Payday reads "Earned by your photos in the last …" with a shorter "Steal a card · 3 free tries"; Add cash has no duplicate "Shop" heading or "blue ribbon" wording; the repeated sign-up sentence is gone; the jackpot screen is titled "Pet challenge" like its tile; judge wording ("You vs another judge", "Similar judge"); profile "Spend coins" (was Coin store); Crowd Championship shows your judge avatar.

`signup.py` (user decisions): no sign-up coin bonus (the first touch-up is the welcome gift); sign-up from a touch-up reads "Save Milo’s touch-up · Create your free account so your photo and coins stay yours." with no bonus box or coin burst, and the "Welcome bonus when you sign up" banner is gone. The profile sheet keeps two buttons (Hall of Fame, Spend coins); Competitions is gone. The "Add 2 more Pets photos" top card's line is shortened to "Each photo earns on votes" (`jartext.py`).

`shields.py` (user chose A for both): stolen cards are trophies. They no longer fill a collection's Gold slots; they show in a "🃏 Trophies" row on their collection's binder page and still earn coins. Shields are earned (special tile, every 3-day streak, every judge rank-up from Sharp Eye; hold up to 3), never bought, and placed on a card from the 🛡 pill sheet or the Gallery "🛡 Shield Milo" chip. An overnight steal aimed at a shielded card is blocked and the shield breaks, with a "Shield held!" pop ("Leo tried to steal Milo…"); unplaced shields no longer block anything. About 1 in 2 steal walls has a rival card marked "🛡 Shielded" that can't be picked.

`cmpquick.py` (user chose option B): Compete › Photo games no longer repeats the Live games. It keeps Daily jackpots and Tournaments (Photo Knockout, Showdown), then one small "⚡ Quick games" row (Photo Duel · Judge Duel · Friend). The big Photo Duel card, Challenge a friend row, incoming-challenge row, Card challenges and Clubs link are gone. The Judge games tab is unchanged.

`shieldfx.py`: the special tile hides while a sheet or pop-up is open (it used to sit on top of the Shields sheet). Revealing a Shield flies a gold shield from the tile into the 🛡 pill, which glows. Right after any shield is earned (tile, 3-day streak, judge rank-up) a "New shield!" sheet asks you to place it ("Put it on your best card. It blocks one steal while you're away." · "🛡 Shield Milo" · "Later"); with one still unplaced it asks again once a day on Vote.

Shields are won only from the special tile while voting (user decision): 3-day streaks and judge rank-ups no longer give shields, and the Shields sheet reads "Win shields from ✨ special tiles while you vote." (`shields.py`, `shieldfx.py`).

The 🔥 streak tile in Live games is a Judge Duel tile (avatars, "🎯 Judge Duel" chip, gold) with "🔥 5 right in a row" as its line, so it says which game it opens (`qsicon.py`). `tilefit.py`: special-tile card art (Jokers, Steal, Photo Duel, Shield) shows the whole card inside the vote photo frame on a dark background instead of being cropped.

Improve after a touch-up: the picked row keeps its current score ("65 ↑") and the line under the score says what the photo is now ("Milo is 🥇 Gold · earns 4 coins a vote") or what the picked touch-up could make it ("Fix lighting could make Milo 💎 Diamond · 8 coins a vote"); it used to read "Diamond photos earn you 8 per vote" while Milo was still Gold, which looked like the touch-up hadn't counted (`ctafix.py`). The "Milo can reach Diamond" card on Vote has a plain "Improve" button with no coin price; the cost shows on the Improve screen (`jartext.py`, user decision).

`jduel.py`: a Judge Duel special tile while voting, using the user's card art (`build-skill/assets/judgeduel.jpg`). About 1 in 25 right votes; no photo needed. Three taps crack it open with a blue-and-red glow and sparks, then the Judge Duel game screen opens and the player chooses whether to play.

`cmpjudge.py`: Compete › Judge games matches the Photo games tab: the judge score card, the "1 v 1 now" Judge Duel card and the "Every vote trains your eye" link are gone; the tab reads Tournaments (Crowd Championship) then one "⚡ Quick games" row (Judge Duel · Photo Duel).

Every steal wall now has one rival card behind a glowing blue shield ("🛡 Shielded"); tapping it bounces off ("Hilltop village is shielded · pick another"), and the hint line says "🛡 Shielded cards can't be stolen · shields from ✨ special tiles protect yours too" (`shields.py`).

Tapping the "Milo can reach Diamond" card or its Improve button on Vote opens the Improve screen on Milo directly (it used to open Milo's card in the Gallery first) (`jartext.py`).

`winback.py` (user chose "win it back"): every "Win Palm garden back" opens a $1 Photo Duel against the stealer: the stolen card (held by Emma) vs your best photo, "Winner takes $1.70 + card", green "Win it back · $1". A short simulated vote decides it (your score vs the card's score sets the odds). Win: the card returns and $1.70 goes to your cash. Lose: "So close! Emma kept Palm garden" with a gold "Touch up Milo" button. Free steal tries stay for stealing new cards.

Win-back (user chose option A): the stealer never bets. "Win it back · $1" is a normal Photo Duel against a rival who chose to play (close to your score), with your best photo from the stolen card's category (or your best photo). Win: $1.70 plus the card back from the stealer. Lose: the card stays, gold "Touch up Milo" (`winback.py`).

`steal2.py`: Compete is one list (the Judge games tab is gone): Daily jackpots, Tournaments (Photo Knockout, Showdown, Crowd Championship "Judges vs the crowd"), then Quick games. A missed vote reads "Missed it · 41% picked this one too" (how many agreed with you). Steal walls show no shields up front; about 1 in 3 steals, the card you pick turns out to be shielded (it bounces, a shield slams on, "Sorry, Sun through cloud is shielded", nothing stolen), then a sheet offers "🛡 Shield Milo" (or how to win a shield). An unopened special tile hides when you leave Vote. The old always-visible shielded card on the wall is removed from `shields.py`.

Crowd Championship is removed (user decision): no Compete row (`steal2.py`); its Live games tile was already off and its reminder only fires for a booked place, which can no longer be made.

Steals are limited to collections you have a photo in (user chose option A, `steal2.py`). Cards from other collections show greyed with a lock ("🔒 Add a travel photo"); tapping one closes the steal and opens "Add a travel photo" ("Add your own travel photo to open the Travel collection. Then you can steal Travel cards like Infinity sunset…"). Every wall has at least one card you can steal, and surprise shields only land on those.

The Gallery next-collection tile shows the reward for filling the current collection: "🎟️ Free $1 entry · opens at Gold" (was "Opens at Gold"); filling a collection to Gold already paid a free $1 cash entry (`steal2.py`).

`awaypop.py`: coming back after a card was stolen shows the stolen photo with a 🦝 badge, "Leo stole Milo!", "While you were away, Leo won Milo 5–4. You keep the coins it already earned." and how to protect ("🛡 You have 1 shield: put one on Cleo so it can't happen again", or "Win shields from ✨ special tiles while you vote to stop steals"). Two actions: green "Win Milo back · $1" and "🛡 Shield Cleo" (or "Back to voting" with no shield).

Steal locks are now a surprise, styled like the shield reveal (user request): the wall shows no locks; picking a card from a collection you have not started shakes it, a 🔒 slams on ("🔒 Home collection", "Add a home photo to steal this"), then a sheet: "Palm garden is in Home" · "You can only steal from collections you have started…" · "📷 Add a home photo" · "Back to voting" (`steal2.py`).

`missscore.py` (user decision): on a missed vote, only the photo you picked (the one that lost) reveals its score, popping in on its level medal in the top corner (🥇 Gold, 💎 Diamond, 🏆 Platinum tint and icon behind the number; a plain cream medal under 70).

The missed-vote score reveal (`missscore.py`) was reversed (user decision) and is no longer in the build.

`polish2.py`: the daily jackpot game is "Jackpot Duel" everywhere (Live games tile "💰 Jackpot Duel", game screen "🐾 Pet Jackpot Duel", live vote and result screens, "@kim.selfies beat you in a Jackpot Duel" pop, Rematch "Jackpot Duel · the Nature ribbon is still up for grabs"). Live 1 v 1 votes have suspense: about 10 seconds instead of 3, "🔥 Final votes…" for the last three, "⚖️ Neck and neck!" when close, "⚡ Deciding vote…" with a long pause. Shields: the Shields sheet lists protected photos as cards ("🛡 Falls is protected"); placing a shield shows the photo with a shield flying from the 🛡 pill onto it; the Gallery shield badge is bigger.

`rules.py`: every game's first screen has a "How to win" box with three short numbered steps (Jackpot Duel, Photo Duel, Judge Duel, Photo Knockout, Showdown, Win it back), replacing the one-line description so the screen stays the same length. Compete's jackpot section is called "💰 Jackpot Duels" and its rules sheet "How Jackpot Duels work".

`sdrace.py`: Showdown is shown as a photo race (taken from the PhotoPicks race track). While voting: five lanes on a navy track with a chequered finish line, each photo a round runner moving forward with its vote share, places (1st–5th) on the runners, the leader bobbing, your lane gold, "LIVE · The race is on". At the end the runners sprint to the line, "📸 PHOTO FINISH" flashes, then the result list shows. The prize box's first label reads "All entries" (it was showing "PRIZE PRIZE"). The "How to win" box only shows on game screens, not on results (`rules.py`).

`holdpop.py`: after a touch-up the score counts up on Improve (about 1.4 s, easing, with a glow) and any pop-up (level-up such as "Milo is Gold!", collection complete, coin milestones) waits until the count-up has finished (user report: the pop flashed up before the score moved).

`brandfix.py`: the recently added sheets (steal lock, shields, shield offer, Judge status) use the app's standard button navy (#2D4E86) instead of near-black #14213D, and their round 🔒/🛡 icon is a gold medal instead of a near-black disc.

`photoname.py` (user chose A): photo names stand out in sentences and titles: bold italics in the app's burgundy title colour (#8E2530), gold on the dark steal screen. Applies in pop-ups, sheets, the top-of-Vote card and the steal screen; buttons and photo-card labels are left as they are.

`shortcoins.py`: on Improve, when you can't afford the touch-up, the button stays the gold touch-up button ("Soften background · 20 / 120 🪙") with a fill showing progress, instead of a navy "Need 100 more coins · Vote to earn" that jumped straight to Vote. Tapping it opens a sheet: "100 more coins to soften background", how coins are earned, a progress bar, navy "Vote to earn coins" and "Not now".

Steal reveals build up before the surprise (`steal2.py`): the picked card lifts and wobbles, "🦝 Stealing…" / "Almost…" with a filling bar for about 1.7 s, a white flash, then the 🛡 or 🔒 slams on; the sheet follows after 2.2 s. The shield offer no longer says "No shields yet" when all your photos are already protected. Player names (Emma, @kim.selfies) are bold navy, not italic, so a person never looks like a photo (`photoname.py`).

`onboard.py` (user chose option A): the first run is 3 steps. No age or interests screens (everyone gets the cream look). Landing: "Your photos could win real cash · Get your first photo scored free", one navy "📷 Choose your photo" and "or try one of ours" with three upright sample photos (Pets, Baking, Family). Name and category on one sheet: the name box plus "🐾 Looks like Pets · change" when we can guess (a sample, or your last category), otherwise a one-tap "What's in it?" row; the later "Pick your photo's category" screen no longer appears. Sign-up has one required tick box, "I'm 18 or over". The Before and after status line reads "This makes Milo 🥇 Gold · 4 coins a vote".

Touch-up timing (`holdpop.py`): the score counts up for 1.8 s and pop-ups wait 2.6 s; the collection map no longer opens by itself within 20 s of a touch-up or over Improve (it waits for a calm visit to the Gallery page; tapping the map badge always opens it).

`vgtint.py`: the three top-of-Vote cards each have their own tint: coins to collect warm gold (gold Collect), upgrade cool blue (gold Improve), add a photo soft rose with a navy Add button (free action; it was gold).

`coinlist.py` (user decision): the coin sheet's "Practise for coins" lists the three quick live games in coins: Challenge a friend · coins, Photo Duel · coins (back again) and Judge Duel · coins; the cash line reads "Play them for cash: Photo Duel $1 · Judge Duel $2 · Friend $1".

`chestfix.py` (user decision: max 500): the 10-in-a-row chest pays fixed coins, no longer multiplied by the x10 streak: Common 150 (50%) · Rare 250 (30%) · Epic 350 (15%) · Legendary 500 (5%), with amounts on the odds line. The chest's "2x coins on your next 10 votes" is removed (on top of the x10 streak it could add 500 more). Fixes the vote freeze after the chest: the 2x boost crashed the next vote.

`tileart.py` (user's new art): the special tiles revealed while voting use the new art in `assets/`: Joker 20 / 50 / 100, Steal, Judge Duel, Photo Duel (`challenge.jpg`), plus a new **2x Voting** tile (`x2vote.jpg`, about 1 in 25 right votes, never while one is running): coins are doubled on your next 10 votes, with a small gold "2× | N" tag inside the coin pill showing the votes left (tap it for a one-line explanation; no floating chip, user decision). The 10-in-a-row chest shows the Big Chest art (`chest.jpg`) and glows by rarity as you tap. The Shield tile and the "New shield!" prompt use the new Shield art (`shield.jpg`). Old art kept as `*_v1.jpg` / `challenge_v2.jpg`. The script swaps the older art baked in at the `votefx.py` stage itself, so `build.sh` alone picks it up.

`goalicon.py` (user feedback): the medal next to "Goal 80 / 90" on the Improve screen is bigger, matching the goal number.

`platsafe.py` (user decision: at 90 a photo is permanently shielded): the rule already existed (`isSafe`: 90+ cards are never stolen, and rivals' 90+ cards can't be stolen either); this makes it visible. The Coins per level sheet's Platinum row adds "🛡 Never stolen"; the Improve line reads "… could make Sterling 🏆 Platinum · never stolen" / "Sterling is 🏆 Platinum · 🛡 never stolen"; the gallery's "🛡 Safe" label on Platinum photos turns gold; a shield already on a photo that reaches 90 goes back to the player with a toast.

`payfit.py` (user feedback: stolen cards not fitting): the Payday pop-up fits on a phone however many cards you own. Each section shows its top earners by coins (2 stolen cards; 2 of your photos, or 3 with no stolen cards); the rest fold into one slim "+ N more cards   +12" line. Rows are more compact and the "Stealing earned you +N extra" line is dropped (each card shows its coins).

`jpstars.py` (user request): a gold ⭐ pill on the top bar shows today's Jackpot Duel stars (all jackpots added up) and bumps when you win one. Tap it for the Jackpot Duels sheet: your stars and when jackpots pay, "How to win" in 3 steps, "Most stars wins 30% · every ⭐ shares 70%", then the same jackpot cards as Compete (user decision): the prize over the top photo (the ribbon holder's, or yours when you hold it), your stars today, and the entry button (green "From $1", or "Add photo"). Jackpots where you have stars come first; a card opens that Jackpot Duel. "See all in Compete" is the link. Compete's jackpot cards also show the top photo now (user decision A), so both screens match. Instructions rewritten in plain words (user feedback): "Enter your photo · from $1 / Voters pick yours or the ribbon holder's / Win and get 1 ⭐ per $1 you entered", then a gold "At midnight the jackpot pays out" box: "🏆 Most stars takes 30%" and "⭐ 70% split by stars · more stars, more cash". The Jackpot Duel screens use the same wording ("70% split by stars", "Win 1 ⭐ per $1"). More spacing between sections; cards are a little shorter in the sheet so it fits a phone screen.

`cardcta.py` (user preference): every jackpot card (Compete and the ⭐ Jackpot Duels sheet) puts its button under the photo instead of on it. The photo keeps the category chip, your stars and the prize; below it a full-width button: green "From $1" (cash) when you can play, navy "Add photo" / "Needs 70" (free) when you can't. Hierarchy (user feedback): the prize is the biggest thing on the photo, alone at the bottom so prizes line up across cards; your stars are a small gold "★ 3" chip top-right, opposite the category (user decision A). The Jackpot Duel screen shows the ribbon holder's stars as the same gold chip on their photo (at least 1 per win: taking the ribbon plus each defence); its step 3 reads "Win 1 ⭐ per $1 · stars split the jackpot".

`iconfit.py` (user feedback): photo status icons are consistent. Before and after shows the score as just the number (no medal beside it; the line under it already says "Sterling is 🥇 Gold"), like the Improve screen, and the goal's next-level icon is the same large size as on Improve. The Vote card's "Improve" / "Collect" button grows to fit its text (it was capped at 92px, too narrow for "Improve") with one text size, and the line under the card title wraps instead of being cut with "…".

`lockfmt.py` (user feedback: formatting): the "locked collection" steal pop-up follows the style guide. The card you tried to steal, greyed with a gold 🔒 badge; one title "Nature is locked"; one line "Add a nature photo to steal cards like *Hilltop village* · 8 coins a vote"; navy "📷 Add a nature photo" (free) and "Back to voting". Replaces the gold lock circle, the long mixed title, the 4-line paragraph and the repeat card.

`newbjd.py` (user feedback: Judge Duel came too early for a newbie): Judge Duel waits until the player has a judge score (20 votes, `JG_MIN`). Until then the Judge Duel special tile isn't rolled while voting and the Live games row on Vote leaves it out; Compete's Quick games still list it.

`tutorial.py` (user request; 4-card layout from the user's design): an animated "How Yofi works" tutorial, 6 cards (the user's later design added two at the start: "Build your Pets collection", where your photo flies into the third empty slot and "3 / 3 ✓ Pets complete" pops, and "Milo got a vote!", where a green tick lands on your photo, "+4" pops and the wallet counts 0 → 4 coins). Each card has a step chip (1/6, plus 18+ on the cash card), one title, one line, an animated scene and the button; Skip is always there and swiping works. 3 Pick the crowd favourite (a finger taps a photo, "64% picked this", +5 coins fly to the coin balance; footer "Match the crowd to earn coins."). 4 Give your photo a touch-up (a sparkle sweeps over your photo, it brightens, 68 → 71 counts up, a "71 · Gold" laurel badge pops; "Higher scores earn more coins per vote."). 5 Capture their photo (Yours 82 vs Rival 75; the rival photo flies into your gallery's empty slot and pops +4 coins). 6 Play a cash duel (real votes fill the bars; Entry $1.00, Winner gets $1.70 lights up green; "Start voting for free"). Changes from the design: "Capture" naming; Next on cards 2 and 3 (sending a new player into a feature mid-tutorial would skip the cash card); no repeated photos; UK spelling. Look: a warm gold panel with turning rays, a glow and confetti, between the balances and the bottom menu, lighting up the coin balance, Gallery tab, or cash balance and Compete. Each scene sizes itself to its card's text. Opens once, the first time a signed-in player reaches Vote; also from "▶ How it works · 20 sec" on the landing screen.

`rename.py` (user decision A): "steal" is renamed "capture" in everything the player sees: "Capture a card", "Leo captured *Milo*!", "Captured cards", "blocks one capture", "📸 Capturing…" (the 🦝 thief emoji becomes 📸). It rewrites the rendered text (text, alt, aria-label, title), so code names (stealSheet, kind 'steal', CSS classes) keep working; the photo report reason "Not their photo (stolen or copied)" keeps its wording. The tile art is relettered CAPTURE (`assets/capture.jpg`; the STEAL art is kept as `steal_v2.jpg`).

`catfix.py` (user request: photos in the right categories): the 21 sample photos are retagged with the app's categories and every screen looks them up the same way: Pets (6), Family (Best friends, Disco star, Big eyes), Travel (Quiet cove, Infinity sunset, Skyline glow, Inside the barrel), Nature (Pine road, Sun through cloud, Hilltop village, Eye contact), Garden (Palm garden, Almond blossom), Home (Pool with a view), Kitchen (Night market). Before, Nature, Garden and Home pulled people photos and the surfer was "Best Garden & Flowers". Vote pairs now come from the category in their heading; a category with fewer than 3 photos sits out of voting so one pair doesn't repeat. The food category is called Kitchen everywhere (was Baking in the gallery and upload). Landing samples: Pets (Sunset smile), Family (Best friends), Nature (Pine road).

`catcheck.py` (user request: block bad category picks): on "Score my photo", Claude looks at the photo (the artifact's `sample` capability; publish with `capabilities: {sample: {images: true}}`) and lists every category it fits. If the chosen one isn't among them the upload is blocked: "This looks like 🧁 Kitchen · Grilled food on a platter · not 🐾 Pets", navy "Put it in Kitchen", link "Choose another photo". If the check can't run (Claude not allowed, unavailable, an error) the photo goes through. The first check asks the viewer to allow Claude for the page and uses the viewer's Claude usage. The category chip now reads "🐾 Pets · change" (it said "Looks like Pets" without looking at the photo).

`dupseed.py` (user feedback: no duplicate photos): after each upload the photo is compared with the sample library by a small 8x8 brightness fingerprint; a match (a player who uploaded one of Yofi's samples) is stored as `p.seedSrc`, and every "is this the player's photo?" check (captures, jackpot and duel rivals, Vote pairs, the tutorial) treats that sample as theirs, so a player never meets their own photo as someone else's. The tutorial (tutorial.py) also uses each photo once: your category for the shelf, vote, capture and duel cards, another category's pair for the judging card.

`heldslot.py` (user request): a captured photo keeps its gallery slot until you win it back. The first empty slot in its collection shows the photo greyed with a red "Captured" ribbon, its name, "@leo_snaps has it" and a green "Win it back · $1" button (the $1 Photo Duel from winback.py; tapping the slot opens it too). With no other photo to duel with, the button is a navy "Add a pet photo to win it back" that opens upload in that category. The old banner above the collection is removed.

`awaypop.py` update (user check: "while you were gone" pop): the come-back pop ("Leo captured *Milo*! While you were away, Leo won Milo 5–3…", coins earned, shield tip) now handles a player whose only photo was taken: the main button is navy "Add a pet photo to win it back" (opens upload in that category) instead of a Win it back duel they can't play.

`shieldtip.py` (user feedback: "you win shields by voting"): every "Win shields from ✨ special tiles while you vote" line now reads "Win shields by voting" (the come-back pop adds "· each one stops a capture"), with the gold Shield art as its icon instead of the 🛡 emoji.

`catcheck.py` update (user request: scan after upload): the check starts as soon as the photo is uploaded (the name sheet opens, "🔍 Checking your photo…"). With no category chosen the best match is picked ("Looks like Pets · change"); with a wrong one a suggestion appears under the category: "This looks like 🧁 Kitchen · Grilled food on a platter · not 🐾 Pets" + navy "Switch to Kitchen". It re-checks when the player changes the category by hand. The Score my photo block stays as a backstop and reuses the same result, so it doesn't wait twice.

`tutorial.py` update (user's tutorial designs for cards 4 and 5): card 4 is "Your score went up!" (sparkle sweep, "71 · Gold" laurel badge, 68 → 71, a green "+3 points" pill, then "Gold unlocked! Earn more coins per vote."); card 5 is "You captured Maya's photo!" (the photo lifts out of Maya's dashed gallery slot, which then reads "Captured by you"; a gold arrow curves down to the ringed "Your gallery" page where it lands next to yours, 82 and 75, with a red "Captured from Maya" ribbon and sparkles). Each scene is now sized by its real height so nothing overlaps the titles. rename.py also turns "STOLEN" into "CAPTURED" (the capture win banner still said STOLEN!).

`samecat.py` (user feedback: duels dealing photos from other categories; a profile picture filed in Pets): rival pickers (Photo Duel, Jackpot Duel cards, duel kings) no longer fall back to the whole library when a category runs short; saved rivals from another category are dropped; an older override in compete.py that pointed Garden at Nature photos and Home at Travel photos is corrected. The upload sheet no longer preselects your last category (the scan picks it, or the player does), and Claude is told selfies, profile pictures and portraits are Family.

`jptile.py` (user request): a Jackpot Duel special tile while voting (`assets/jackpotduel.jpg`, about 1 in 25 right votes). Cracked open with a gold-and-pink burst, it opens that category's Jackpot Duel screen when you have a photo ready (70+), otherwise the ⭐ Jackpot Duels sheet (how to win + every jackpot).

`gamesbtn.py` (user decision B, step 1): the Compete tab becomes a raised gold 🏆 "Games" circle in the centre of the bottom menu (Vote · Games · Gallery), with a red count of games live right now. It opens the same Compete screen; nothing else moves yet.

`livenow.py` (user idea): the live games move off Vote (the "Live games" row is hidden) and lead the Games screen as "⚡ Live now": big swipeable navy cards with a pulsing LIVE tag, the photos or judge avatars with VS, the prize in big gold ("Win $1.70"), one line and a green Play button: Photo Duel, Judge Duel (after 20 votes) and Challenge a friend. Replaces the small "Quick games" row.

`earncard.py` (user-approved mock-up): the top-of-Vote card becomes the earnings card, same height in every state, with a fan of the photos earning for you (yours with 🛡 when shielded, captured ones with a red corner, a captured one of yours greyed with WIN BACK). States, most important first: captured (rose, green "Win back · $1", or navy Add with no other photo), earning (gold, "4 photos earning · 16 🪙 every vote", gold "Collect +30"), improve (blue, ⬆ on the photo, "Milo can reach Diamond · Then 8 🪙 a vote", gold Improve), add (rose, + slots, navy Add), quiet (no button). When a vote's coins come in, the photo that earned hops forward with a gold ring and "+4 🪙", and Collect ticks up; no pop-up. The old card (#vgGoal) is kept hidden and still decides and runs Improve / Add.

`earncard.py` polish (user feedback: match the mock-up): gold 🪙 coins like the mock-up, a fixed minimum height, the captured state reads "*Stare‑down* captured · by @leo_snaps" (hyphenated names stay on one line).

`earncard.py` fix (user feedback: photos jumping on vote): the vote screen is redrawn after every vote and the earnings card used to come back up to 0.4 s later, so the photos jumped about 110px up and back. The card is now put back in the same moment (MutationObserver on #judge), has one fixed height (102px) in every state, and the vote heading has a fixed minimum height; the photos stay in place across votes.

`stakelab.py` (user feedback: "betting has nothing to do with levels"; "why is tiger against a sunset"): stake buttons show the stake and the prize instead of photo levels: Photo Duel challenge "$1 · win $1.70 / $5 · win $8.50 / $10 · win $17 / $20 · win $34"; tournament entry "$1 / $5 / $10 / $20 · entry". The tiger close-up (the only wildlife photo) leaves Nature, so it no longer turns up in votes or duels.

`capone.py` (user request: "with capture always have 1 available"): every capture wall holds at least one card from a collection you've started (if the usual pool has none left, one is dealt from that category again), and the surprise shield only lands when two or more cards are open, so one open card always stays winnable.

## duelpick.py — choose your duel photo
Photo Duel, the challenge duel and Jackpot Duel still start with your best photo. When more than one photo can play (70+, not captured; for a jackpot, only that category), a navy "⇄ Change" chip sits on your photo. Tapping it shows a strip of those photos with scores; picking one re-opens the duel with it and deals the rival from that photo's category. A Jackpot Duel choice is remembered per jackpot (`S.jpPick`).

## judgecup.py — hourly judge tournaments, played any time in the hour
- **Crowd Championship:** 20 live pairs, 1 point per right pick and 2 for a close vote; most points wins (ties: first to finish); top 20% share the prize.
- **Streak Championship (new):** 20 live pairs, a miss resets your run; longest run wins (ties: more right, then first to finish). Winner takes the prize; once 20+ play, the top 3 split it 60/25/15.
- Both: $2 a run, open all hour, replay as often as you like (best run counts), a live leaderboard and a prize that grows as players join, a reminder 10 minutes before the close, and final standings and payout when the hour ends. Each player gets their own pairs, with the same mix for everyone (14 clear, 6 close).
- Simulated: the other players, their scores, field size and the crowd's share on each pair.
- Update: Streak Championship has a **Lock** button from a run of 2 (it shows the place you'd get, e.g. "Lock 🔥 5 · 4th of 34"). Locking ends the run, and pick 20 locks automatically; the longest locked run wins. During a run both games show the score, the prize so far and your place (Crowd: "on pace for"). Both entry screens have the shared "How to win" box.
- Update: the entry screens show a short leaderboard (top 3 with prizes, and your row once you've played) under a line saying what it takes to lead ("Lock 🔥 9 to take the lead"), instead of the trophy-vs-you tiles.
- Update: new intro screen for both championships (user design, in the app's cream/navy/gold): trophy between two photos, prize plaque, "Ends in · N entered", "Can you beat 8 in a row?" (Crowd: "…28 points?"), a three-step How it works row, a leaderboard with medals, prizes and your row, the payout pill, and one green "Play · $2" button.

## tutorial.py update — card 6 is now "Win cash in Games"
The last tutorial card showed only the old $1 cash duel. It now shows the Games hub: Photo Duel ($1 → $1.70), Jackpot Duel (win ⭐, share the jackpot) and Streak Championship (pick the crowd's choice, beat the leader's run), sliding in one by one, with "All in 🏆 Games ▼" pointing at the Games button.

## jpfirst.py — Games: Jackpot Duels first
Jackpot Duels are the top row at the size the Live now cards were. Each card has the photo with its category chip and ribbon, "💰 Jackpot Duel", the jackpot in big gold with the leader's stars once beside it ("🏆 ★ 29", yellow star), one line "Pays at midnight", and "Play · from $1". Live now sits second, 30% smaller (photo 105px, no sub-line).
- Update: once you have stars in a jackpot, a "You ★ 2" tag sits on that card's photo (bottom left), next to the leader's "🏆 ★ 29" by the prize.

## scenes.py — themed vote scenes, unlocked per collection
The user's painted scenes (assets/scene_*.jpg): Pets = Dog Park, Travel = Riviera Harbour, Nature = Alpine Lake, Family = Sunday Picnic, Garden = Rose Garden, Kitchen = Sunny Kitchen (Home still to come). A scene unlocks when that collection first reaches Gold. On Vote, the pair you're judging shows in its category's scene if unlocked (plain cream otherwise), with a cream wash at the top and a soft glow behind the title so text stays readable. The Gold collection pop shows "New vote scene! · Dog Park". The vote photos now look like prints on every Vote screen: thick warm-white frame, -2°/+2° tilt, soft shadow; your pick gets a navy ring. Test hook: window.__scnAll = 1.
- Update: you start with the scene of the category you begin with (your first photo's category, kept once set; before any photo, the first collection's scene). Pairs from categories you haven't unlocked show in your starting scene instead of plain cream.
- Update (match the user's mock-up): no haze over the scene (only a light fade behind the header), frosted balance pills and menu, thicker brighter frames, a white ring on the VS badge, smaller see-through report flags, and photos about 15% narrower on scene screens so the scene shows around them.
- Update: Home scene added (Reading Corner, the user's art), so all seven collections now have a scene.

## landjp.py — landing page shows today's jackpots
The landing page's "Recent winners" strip (stock-looking photos with $250 / $200) is replaced by "Today's jackpots": the same cards as in Games (photo with category and ribbon, jackpot, the leader's stars, "Pays at midnight"), biggest first. Each card's navy "Add your Pet photo" button starts the upload in that category.
- Update: on scene screens "Which is better?" and the line under it sit on a frosted cream panel (like the balance pills), title on one line, so they read clearly over any scene.

## login.py — a real "Log in" screen
"Log in" on the landing page (for a browser with no saved player) used to open the sign-up form "Save your photo and coins". It now opens "Welcome back": one field (username or email), a navy "Log in" button and "New here? Create account". Logging in lands you on Vote with "👋 Welcome back, @name". Simulated: no server or password; photos and coins live in the browser you played in, and the test page and live link keep separate saves.
- Update: on phones with a home-bar gap, the menu's cream now fills the gap under the bottom menu (the scene used to show through as a strip below it).
- Update (fold fix): the vote photos shrink their height to the room left so they always end above the bottom menu, on any phone (iPhone SE to Pro Max). Tighter title panel; on narrow phones (≤360px) a smaller photo fan on the earnings card, smaller category line and no divider by the streak dots, so nothing overflows.
- Update: on scene screens the top pills (18+, streak 🔥, shields 🛡, stars ⭐) get solid cream/gold backgrounds and a shadow so they stand out. The earnings card's Collect button now pulses (grows, gold glow ring) with a light shine sweeping across, whenever there are coins to collect.
- Update: Games became one list (the Photo/Judge tabs are hidden), which left both championships unreachable. They now have their own "🎯 Judge championships · Every hour" section under Tournaments, with live prize and time left.

## nohof.py — Hall of Fame removed
Tapping the Yofi logo no longer opens the Hall of Fame (a leaderboard of made-up names), and its "🏆 Hall of Fame" button is gone from the profile menu.
- Update: Jackpot Duel cards in Games are 15% smaller (255px wide, 128px photo, smaller prize, stars chip and button), so Live now starts on the first screen.

## capfront.py — captured photos stand out on the earnings card
For 15 votes after a capture, the captured photo moves to the front of the fan with a glowing gold border and a 📸 badge, and the card reads "📸 *Sunny* captured! · from @maya.snaps". After that it sits in the fan like any photo but keeps its 📸 badge (replacing the tiny red corner).

## collboard.py — option B: every collection open, "Your collections" board instead of the map
Every collection is open from the start; any photo you add or capture starts its collection (no 🔒 gallery tabs, no "opens after Pets", no "choose your next collection"). The map becomes "Your collections" (from the 🗺 badge, never on its own): a navy "next step" bar for the started collection closest to Gold, and a tile per collection with its 3 photo slots and scores, empty "+" slots, what's left ("Add 1 · improve 63 to 70"), a progress bar, and its scene behind it (faint with "🔒 Scene at Gold" until earned). Tapping a tile opens that collection, or the upload for an empty one. The capture wall no longer locks cards from collections you haven't started.
- Update: the gallery's 4th "next collection" tile is removed (nothing is locked now, and it was garbled). The collections board counts a collection's 3 slots the same way as the gallery: captured photos are trophies, not slot photos.

## raidcoins.py — raids take coins, never photos (Coin Master pattern)
The raid wall shows "RAID! · Leo's gallery · 🪙 558 · up to 112 to take". Pick the photo you think scores lowest; beat it and you take 10–20% of the rival's coins (max 150): "RAIDED! +92 🪙 · Leo's photos stay theirs". Getting raided while away takes 10–20% of your coins (max 150), never a photo; a shield blocks it. The "while you were away" pop and the pink card above the vote say "Leo raided you · took 105 🪙" with green "Get it back · $1" (a Photo Duel vs the raider: win $1.70 + your coins back). Player-facing "steal"/"capture" words now read "raid"; captured photos returned to their owners; tutorial card 5 is "Raid a rival's coins!". Simulated: rival coin balances and the revenge votes.

## raidstyle.py — raid screens in the user's "Photo Raid / Photo Duel" design
Step 1 "PHOTO RAID" (1 CHOOSE • 2 DUEL): your photo framed at the top with its score, the rival's gallery row with their coins and what you can take, "Choose 1 photo to raid", three framed photos with a tick circle (tap selects; it no longer starts straight away), gold "START PHOTO DUEL". Step 2 "PHOTO DUEL": the score reveal, then both photos side by side with YOU / rival labels and scores, a WINNER ribbon, "Your photo won the duel! RAID WON! +150 🪙", gold "COLLECT REWARD", "The photos stay with their owners." (lost: "SO CLOSE!" and the touch-up button). Royal-blue arch background in CSS until painted art arrives.
- Update: it's a raid, not a Photo Duel: both steps are titled "PHOTO RAID" (1 CHOOSE • 2 RAID), the button reads "START RAID", and the result says "Your photo beat theirs! RAID WON!" (lost: "Leo's photo scored higher · SO CLOSE!").

## noafford.py — no Improve / Touch up you can't afford
When your coins are below the cheapest touch-up, every "Improve …" / "✨ Touch up …" button across the app (gallery, raid and duel results, jackpot pops, Games tiles, the earnings card) reads "🗳 Vote to earn 48 more 🪙" in navy and takes you to Vote. It switches back by itself once you can afford it. Tabs, the touch-up screen and the coins sheet are left alone.
- Update: the raid tile art reads RAID (assets/raid.jpg, relettered from capture.jpg). A shield now blocks a raid while you're away ("RAID BLOCKED!"; older code hid the shield count during raids). The "Get it back" duel shows the raider's own photo, never yours.
- Update: the raid result no longer repeats "Emma's gallery" above "Your photo vs Emma's photo".

## gal4.py — 4 photos per collection
A collection now holds 4 photos (a full 2×2 gallery page); Gold/Diamond/Platinum need all four at 70/80/90+. Every count follows: 4 sleeves, "3/4 filled", "Get all 4 pets to Gold (70+) to finish Pets" (the old "to unlock Travel" is gone), "All four photos reached 70", the Vote card's add prompt, the collections board ("4 at Gold finishes it", 4 slots per tile) and tutorial card 1 ("Four photos complete a category", 4 / 4). Collections already at Gold keep their scene and show a 4th sleeve to fill.

## gamesnote.py — competition news on the Games button
The card above the vote is only for coins, and cash games start from tiles, so: the ⭐ jackpot pill leaves the top bar, the "raided you" state leaves the coin card, and the Games button's red badge counts the games that need you (jackpots you have stars in, championships you're in this hour, a raid to answer), bouncing when a new one appears. Games opens with "🔔 Your games": "Pet Jackpot · 15th · ★ 4 · leader ★ 35 · Play $1", "Streak Championship · 13th of 44 · 6m left · Play $2", "You were raided · @leo_snaps took 105 🪙 · Win back $1".
- Update: a raid takes coins, so it shows on the coin card again ("@leo_snaps raided you · took 105 🪙 · Get it back $1") as well as in Your games; both say "Get it back · $1".
- Reverted (user decision): gamesnote.py removed. The ⭐ pill is back in the top bar, the Games badge counts games as before, and there is no "Your games" section. A raid still shows on the coin card (from raidcoins.py).

## jpnews.py — daily jackpot payout pop (replaces the ⭐ top-bar pill)
Once a day, first time on Vote after midnight: a big royal-blue "🐾 PET 🐾" banner with a gold JACKPOT tag, last night's winning photo from that category with 🎗️, the jackpot ("$4,570 · paid out to 286 players"), "🏆 @nina.paws took $1,371 · most stars ⭐ 44", then your result ("YOU WON $7.44 · for your ⭐ 4 · added to your cash", paid to cash) or "YOU WEREN'T IN IT · ⭐ 4 would have paid ~$7 · Today's Pet Jackpot is already $1,877", and green "Play today's · from $1". Picks the jackpot you won most in, else the biggest one you have a 70+ photo for (no pop otherwise). The ⭐ pill is hidden; stars stay on the jackpot cards. Simulated: last night's final jackpot, players and winner. Test hook: window.__jpNewsTest().

## gbadge.py — Games badge only when something needs you
The Games badge used to count every quick-game suggestion, and a Jackpot Duel one is always there, so it showed 1 at all times. It now counts only what needs you: a friend's challenge, a Judge Duel offer after 5 right in a row, and jackpots you have stars in today. Nothing waiting, no badge.

## x2photo.py — "2× Photos" special tile
A new special tile (art: assets/x2photo.jpg, "📸 2× PHOTOS · NEXT 30 MIN") appears about 1 in 25 right votes when no boost is running. Cracking it opens a pop: "Your photos earn 2×! For the next 30 minutes every coin your photos earn is doubled: each time a voter picks one, and while your jar fills. *Milo* now earns 16 🪙 a vote instead of 8." with gold "Keep voting" (no photo yet: navy "Add a photo"). While it runs a "📸 2× | 28m" chip sits in the coin pill (tap for time left); voter picks and the jar filling over time pay double into the jar.
- Update: 2× Photos lasts 10 minutes (tile reads "NEXT 10 MIN", pop says "For the next 10 minutes", chip counts down from 10m).

## fdoffer.py — first-deposit bonus
Until your first deposit, any cash top-up opens "FIRST DEPOSIT BONUS · Start with $15 to play": $10 + $5 = $15, choices $5 (+$2) / $10 (+$5, most picked) / $25 (+$10), green "Add $10 · get $15", "Not now", small print "Bonus is for entries only; winnings are yours to withdraw. One per player." Pays through the usual checkout, adds deposit + bonus and returns you to the game you tapped. After the first deposit the normal Add cash screen returns. Simulated: payment; the bonus goes into the same cash balance (no separate bonus wallet yet).

## raidhold.py — raids take a photo for 48 hours (wait, or pay to win it back)
Getting raided while away: a rival takes your best photo for 48 hours instead of coins (a shield still blocks it). While they hold it, it earns for them. The come-back pop: "Leo raided you! · Leo took *Milo*. It earns coins for Leo until it comes home free in 48 hours." with green "Win it back · $1" (the $1 Photo Duel from winback.py: win $1.70 and the photo) and "Wait 48 hours". The gallery slot shows the photo greyed with RAIDED, "back in 47h 59m" (live) and "Win it back · $1"; the card above the vote reads "*Milo* raided · by Leo · back in 47h 59m". When the 48 hours are up the photo comes home with a "Milo is back!" pop. Your own raids: beat the photo you pick and it's yours for 48 hours ("RAID WON! · Inside the barrel is yours for 48 hours · Earns you 2 🪙 every vote it gets"), then it goes back. Tutorial card 5: "Raid a rival's photo!". Raid back (user decision: an instant successful raid, not a duel): every "Raid back · $1" (come-back pop, Vote card, gallery slot) opens the Photo Raid screen "RAID BACK · Zara's gallery · Zara has your photo" with the photo greyed under a red "RAIDED · back in 47h 59m" ribbon, green "Raid back · $1" and "Wait 47h". Paying brings it home at once: "RAID WON! · You raided Zara back · 🏠 BACK IN YOUR GALLERY · *Milo* is home! · +8 🪙 every vote it gets" and a cream "Back to voting". RAID WON for your own raids is a big reveal of the won photo with a live 48:00:00 clock. Simulated: rivals, the 48-hour clock (this device) and payment. Test hooks: window.__raidAway(), window.__raidTest(), window.__rhTest(), window.__rhRaidBack(id).

```bash
python3 build-skill/raidhold.py index.html skill-preview.html   # preview copy
python3 build-skill/raidhold.py                                  # on "push live": patch index.html in place
```

Update (user feedback): photos at 70+ can't be raided. A raid takes your best photo under 70; with every photo at 70+ the raid is blocked ("Your photos are all 70+, so they can't be raided"). The come-back pop now follows the user's mock-up: 🔒 badge, "ZARA RAIDED YOUR PHOTO!", "*Milo* is now earning coins for Zara.", a blue "RETURNS FREE IN 47 : 59 : 58 · HOURS MINUTES SECONDS" box that ticks, "*Milo* returns automatically.", "Can't wait? Raid Zara back and *Milo* comes home now.", green "Raid it back · $1", "Instant · 🛡 photos at 70+ can't be raided", and "I'll wait for the free return". After a raid back, a photo under 70 shows "🛡 Get it to 70 and it can't be raided" with a 64 / 70 bar, gold "✨ Improve Milo" (opens Improve) and "Back to voting".

Update (user decision): 70+ is shielded for everyone. Every one of your photos at 70+ wears the 🛡 badge in the gallery ("70+ · can't be raided"), and rivals' photos on a raid wall are all under 70 (their 70+ photos are shielded too).

Update (user feedback): the shield stays the original 🛡 emoji everywhere (the gold art was tried and dropped); the gallery badge on 70+ photos is smaller (24px) and styled like the top-bar shield pill. Improve shows reaching 70 as Gold plus shielded: the goal chip reads "GOAL 70 🥇 🛡", the line under it "Get *Milo* to 70 · 🛡 can't be raided", the gallery status line "Reach 70 · 🛡 can't be raided", and a touch-up that crosses 70 says "could make *Milo* 🥇 Gold · 🛡 can't be raided". A manual shield on a photo that reaches 70 goes back to the player (it was 90).

## buyback.py — buy a raided photo back with coins (replaces the $1 raid back)
User decision (option B): a raided photo comes home free after 48 hours, or now for **1,000 🪙**, and the raider keeps 500 🪙 of that as a bounty. The come-back pop keeps the countdown and reads "Can't wait? Buy *Milo* back now. Emma keeps 500 🪙 of it." with gold "Buy it back · 1,000 🪙" (pays straight away) and "I'll wait for the free return". The gallery slot shows gold "Buy · 1,000 🪙" (the full "Buy back" label doesn't fit a 393px phone); the card above the vote shows gold "Buy back" with no price. Both open a short "Buy *Milo* back?" pop first. Short of coins: the usual "You need N more coins" pop that sends you to vote. Afterwards: "*Milo* is back! … Emma got 500 🪙 for the raid." No second photo is needed any more. The $1 raid back screen (rhRaidBack) and the $1 win-back duel are no longer reachable. `window.__bbTest(coins)` raids your best photo under 70 and shows the pop. Simulated: the raider is a bot, so the 500 🪙 bounty is copy only.

```bash
python3 build-skill/buyback.py index.html skill-preview.html   # preview copy (run after raidhold.py)
python3 build-skill/buyback.py                                  # on "push live": patch index.html in place
```

## tutimp.py — the tutorial explains why the score goes up, and what a photo earns
User feedback: card 4 ("Your score went up!") didn't say why. It is now "Improve *Milo*" · "Spend coins on a touch-up to raise its score.", with a small copy of the Improve screen: a finger taps gold "Fix lighting · 50 🪙", the Fix lighting bar grows, the photo brightens with a sparkle sweep, SCORE NOW 68 turns into 71, a "71 · Gold" badge pops and "Gold! *Milo* now earns more per vote." fades in. Card 2's line is now "Your photo earns you coins every time people vote for it." Card order (user decision): Raid is now card 4 and Improve card 5 (earn coins → raid → improve → compete for cash); the Improve card's animation plays each time the card shows. Card 6 is now "Compete with *Milo* for cash" · "Beat other photos with it and win cash." (same Games rows).

```bash
python3 build-skill/tutimp.py index.html skill-preview.html   # after buyback.py
```

## firstvote.py — vote-first opening (user's brief)
A new player opens straight into voting, with no landing page, sign-up or upload. The screen is full-screen over the category's painted scene: Yofi logo, a coin pill and ↺ (start again) at the top, a "🐾 PETS" chip, "Who’s cuter?", two tilted photos with hearts and a VS badge, and "👆 Tap a photo to vote". Each vote shows the crowd split on both photos, a gold ring and ✓ on your pick, "36% picked this too" and "Sample result". The "Welcome gift" card fills 0/5 ("5 votes for 🪙 50 coins"). The five pairs are Pets, Travel ("Pick your escape"), Nature, Garden and Family.
On the fifth vote the gift box shakes, 50 coins fly to the pill, then the pop opens: "+50 coins", a fan of the five photos you picked, "How would your photo do?", "You’ve made five picks. Try a photo of your own or keep voting.", gold "📷 Add my photo", "Keep voting", "Preview only. Your photo stays on this device." Keep voting (or ✕) goes to the app's Vote as a guest with the 50 coins; the app's own Add photo then comes back into this flow.
Add my photo opens your photo with the category the AI suggests ("Category 🐾 Pets ▾", "✨ Picked by AI · tap to change") and navy "Score my photo". Then the scan, "*Milo* scored 60" with Lighting / Composition / Colour / Sharpness bars and "10 points from 🥇 Gold", gold "✨ Improve with my 50 coins", a choice of four touch-ups (+gain each), gold "Soften background · 50 🪙", then "*Milo* went up!" 60 → 64 with "+4 points", and navy "🏆 Enter the competition".
Sign-up pop (user decision: four options here, as an exception to the two-action rule): "Your photo is ready to compete! 🏆 · Create your free account to enter your photo and discover how many people vote for you.", the required "I’m 18 or over" tick, Continue with Apple / Continue with Google / Continue with email (username + email fields), and "Maybe later — keep voting" (the photo stays as a guest photo, not entered). After sign-up: "*Milo* is live!" with a LIVE badge, "🐾 Pets Competition", "Your photo is now competing against other pets. We’ll let you know when you receive your first 10 votes." and navy "Keep voting", which goes to Vote. The auto tutorial no longer opens after this opening, so Keep voting lands on voting.
Update (user feedback): between votes the page no longer reloads. The scene, gift card and pill stay put; only the two photos swap (they shrink out and pop back in, hearts last) and the chip and question cross-fade. The opening keeps one scene (Pets, Dog Park) for all five votes, as the app does for pairs from other categories.
Update (user's recording): tapping a photo presses it in, then it straightens, pops up and settles slightly larger with the gold ring, a warm flash and the ✓; the other photo stays tilted and sinks a touch. The percentages sit lower on the photos.
Update (user request): the landing page leads with a navy "🪙 Start earning" button that goes to voting (the opening's vote screen for a new player, otherwise the app's Vote); "📷 Choose your photo" becomes the outlined second button.
Simulated: the crowd percentages, the AI category guess (a colour heuristic), Apple and Google sign-in, and the 10-vote alert (a toast about 90 seconds after going live). Saves `S.fvV`, `S.fvStage` ('gift', 'done'), `S.fvLive`. Test hook: `window.__fvStart()` replays the opening.

```bash
python3 build-skill/firstvote.py skill-preview.html skill-preview.html   # preview: after buyback.py and tutimp.py
```

## vote3d.py — the Vote screen gets the opening's look (user request)
"Which is better?" uses the 3D title style (Fraunces 900 navy with a white outline and glow) with no frosted panel; the category line keeps a white glow so it reads over any scene, and the streak pill gets its own cream background. The VS badge reads in gold italic. Each photo has a white ❤️ circle overlapping its bottom edge. Tapping a photo straightens it (a small swing past level, then level) with a warm flash, and its heart turns into a gold ✓ while the other heart hides (user decision, later on Dec 14, replacing the heartbeat). Update (user feedback): the picked photo no longer grows or lifts, and the other photo no longer shrinks; only the angle changes (the opening's vote does the same). Hearts reset when the next pair loads.
Update (user request): the result no longer shows a "So close!" / "Missed it" / "Good eye!" box. Both photos show only their percentage (white Fraunces, low on the photo). Update (user's recording): your pick stays bright with a navy fade at the bottom behind its number, and only the other photo is tinted navy all over (the opening's vote does the same), and a navy pill under the photos reads "👆 Tap a photo to vote", then "64% picked this too". The +5 coins still pops as before.

```bash
python3 build-skill/vote3d.py skill-preview.html skill-preview.html   # preview: after firstvote.py
```
Update (Dec 14, user's screens): the photo journey after the fifth vote is now a run of pop cards over the blurred vote screen, built to the user's screenshots: "Your first frame is open!" (+50 coins, the five photos you picked, gold "Choose a photo", "Try with Milo" with a sample puppy, "Keep voting", "Your photos stay on this device."), "Meet Milo" (coin chip, ✦ YOFI, suggested category dropdown, "Change photo", gold "Score my photo"), "Milo's score" (63 / 100 badge, Light / Colour / Detail, gold "Improve photo · 50", "Enter original for free", "Change category"), "Up 7 points!" (improving spends the 50 coins on lighting, colour and detail together; Before / After toggle; gold "Enter improved photo"), "Ready to compete!" (DEMO ENTRY, score bubble, the 18+ tick, Apple / Google / email, "Maybe later · Keep voting") and "Milo is live!" (Pets competition pill, First milestone 0 / 10 votes, gold "Keep voting", "My gallery").
vote3d.py bug fixes (user's screenshots 7 and 8): while a special tile waits to be opened the hearts hide and a VS badge stays on top of it; only one "Tap a photo to vote" pill ever shows (it used to stack up as the photos reloaded); and the coin pop with no photo yet shows a coin pile instead of a broken "Your photo" image.
Update (user report): each vote in the opening now earns 5 coins like the app's voting: a green "+5 🪙" pops on your pick and coins fly to the coin pill (five votes = 25, plus the 50-coin welcome gift = 75). The hearts stay bright above the result tint. And no more flash on load: a small script in the page head hides a new player's landing page (which flashed in the old colours) until the opening has mounted.

## galmap.py — gallery map (user: "Let's copy this gallery concept", Dec 14)
Galleries are places on a road: Paris → Santorini → Sunlit Coast → Meadow Days → Alpine Glow. Each holds four photos of any category, in the order you add them. When all four reach 70+, the next gallery opens with a pop ("Santorini is open!", "Vote in Santorini", "See the map") and its painting becomes the voting backdrop (the opening's first five votes are in Paris too).
Vote screen: pill "Tap a photo to earn 🪙 5"; a card above the menu shows the open gallery ("Paris · 3/4 at 70+"), its four photos (score, ✓ at 70+, or + to add), gold/navy segments, "Unlock Santorini" and "Open gallery". The top card no longer shows its "Add…" and "…can reach…" states (the gallery card covers them); collecting and raids still show there.
Gallery tab: "MY COLLECTION · Gallery map" with the winding road and cards (number for the open one, ✓ when complete, lock with "Finish Paris"). Tapping an open gallery shows its banner ("3/4 at 70+ · Unlock Santorini", segments) and one row per photo: score, name, level (Silver under 70, Gold 70, Diamond 80, Elite 90), coins per vote, a bar with marks at 70/80/90, the next step ("70 · Gold + 2 coins per vote") and "Improve" (or "Need 10 🪙" when you can't afford it, which goes to voting). Empty slots say "Add a photo". Navy "Vote to earn coins" at the bottom.
Coins your photos earn per vote now follow the levels: 1 / 2 / 3 / 4 (GAL.BASE 1, MULT 70/80/90), from photos in open galleries. The old category collection pops are off.
Art: Paris and Santorini are placeholder paintings (small Canva images, `build-skill/art/`), to be replaced by full-size art; the other three reuse the app's painted scenes. Not copied: "Auto Shield" at 90 (in this app every photo at 70+ already can't be raided). Test hook: `window.__gmTest(n, score)` adds n sample photos.

```bash
python3 build-skill/galmap.py skill-preview.html skill-preview.html   # preview: after vote3d.py
```
Update (user: "crowded", then "that bar" = the top card with earnings and raids stays): the gallery card on Vote is now a slim strip ("Paris · 0/4 at 70+", four small photos with score or ✓ or +, ›) sitting above the Games button; the top bar is one line (Yofi, cash, coins, avatar; the 18+ badge, flame and page title are hidden); the "Best Pet · tap your pick" line under the title is gone. The vote photos shrink to fit when the top card shows, even on a 375×667 phone. Gallery tab and Games keep the one-line top bar too.
Update (user): bottom menu at 75% of its height (70 → 53px; Vote and Gallery buttons 42px, the Games button 63px) and the top bar 20% shorter (84 → 67px; wordmark, avatar and wallet pills scaled to match).

## vlayout.py — Vote layout from the user's mock-up (Dec 14, "Use this layout")
Cream header tray with a red 3D "Yofi" wordmark, cream cash and coin pills with gold edges (gold star coin) and a navy avatar with a gold ring; the earnings card sits inside the tray when it shows. Bigger vote photos. The gallery strip has a gold Eiffel Tower icon for Paris (other galleries: their painting in a round frame). The bottom menu is three equal tabs (Vote ⚖️, Games 🏆, Gallery 🖼️) with bold navy labels; the open tab is a light-blue pill with a blue bar under the label; the round floating Games button is gone.

```bash
python3 build-skill/vlayout.py skill-preview.html skill-preview.html   # preview: after galmap.py
```
Update (user: top bar "not the right height"): the header is now a compact 52px row as in the mock-up (10px above, logo, pills and avatar centred on one line), instead of 67px with empty space above the logo.
Update (user: "the yellow bar should never disappear, your coins are always earning"): while you have photos, the top earnings bar always shows ("1 photo earning · 1 🪙 every vote"), with Collect when coins are waiting, and raids/buy-back when they happen. It no longer switches to "Add…" or "…can reach…" (those live in the gallery strip), and the earlier rule that hid its add/improve/raid states is removed.
Update (user: "improve the top banner, buttons and photo size; coin and cash balances equal"): the earnings banner follows the mock-up: a 60px photo tilted in a white frame on the left, "1 photo earning" in Fraunces with "1 🪙 per vote" under it (gold star coins), and a gold Collect button on the right ("Collect · +17"). Between collections the button stays, greyed, at "+0" (tapping it explains coins land there when your photo is picked). "every vote" now reads "per vote". The cash and coin pills are the same width (124px).
Update (user screenshot, "fix formatting"): the cash and coin pills are 118px each and never overlap (smaller wordmark, tighter icons); the 2× boost chips hang as a small tag under the coin pill instead of stretching it; long banner titles ("📸 Stare-down raided!") wrap onto two lines instead of running under the Collect button, and a captured photo fills its frame.

### Update: won-photo banner + 2× badge
- The earnings banner said "📸 Stare-down raided! from @leo" for a photo the player *won* (the app's word swap turns "captured" into "raided"). It now reads "🎉 You won *Stare-down* · from @leo · yours now" (galmap.py).
- Real raids on the player keep their own states: "@x raided you · Get it back $1" and "Photo raided · back in Xh · Buy back".
- The 2× coin boost chip is now a small badge on the coin pill's top-right corner instead of hanging under it (vlayout.py).

### Update: bigger gallery strip
- The Paris/gallery strip above the menu is 25% bigger: taller thumbs (55px), larger title, icon and badges (vlayout.py).

### Update: "See it" for won photos + cleaner gallery tab
- Won-photo banner: "🎉 You won *Pip* · from @leo" now has a navy **See it** button (free action) that opens the photo's Improve screen, instead of a greyed "Collect +0". Once coins build up it switches back to Collect.
- Gallery map: full-width blue background, bigger cards, and a thick road that sweeps out the side of each card into the next (as in the reference).
- Gallery detail: full-width Paris banner, tighter rows, smaller coin icon, one-line captions ("80 · Diamond + 3 coins").
- Test hook `__gmWonTest()` marks the newest photo as won from @leo.

### Update: Won photos shelf
- Photos won from other players no longer go to Improve. They sit in a gold **Won photos** shelf at the top of the Gallery map: photo, name, "from @leo", coins per vote and "Yours Nh" until it goes back. They don't take a gallery slot.
- The banner's **See it** opens the map and highlights that photo on the shelf.

### Fix: See it slid the screen sideways
- Highlighting the won photo used scrollIntoView, which also scrolled the side-by-side panes and left the Gallery half off screen with Games showing. Replaced with gmReveal(), which only scrolls the shelf and the gallery pane. `__gmWonTest(k)` now marks the newest k photos as won.

## dayback.py — first login of the day (preview: after vlayout.py)
`python3 build-skill/dayback.py p6.html p7.html` — the preview is now published from p7.
- Shows once per calendar day, the first time the player opens the app on a new day (on the Vote screen). It replaces the old "While you were away" celebrate pop.
- **Raided** (one of your photos is held): "Maya raided *Milo*!" (the app's word swap turns "captured" into "raided"), purple frame with gold lock and level, a live "Free return in hh:mm:ss" timer, a navy **Win Milo back** button (the existing free win-back battle, 3 tries a day) and a "Wait and keep voting" link. Overnight coins are added automatically and shown on a strip, so the pop keeps to two actions.
- **Not raided**: "While you were away", top three photos fanned with the leader in gold, "*Milo* led with N votes", votes | coins totals, a row per photo (votes × coins per vote) and a gold **Collect N coins** button.
- Overnight votes are **simulated** (hours away, up to 12, and each photo's score).
- Test hook: `__dayTest(false)` / `__dayTest(true)` (true holds your best photo with Maya).
- Demo link: a copy with `window.__DAY_DEMO="raided"` in its head opens straight into the raided pop (it seeds a signed-in player and three photos). Published as the separate artifact "Yofi - Raided pop demo". The demo raids a photo under 70, as the real game does.

## rivals.py — Rivals (preview: after dayback.py; the preview now publishes from p8)
`python3 build-skill/rivals.py p7.html p8.html`
- Gallery tabs: **My photos** (map) · **Rivals** · **History**. Leaving the Gallery resets to My photos.
- **Rivals**: if a photo of yours is held, a hero card ("Maya raided *Milo*!", photo + avatar, "You 1–1 Maya", free return timer, navy **Win Milo back**, link "Raid Maya's gallery"). Then every rival with score and a short line (Has *Milo* / You lead / They lead / Tied / New rival).
- **Raid <rival>**: their 4 photos with level, coins per vote and best chance; Elite (90+) protected.
- **Pick your photo**: your photos (same category first) with your chance each, "Win *X* for 4h · N per vote", navy **Start raid** (free, uses 1 of 3 daily raids).
- The raid fight reveals their score on the day: within 8 points of the listed score (so the chance is real). Win back uses the existing free raid-back fight (match or beat).
- **History**: raids, win backs and free returns with the score after each. Scores/history in `S.rv` / `S.rvLog`; a demo history is seeded once.
- One set of words and times everywhere: raid / win back; a photo you win earns for 4 hours; your raided photo comes home free after 24 hours (was 48). Vote banner "Buy back · 1,000" → navy "Win back" (opens Rivals). Daily raided pop's Win back opens Rivals.
- **Update:** the old blue PHOTO RAID screens are replaced. Pick your photo → Start raid / Win it back now plays in place (their score "?" then revealed, WINNER ribbon, result card with the new score, confetti on a win). Every old entry point (stealSheet, raidBack, __hsBack) opens these screens. Win back is its own Pick-your-photo screen ("Beat Maya to get *Milo* back for good", free, doesn't use a raid).
- Rivals are now the concept's Maya, James, Sophie, David and Zoe, with illustrated avatars cropped from the concept (art/av_*.jpg). The daily raided pop shows Maya's avatar beside the photo and the running score. Rivals screens sit on the gallery painting.
- **Update:** Rivals screens and the daily pop use a bright painted Paris backdrop (building and flowers left, Eiffel Tower right, blue sky into cream), cut from the concept art (art/bg_left.png, art/bg_right.png). Main buttons are gold with "· Free" in the label (user decision: Win back · Free, Start raid · Free, Back to rivals).
- **Update:** History rows open that rival's gallery; the photo thumbnail on a row starts a raid on it (or Win back if it's your held photo). Rival galleries are fixed per rival so names and levels never shift. Older saves with Emma/Leo/Zara move to Sophie/James/Zoe. Rival lines: Revenge (they lead), Tiebreaker (tied).
- **Fix:** the Raid tile while voting opened the old blue raid wall (raidStart). It now gives a bonus raid (+1 today) and opens Rivals with "Bonus raid! Pick a rival to raid".

### Update: gallery page from the user mock-up (galmap.py)
- Painted Paris banner (cut from the mock-up, art/paris_banner.jpg), "3/4 photos at 70+", ticked gold bars, a tilted Santorini card with a lock for the next gallery.
- Photo rows: solid blue **↑ Improve**, captions "Elite at 90 · 4 coins/vote". Empty "Add a photo" rows are gone; one navy card under the photos says what unlocks the next gallery: "One photo to go! Reach 70 to unlock Santorini" with a gold **+ Add photo** (or **↑ Improve Milo** when all 4 slots are filled, or **Vote to earn coins** when complete).

## album.py — weekly photo album "Paws in Paris" (preview: after rivals.py; the preview now publishes from p9)
`python3 build-skill/album.py p8.html p9.html`
- Gallery tab **Album** (My photos · Album · Rivals · History): 9 pet cards (art/album/*.jpg, cut from the concept), gold frames when collected, dashed paw slots when missing, "N / 9 cards" bar, +100 reward, "Weekly album · 5d 13h left" (resets Monday).
- Every vote fills today's pack; 5 votes open one pack (2 cards) a day. Vote screen chip "Album 1/9 · Pack 3/5" sits above the Paris strip (tap → Album). The first card in a pack is always new; the second can be a Spare (×2 badge in the grid).
- Pops: "Two new cards!" (See my album / Close); "One card to go!" with a spare → "Maya has Sky and needs your spare Biscuit" → Trade with Maya → You give / You get → Confirm trade (simulated, no coins); "Album complete!" → Collect 100 coins / See album.
- The album page's gold button changes with the moment: Vote for a pack (N more votes today) / Pack opened today / Trade with Maya / Collect 100 coins.
- Test hooks: `__albPack()`, `__albSet(n)`.
- **Fix:** "Shield Milo" looped: shields were offered for 70+ photos, which can't be raided, so the shield was refunded at once and "New shield!" opened again. Shields are now only offered for photos under 70. The Album chip hides while a sheet or pop is open.
- **Update:** the Vote screen Album chip only shows when there is something to do: a pack to fill today, or a finished album to collect. Once today's pack is opened it disappears until tomorrow.

## pairs.py — Photo Pairs memory game (preview: after album.py; the preview now publishes from p10)
`python3 build-skill/pairs.py p9.html p10.html`
- **Games tab** (top): Photo Pairs · Coin Challenge (free once a day, 3 pairs in 4 turns → 25 coins, gold) and Cash Duel ($1 entry, $1.80 prize, 6 pairs in 10 turns, green).
- **Challenges for you**: rivals send Photo Pairs challenges ("David challenged you · beat 4 pairs in 10 turns · 24h left", green Play · $1, ✕ to decline). Shown at the top of Games and as a red number on the Games tab (also counts today's unplayed free board). A new challenge arrives about every 20 minutes when the inbox is empty (simulated).
- **Vote tile**: every 10 votes, while today's free board is unplayed, a Photo Pairs tile covers one photo for 12 seconds ("Match 3 pairs in 4 turns · Win 25 · Tap to play").
- Board: 4-second peek, then flip two; matched pairs stay up with a gold glow; pairs/turns meters. Duel vs a rival's simulated run on the same board; most pairs wins, then fewest turns; draw refunds. Result shows both runs, net result and balance, Rematch · $1.
- Test hooks: `__ppCoin()`, `__ppDuel('maya')`, `__ppInvite()`, `__ppTile()`.
- **Fix:** card backs showed as small circles on the phone (the app styles a `.back` class as a round back button). Card faces now use their own classes, cards are divs (no app button styles), and backs match the concept: white frame, blue striped back with an inner line and a big gold paw. Painted backdrop runs down the whole game screen.

### Update: gallery map, take 3 (user mock-up, galmap.py)
- One card per destination: number badge (lock when closed, ✓ when complete), painted banner with the name (Paris and Santorini banners cut from the mock-up: art/ban_paris.jpg, art/ban_santorini.jpg), 4 photo slots with score chips (green ✓ at 70+, navy below), + slots while open, picture placeholders while locked.
- Footer: "3 of 4 photos at 70+" with gold **View photos ›**; locked: "Get all 4 Paris photos to 70+ to unlock". Short winding road between cards, sky fading in behind.
- **Update:** "Milo is live!" now explains earning and safety instead of the 10-vote milestone: a coin ladder (Silver 1 · Gold 70+ 2 · Diamond 80+ 3 · Elite 90+ 4 per vote, current level highlighted) and "Keep Milo safe" (rivals can raid photos under 90; earn shields by voting, a shield blocks one raid). The "we'll let you know" and "Demo only" lines are gone.
- **Rule change:** photos are now safe from raids at **90** (was 70): RH_SAFE = 90, and every "can't be raided" message says 90 (rivals.py).
- **Update:** "Milo is live!" made more fun: confetti burst, bouncing title and wiggling 🎉, pulsing red LIVE badge and twinkling sparkles on the photo, the coin levels as a rising staircase (🥈 1 · 🥇 2 · 💎 3 · 👑 4 coins a vote) with Milo hopping on his current step, "Reach 70 → 2 coins a vote", and two safety chips (🛡️ Reach 90 · raid-proof, 🗳️ Vote · earn shields).

### Update: themed weekly sets (album.py)
- The Album tab is now **Cards**, on a purple paw-print background. This week's set is **Adorable Puppies** (Biscuit, Cloud, Teddy, Buddy, Coco, Snowy, Finn, Jet, Sky; art/album). "Weekly set · Xd Yh left" and an **All sets** chip.
- **All sets** pop: this week (progress), **Wild Wonders** (starts Monday) and **Sweet Treats** (in two weeks) with 3-card fans (art/sets), past sets count. Tapping an upcoming set opens its preview.
- Packs now wait for a tap: 5 votes make the pack ready ("Pack ready!" toast and chip), and the gold button becomes **Open pack · 2 cards · At least 1 new**.
- Only this week's set has all nine cards; the next sets are previews until their art exists.
- **Update:** "Milo is live!" rebuilt from the user mock-up: gold-framed photo with a score rosette (colour by level) and bobbing coins, navy "Pets competition" ribbon, "Silver · 1 coin per vote", a "3 points to Gold!" progress bar (67 → 70, "Gold earns 2 coins per vote"), and a collapsible **Rewards & shields** panel (status table with AI score ranges and coins per vote, current row ticked, "Double Milo's coins per vote", Milo's shields N/3 with rules, blue **Improve Milo** opening the Improve screen). Card scrolls when expanded. **Fix:** My gallery opened Games; it now opens the Gallery tab.
- **Update:** a pack now takes **50 votes** (was 5). Chip "Pack 0/50", album button "50 more votes today", set previews "Every 50 votes earns a pack".
- **Update:** Photo Pairs moved into existing places. The free Coin Challenge is a row in the coin balance sheet (Practise for coins · "Photo Pairs · daily · 3 pairs in 4 turns · win 25", Free / Tomorrow). The Cash Duel is a card in Games under **Live now** ("🐾 Photo Pairs · Win $1.80 · Play · $1"). The Games page keeps only the "Challenges for you" list; the Games badge counts challenges only.
- **Fix:** gallery map cards overflowed on the phone (4th slot cut off). Slots now share the width evenly and the cards are smaller (shorter banner, smaller badge and slots, shorter road) so more of the progression shows.
- **Update:** the Photo Pairs vote tile now matches the Raid tile: dark navy card with a glowing blue frame, illustrated art (a face-down paw card, a puppy card, a gold coin, sparkles), big "PAIRS" and "Match 3 pairs · win 25". It takes the photo's place before the photo is shown, and the other photo is dimmed with "✨ Play the special photo first" until you tap it (like the Raid tile). It waits if the app's own special tile is showing.
- **Update:** Photo Pairs is renamed **Pairs Duel** in player-facing text. Challenge requests are now banner cards (user mock-up): rival avatar with two photos, "David challenged you!", big gold game name, the target line, "⏱ 24h left", green **Play · $1.00**, ✕ to decline. Purple for Pairs Duel; teal for **Photo Duel** challenges ("Most votes wins", 12h), which open the Photo Duel game. Test hook `__ppInvite('pairs'|'photo')`.
- **Update:** the Vote screen pack chip only appears when a pack is ready ("Pack ready! · Tap to reveal", pulsing) or the album is complete ("Album complete! · Collect 100"). Tapping it opens the pack (or the reward) straight away. Hidden while the pack is filling. Test hook `__albReady()`.
- **Fix:** voting on the Vote screen now pays the 5 coins the pill promises (it paid nothing per vote), with a "+5" pop on the picked photo and coins flying to the coin balance. Coin flights now aim at the balance pill's coin (vlayout.py), not a hidden icon.
- **Update:** the yellow earnings bar on the Vote screen hides while there is nothing to collect ("+0"); it slides in when coins are waiting, a photo is raided or won.
- **Update:** rivals are no longer a fixed five. Your rivals are the people you've raided or who raided you, played a duel with, or who challenged you (`met()` in rivals.py). The Rivals list ends with **Find a rival** ("Matched close to your score"), which adds the next player.
- **Update:** every duel picks your rival. Photo Duel and Judge Duel sheets now open with "Pick your rival" (your rivals + New); the chosen rival's name and score replace "A rival". Pairs Duel's picker shows your rivals + New too.
- **Update (user decision):** the yellow earnings bar stays on the Vote screen at all times. New players start with **2 coins waiting** in it, so the first thing they see is a live gold "Collect +2" (once per player, after their first photo).
- **Fix:** Play on a Photo Duel challenge did nothing (it looked for a Live now button that wasn't on screen). It now opens the Photo Duel sheet directly, with the challenger already picked as your rival.
- **Games click audit:** every Games tap checked. Fixes: Photo Knockout and Showdown with no photo at 70 now open Improve on your best photo (they used to drop you on the Gallery map); Play on a Photo Duel challenge with no photo at 70 keeps the challenge and sends you to Improve (it used to delete the challenge).
- **Shared duel screen (duels.py, after pairs.py):** Photo Duel, Judge Duel, Pairs Duel and Challenge a Friend now use one layout from the mock-ups: trophy title and close, a one-line question, You (blue ribbon) VS rival (pink ribbon) with a gold bolt, Change rival pill, How to play card, Choose your entry cards with a tick, one big green button with the price inside, Full rules opening in place. Photo Duel shows the record ("You 3–1 James") and lets you tap your photo name to switch photo. Challenge a Friend has a Coins / Cash toggle (the WhatsApp button turns gold for coins). Build chain now ends: … → pairs p9 p10 → duels p10 p11; publish from p11.
- **Photo Duel under 70:** tapping Photo Duel (Live now card or a Photo Duel challenge) with no photo at 70 now opens the Photo Duel screen (your photo vs the rival, entries shown greyed) with "Milo scores 60. Photo Duels need 70+." and a gold "Improve Milo to 70" button, instead of jumping straight to Improve. Rival ribbon text forced white.
- **Cash duels play the rival you picked:** Photo Duel and Judge Duel used a random player (@coco.pup, @catlover22) after you picked Maya; they now play @maya. The "⇄ Change" photo button no longer shows during live voting.
- **Duel results count against your rival:** Photo Duel, Judge Duel and Pairs Duel results now update your score with that rival ("You 1–2 Maya") and add a History line ("You beat Maya in a Judge Duel", "Maya won your Photo Duel", "Pairs Duel draw with Maya"). The Judge Duel result shows @maya and her face instead of a random player.
- **Games heading:** "Tournaments" renamed "Sit and go Tournaments" (Photo Knockout and Showdown start when their seats fill).
- **New Games layout (games.py, after duels.py):** Games title + navy My games button (count of challenges waiting; no Bonus drop-down). Jackpot Duels hero card + "All 7 categories" page (Ready to play / Get a photo ready, How stars work). Quick Duels tiles (Photo, Pairs, Judge) + Challenge a friend. Sit and go Tournaments and Hourly Championships as 2-up tiles. My games lists only challenges waiting (Play / ✕). Every tile opens what the old card opened. Build chain: … → duels p10 p11 → games p11 p12; publish from p12.
- **Gallery map spacing:** destinations sit further apart (road between them 62px tall, was 30px) so the winding path shows.
- **Jar brings players back (jarback.py, after games.py):** coming back after time away with 20+ coins in the jar shows "Your jar is full!" (or "Your photos earned N coins") with a gold Collect button; the yellow bar says "Jar full! Collect to keep earning" or "Full in 1h 20m"; away coins can no longer push the jar past its 3-hour limit. Build chain: … → games p11 p12 → jarback p12 p13; publish from p13.
- **Jar fills in 3 hours for everyone:** removed the 20-coin minimum jar size, which made a 1-photo jar take ~11 hours to fill. The return pop now shows from 20 coins or a full jar, whichever is smaller.
- **Jar pop for photos under 70:** when none of your photos is at 70 yet, the return pop shows your best photo's score bar (64 → 70), "At 70, Milo earns 2.5× more. A full jar becomes 12 coins", a gold "Improve Milo to 70" button (collects the jar, then opens Improve) and a "Just collect 5 coins" link.
- **Journey unlocks (galmap.py + games.py):** 2 photos at 70 open the next destination, 4 complete it. Paris: raids, rivals, coin bonuses (no cash). Santorini: head-to-head (Photo, Pairs, Judge Duel). Sunlit Coast: Jackpot Duels. Meadow Days: sit and go. Alpine Glow: hourly championships and the Finals. Map cards show what each stop unlocks and "1 of 2 at 70+ to open Santorini"; the opening pop names the new games ("See your new games"); the Vote strip shows "0/2 → Santorini"; Games shows only unlocked groups plus a "Coming up" list with "opens at …", and a "Your first cash games open at Santorini" card before then. Challenges can't be played before Santorini.
- **Games keeps its layout:** locked groups stay in place in the same format (Jackpot Duels, Quick Duels, Sit and go, Hourly), greyed out with a centred "🔒 Opens at Santorini" label; tapping a locked tile opens the map. The separate "Coming up" list is gone.
- **Games order follows the journey:** Quick Duels (Santorini) now sits above Jackpot Duels (Sunlit Coast).
- **Coins / Cash switch on Games:** Coins shows the coin versions of the Quick Duels (Photo Duel 100 coins, Pairs Duel free daily, Judge Duel 250 coins; Photo and Judge open at Santorini, Pairs from Paris) and a card saying jackpots, tournaments and championships are cash games. Games opens on Coins until you have played for cash, then on Cash; your choice is remembered. Pairs coin result: a win collects and opens the real Pairs Duel once Santorini is open; a loss offers "Play a real player · $1". Coin games stay in the coin balance drop-down too.
- **Coins mode keeps the full Games layout:** Quick Duels swap to their coin versions; Jackpot Duels, Sit and go and Hourly stay in place in the same format, greyed with a green "💵 Cash only · see cash games" label (tap switches to Cash), or the lock label if not yet unlocked.
- **Games in the new mock style:** a purple "Coin Play · You have N coins · Play now" banner (opens the coin games) replaces the Coins / Cash switch. Locked games keep full colour with a small gold lock on each tile; the next stop to unlock gets a banner ("🔒 Unlock at Santorini · Score 70+ on 2 Paris photos · 0/2 · Open Paris gallery"); the locked jackpot card says "🔒 Unlock at Sunlit Coast". Tapping a locked tile explains and opens the map.
- **Coin Play (from mock):** Games has a Cash Play / Coin Play switch (Coin Play first until you have played for cash). Coin Play: Quick Duels for coins (Photo Duel 25, Pairs Duel free daily, Judge Duel 250), a Friend Challenge card (100 coins, friend plays free; opens Challenge a Friend in coins), and a Daily Tournament card, "Crowd Champion · $100 USD prize · 8 PM", that you qualify for by casting 100 votes today (progress bar, "N votes to go", Vote now; once qualified, "You're in!" and How it works). Cash Play is the existing layout.
- **Levels on Games (from mock):** the next unlock shows as a level banner ("LEVEL 1 Paris · You're here → 🔒 LEVEL 2 Santorini · Unlocks Quick Duels · Open Level 1 gallery"), locked tiles carry a navy "🔒 LEVEL 2" band, and the locked jackpot keeps its amount with "🔒 Level 3". Coin Play banner is back at the top and opens a Coin Play screen (back arrow to Games); the switch is gone. Cash and coin balances sit in one joined pill with two tap areas.
- **Coin Play order:** the Crowd Champion daily tournament now sits at the top, above Quick Duels and Friend Challenge.
- **"is live" pop on every upload:** every newly uploaded photo gets the "Milo is live!" pop (once nothing else is on screen; photos already in the gallery don't). "Coins per level" opens by default; "Shields · 0/3" is its own drop-down with the shield rules and Improve button. The repeated "5 points to Gold" note inside the panel is gone.
  - Photos already there when the app loads (including the raided demo's seeded photos) never trigger the pop.
- **Coin balance drop-down:** the coin game rows are gone; one purple "Play games with coins" tile opens Coin Play. Below it, "Your photos" lists every photo with its level, a progress bar to the next level (65 → 70, "5 points to Gold") and a gold Improve button with its coin price.
- **Vote strip heading:** the destination strip at the bottom of Vote now has a "🎯 Your mission" tab on its top edge.
- **Your mission bar:** the tab shows the level ("Your mission · Level 1") and the whole bar opens the gallery map (the + slots still add a photo).
- **Photo Bank:** the yellow bar on Vote is named "🏦 Photo Bank" (tab on its top edge). Tapping it (anywhere but Collect) opens a breakdown: the jar (N / cap coins, full in…, Collect), total coins per vote, Your photos (+N per vote each), Won in raids (from whom, leaves in…), Raided from you (Win back · Free), and photos not earning yet. Rows open the photo in its gallery.
- **Mission bar and Photo Bank labels:** both are cream tabs in the title font, left-aligned ("Your mission · Level 1" on top of the mission bar, "Photo Bank ›" hanging under the top bar). Mission bar photo slots are square (42px); the separate › arrow is gone since the whole bar opens the map.
- **Mission bar wording:** tab reads "Your mission"; the level sits in brackets after the destination ("Paris (Level 1)").
- Photo Bank: fanned photo-card + coin header art, score centred in gold circle on each photo, raid rows tinted (won = blue, raided = rose), jar line explains the cap (holds 3 hours).
- Scores everywhere on the map, mission bar and gallery rows are a gold circle centred on the photo (70+ too, no ✓). Map foot and mission say '2 at 70+ to open X' / '4 at 70+' (no 0 of 2). Unlock line is a chip: gold with an open lock when the stop is open, grey with a lock when not.
- Score circles moved off the picture: gold circle centred on the photo's bottom edge (map, gallery rows, mission bar, Photo Bank).
- Photo Bank tab now sits above the top bar in the same style as the Your mission tab; tapping the bar (or tab) drops the breakdown down under the bar instead of opening a sheet; tap outside or the bar again to close.
- Top bar ~27px shorter (102→75px card, smaller photo and button); mission line reads '2 at 70+ → Level 2' so it fits at 393px.
- 'Tap a photo to earn' pill slimmer (263→206px wide, 40→28px tall).
- More space between header and Photo Bank tab (margin 38px); mission bar taller (66→76px) with a larger destination name.
- Coin Play Pairs Duel is always open: first board each day free, then 25 coins a board (win pays 50 on a paid board).
- Games: window.__GX_OPT='A' (Coin Play banner lists what's open at Level 1) / 'B' (locked cash Quick Duel tiles playable for coins at Level 1, band 'CASH 🔒 LV 2'); off by default. Photo Duel tile falls back to album pictures when the player has no photos (was a broken image).
- Coin milestone pop ('You've got N coins') now waits while any other pop is up (raid/away screen, jar pop, live pop, duels, Photo Bank). Raid pop: Maya's avatar sits beside the captured photo again instead of covering the level label, score and timer.
- Win back / raid: photo picker is a drop-down (selected photo + 'Change ▾'); rival score spins and slows for ~3s before landing with a pop (score pill doesn't change until the result); bigger confetti on a win; on a loss the main button is 'Improve <photo>' (opens Improve), link 'Back to rivals'; duplicate score pill removed; label 'Maya’s' instead of truncated 'Maya has it'.
- Gallery photo rows: tick marks removed from the progress bar; button is always a gold '↑ Improve' (no more 'Need N coins'). Photo Bank drop-down: each of your photos has the same progress bar + 'Gold at 70 · 2 coins/vote' and a gold '↑ Improve' that opens its Improve screen.
- Improve screen: 'Gallery | Improve' switch removed; a '‹ Paris' (photo's destination) back pill takes you to that destination's page.
- New Improve screen + glow-up result (improve3.py, runs after jarback.py; the preview is now built from its output): destination scene, '‹ Paris gallery', big photo with Hold to compare, score → bar → medal card ('Unlock Gold', coins per vote, raid protection at 90), Light/Colour/Detail/Backdrop tiles, tip line, gold 'Improve my score | 🪙 price'. Result: '<name>’s glow-up!', Before/After drag slider, '+N points' jump to the medal, level-up confetti, '✓ Use improved photo' / 'Keep original' (puts photo + score back and refunds the coins).
- Improve: tip + 'Improve my score' (and the result's 'Use improved photo / Keep original') sit in a sticky footer so the button is always on screen; photo max 24vh. Tapping Improve plays a ~2.5s 'improving' moment (shine sweeping the photo, sparkles, steps like 'Finding the light… Lifting the shadows… Re-scoring…', the look fading in), then the result opens with the Before/After slider sweeping once, the medal popping in, the score counting up and confetti (bigger on a level-up).
- Top bar forced to stay one row (logo · balance · avatar); stray header pills (page title, tickets, streak, etc.) hidden so they can't push the logo and avatar onto a second line.
- Every Improve / Touch up entry point now opens the new Improve screen: the old startEnhance flow is routed there (with the touch-up it asked for already picked). When it came from a game (rematch, tournament, challenge), the back pill says 'Back to rematch' etc. and returns there.
- Next destination now opens when all 4 photos in the current one reach 70 (was 2). Map, mission bar, gallery promo, Games first-cash note, toasts and the 'X is open!' pop all say 4. Test links: unlock demo (3 photos at 72 + one at 68, 300 coins, lands on Paris) and a signed-in voting demo with one photo.
- Pairs Duel: memorise peek is 2 seconds (was 4); rules text says 2-second peek.
- First upload: after 'Score my photo' the player lands straight on the new Improve screen (photo scans, score counts up from 0, then the tiles and 'Improve my score | 🪙 50'), with 'Enter original for free' under the button from the start. Improving shows the glow-up with 'Enter improved photo'. Old 'Roses’s score' and 'Up 7 points!' pops are no longer used. Games: the level banner above locked games is one card — 'You’re on Level 1', 'Unlock Quick Duels at Level 2', 'Open gallery ›', next destination's scene and a gold padlock.
- First upload: welcome touch-ups cost 25 each, and after every glow-up the main button is 'Improve again | 🪙 25' (next weakest touch-up, straight into the improving moment) with 'Enter improved photo' as the link, until the welcome coins run out; then 'Enter improved photo' becomes the main button.
- Improve + glow-up restyled to the glossy game look of the mock-up: red photo name with white outline and 🌸, sparkle on the photo frame, glossy yellow score coin, glossy blue bar, gold medal, gold ✦ sparkles around 'Unlock Gold', royal-blue coins line, blue shield-lock icon, bigger tile icons with blue/green chips, vivid yellow-orange 3D button, bolder 'Hold to compare' pill.
- Improve: score coin and result medal are coloured by level (silver under 70, gold 70+, diamond 80+, platinum 90+); the goal medal stays the target level's colour. Tiles always fit four across (Backdrop no longer spills out of the first-upload card).
- Improve: tip line removed. Current score uses the same medal circle as the goal (no ribbon), coloured by level (silver under 70); on the glow-up both circles are the same size.
- Jackpot Duels gated to Level 3 (Sunlit Coast) at every entry point (lgCat): below that, a toast 'Jackpot Duels open at Level 3 · Sunlit Coast' and the Games screen instead of the duel sheet.
- Jackpot Duel sheet restyled to the glossy game look: heavy navy title, cream 'How to win' card with gold numbered coins, blue jackpot panel with gold gradient amount and sparkles (matches the Games jackpot card), gold star chip, white-framed tilted photos (gold frame = ribbon holder, blue = you), gold VS coin, gold score badges, stake chips with a glossy green selected one, glossy green 3D Play button.
- Jackpot Duel sheet now uses the redone duel-screen layout: centred Fraunces title with the round ✕, subtitle line, square photos with pink (ribbon holder) / blue (you) frames and name ribbons, outlined italic VS, jackpot panel, stars line, 'How to win' card with navy numbers, cream stake chips with a blue-outlined ✓ selection, green Play button, 'How it works' link.
- duelstyle.py (Dec 16): new look from the Pet Jackpot Duel mock-ups on every duel start screen (Photo, Judge, Pairs, Jackpot) and the live voting page (banner title, scene, gold VS coin, icon rows, big pink/blue counts, 15-square vote card). Runs after improve3.py; preview is built from p15.
- duelresult.py (Dec 16): duel result screen in the new look (trophy rosette on a win, big pink/blue counts, final vote card with squares, gold plaque for winnings, cream card on a loss). Runs after duelstyle.py; preview is built from p16.
- swapbars.py (Dec 16): Vote screen has Your mission at the top and the Photo Bank at the bottom (drop-down opens upwards); vote tiles no longer show heart buttons. Runs after duelresult.py; preview is built from p17.
- wording.py (Dec 16): gallery card reads "Complete Level N / Get 4 photos to 70+ each to unlock <next gallery>." Runs after swapbars.py; preview is built from p18.
- wording.py update (Dec 16): "4 at (70) unlocks Level N" with 70 in a yellow circle on the gallery card and mission bar, plus chips for what the next level opens.
- levels.py (Dec 16): Quick Duels (Photo, Pairs, Judge) open from Level 1. Runs after wording.py; preview is built from p19.
- improvecta.py (Dec 16): Improve button reads "Improve to 66" (the score this touch-up reaches) instead of "Improve my score". Runs after levels.py; preview is built from p20. Crowd Championship demo: https://claude.ai/artifact/6RgieFJtAFqPPrVdDyoqbb (seed in /home/claude/out/crowd).
- coinpop.py (Dec 16): new not-enough-coins pop (puppy art from the user's mock, "Almost there! You need N more coins", navy Vote to earn) and the Improve goal medal on the "Unlock Gold at (70)" line. Runs after improvecta.py; preview is built from p21.
- raidguard.py (Dec 16): pops wait until a raid is over (fixes raid tile → Rivals → screen jumping away). Runs after coinpop.py; preview is built from p22.
- vfhide.py (Dec 16): special vote tile and the floating VS stay on the Vote screen (were showing over the pairs game); vote heading shrinks so the streak pill fits. duelstyle.py: Jackpot sheet look limited to the Jackpot Duel start sheet (was leaking onto Crowd Championship). Crowd demo has a test button to jump to the hour's result. Preview is built from p23.
- freeroll.py (Dec 16): the daily 8 PM Crowd Champion is now the "Daily Freeroll" (free entry by 100 votes, $100 cash to win). Hourly Crowd Championship unchanged. Preview is built from p24.
- spacing.py (Dec 16): Vote screen fits shorter phones (mission level as an Lv badge, heading follows the mission bar, photo pair shrinks so the earn pill clears the Photo Bank tab); Daily Freeroll intro pop the first time Vote opens each day. Preview is built from p25.
- frpage.py (Dec 16): Daily Freeroll tournament page (banner, trophy rosette, progress, $100 prize pool and split, today's leaders, Vote now) opened from the Coin Play card and once a day before voting; duel name ribbons shrink to fit. Preview is built from p26.
- frpage.py update + pairsbig.py (Dec 16): Free Roll needs a photo entry (step 1) plus 100 votes (step 2); $100 in Lilita One gradient; Vote tab icon is a heart; first-vote hearts removed. Pairs: Coin Challenge 6 pairs/9 turns, Duel 8 pairs/12 turns (4 across). Preview is built from p27.
- Dec 16: Free Roll best photos win coins (500/300/200), voters share $100 cash; Coin Play card "$100 cash + coins"; Coin Challenge pays 50.
- Dec 17: levels.py no longer opens Quick Duels at Level 1; they unlock at Level 2 again (user decision).
- photobank.py (Dec 17): Photo Bank is a 3-hour jar. Votes on your photo pay 5/10/15/20 coins (Silver/Gold/Diamond/Elite); the jar fills for 3 hours after you collect (timer is the clock, no coin cap); Vote bar reads "<Milo> earned you N coins · 5 coins per vote" with a filling jar and "Full in", and Collect (with "Jar full" under it) only when full; Photo Bank drop-down leads with the jar; jar-full pop has Collect as the main button and "Improve Milo to 70" as the link. Runs on the Dec 17 preview; preview is built from p28. Update: jar art from the user's mock (glass jar, blue lid, star coins piling up, spinning coin, sparkles, glimmer every 4s, navy "Full in" pill); preview is built from p29. Update: bar title never wraps ("Milo earned 13 coins"; if a long name still doesn't fit beside the jar it becomes "Earned 13 coins" / "Your photo is earning"); preview is built from p30.
- votedemo.py (Dec 17): test link "Yofi - Skill (Vote test)" https://claude.ai/artifact/HLt3gGwjYAt8n32oSnerWD opens straight on the Vote screen as a just-registered player (Milo 62 in Pets, welcome flow done, 0 coins, jar just started). Seeds only when nothing is saved; Reset prototype brings you back there; add #fresh to reseed. Rebuild it from each new preview: `python3 build-skill/votedemo.py <preview.html> build-skill/votedemo-seed.json out.html`.
- improvefair.py (Dec 17): touch-ups reach the next level. Update: "Improve again" in the welcome flow opens the Improve screen with the tiles (same as logged in) instead of applying the next touch-up. Every touch-up gives at least +2 (Backdrop 4/3/2, Light 3/2/2, Colour and Detail 2/2/2); price by level only (50 under 70, 100 at Gold, …; no +20% per touch-up); Improve and "Improve again" pick the biggest gain; tiles show "+N" in a navy corner pill; glow-up says "Gold: 10 coins per vote" under "N points to Gold" (or "Now earns …" on a level-up) and drops "Next goal". Milo 62 → 72 in 3 touch-ups (150 coins, ~30 votes). Runs after photobank.py; preview is built from p31.
- levelgate.py (Dec 17): calmer Level 1. Update: the Pairs coin card stays at Level 1 (user likes it); the Daily Free Roll only lets you enter photos from today's category ("Add a landscapes photo" when none fit). All duels locked until Level 2: no Photo Duel / Judge Duel / Jackpot Duel special tiles while voting at Level 1; Coin Play's coin Quick Duels and Friend Challenge show the Level 2 lock like the cash ones; the coin drop-down card reads "The Daily Free Roll · $100 every day" and opens the Free Roll. No cash or tournament pops at Level 1 ("Ready to compete!" at 70, "Ready to play for real!", "<Level> unlocked! $N tournaments", the 20-vote tournament pop, the jackpot pot pop). No streak messages in the black bar. Ready to enhance stays: "Get it to 70 for Gold: 10 coins per vote." Coin milestone pop at Level 1: "Spend them improving Milo" with "Improve Milo". Pairs toast: "Tap the Pairs card first". Runs after improvefair.py; preview is built from p32.
- smooth.py (Dec 17): voting after sign-up was janky because an observer on the whole app re-measured every photo on any change (each vote, coin, timer tick). It now runs once per frame and skips photos already fitted; coin counter and special-tile overlay write once per frame / only on change; Photo Bank bar measures its title once per change. Main-thread work over 6 votes 14.1 s → 10.8 s; script time 4.7 s → 1.2 s. Still heavy: ~1.7 MB of CSS (~17,800 rules) from earlier versions. Runs after levelgate.py; preview is built from p33 (chain: photobank → improvefair → levelgate → smooth).
- cssprune.py (Dec 17, needs `pip install tinycss2`): removes styling that can never apply. All `html.yg` rules (the dark 18-24 look; everyone runs the cream look and the <html> tag now starts without "yg"), selector parts naming classes/ids that appear nowhere in the page's HTML or scripts (built-up names like `t-${…}` keep their whole prefix; classes inside :not() never count), unused @keyframes and empty @media. 7,874 of 16,765 rules removed, 101 keyframes; CSS 1,758 KB → 996 KB, page 9.0 MB → 8.2 MB. Checked with a 49-screen before/after screenshot tour (new player to sign-up, Vote, Photo Bank, coins, Improve, glow-up, Gallery, Games, Coin Play, Free Roll): no styling differences, only random game content. Style work per vote down ~12%. Run it last; preview is built from p34 (chain: photobank → improvefair → levelgate → smooth → cssprune).
- frprizes.py (Dec 17): Daily Free Roll prizes go to voters only: 1st $50, 2nd $30, 3rd $20 (still $100 cash), 4th–20th 50 coins each (was $3 cash for 4th–10th). The "Best photos win coins" table is gone (a photo entry is still step 1). Headline "+ coins for 4th to 20th"; Games info text matches. Chain is now photobank → improvefair → levelgate → frprizes → smooth → cssprune; preview is built from p35.
- Dec 17: Photo Bank coins land a whole vote at a time (5, 10, 15 … never "4 coins"); older saves round to whole votes (photobank.py).
- Saved builds (Dec 17): `build-skill/preview-base-dec17.html` is the Skill preview as it was this morning (input to today's chain); `build-skill/preview.html` is the current Skill preview (= the preview artifact); `build-skill/vote-test.html` is the "Yofi - Skill (Vote test)" link. Rebuild: photobank → improvefair → levelgate → frprizes → smooth → cssprune on preview-base-dec17.html, then votedemo.py for the vote test. Live (`index.html`) is unchanged until "push live".
- raidfix.py (Dec 17; update: a lost raid always shows "Improve Milo", never relabelled; "Back to voting" is navy; preview built from p38): raid result offers "Back to voting" (win: + link "Back to rivals"; loss: "Improve Milo" + link "Back to voting"); the Raid <rival> page has a "Pick a photo to raid" heading and a navy "Raid ›" button on each raidable photo; the 2x badge on the coin balance is smaller and sits on the pill's top edge, clear of the number. Chain: photobank → improvefair → levelgate → frprizes → raidfix → smooth → cssprune; preview is built from p37 (saved as build-skill/preview.html, vote test as build-skill/vote-test.html).
- Dec 17: Improve screen keeps the four touch-up tiles in the sticky footer with the Improve button, so they show on short phone screens (improvefair.py). Preview is built from p39.
- Dec 17: Improve screen keeps the "Unlock Gold at 70 · Earn 10 coins per vote" card in the sticky footer with the tiles and button on every screen height (raid line hidden on short screens), and adds a "Back to voting" text link under the Improve button (not in the welcome flow, which has its own link). Preview is built from p40.
- Dec 17: Improve screen sizes the photo to the space left above the goal card, options and button (short screens: back arrow beside the name, smaller goal card), so photo, goal, options and button all show. Photo Bank "You won <photo>" bar uses the same one-line text as the jar (name moves to line 2 when long, See it in the jar spot); tapping See it clears the message so the bar goes back to the jar. Several earning photos show their total coins per vote. Preview is built from p42.
- missions.py (Dec 17, PARKED: off unless the link ends in #mission): Weekly Mission. Today's mission = qualify for the Daily Free Roll (enter today's photo + cast 100 votes); do it 7 days in a row for a seat in the Sunday Mission Freeroll (Sunday 9 PM, $250 fixed pool, same for everyone in it, only 7-day finishers). Miss a day and the run restarts at Day 1; after a seat is won the next run starts the next day. Weekly Mission page (Free Roll look: Day N of 7, 7 day dots, $250, today's Free Roll entry and 100-vote bar, one button for the next task + "Not now"), a Weekly Mission card on Games under Coin Play, a "Votes count for Weekly Mission" line on the Daily Free Roll page, and "Day N done!" / "You're in the Sunday Mission Freeroll!" pops. The earlier "add 4 photos a day" rule was removed (user: every Free Roll already needs a new photo). SIMULATED: the Sunday freeroll's players, results and payout. Test hook: `window.__wmTest(days, votes, enter)`. Runs on the current preview: `python3 build-skill/missions.py build-skill/preview.html build-skill/preview.html`, then rebuild the vote test with votedemo.py.
- improveflow.py (Dec 17, user: "The improve page scroll is frozen and the photo cannot be seen"): on short screens (the Claude app pane can be 500–640px tall) the sticky footer (goal card, tiles, Improve button) covered the photo. If fewer than 150px are left for the photo, the footer is no longer sticky: the photo gets about a third of the screen (at least 160px) and the page scrolls to the card, tiles and button. Taller screens unchanged. The big photo name is smaller under 700px tall. Runs after missions.py: `python3 build-skill/improveflow.py build-skill/preview.html build-skill/preview.html`.
- Dec 17: the Skill preview's link is now https://claude.ai/artifact/KVpZbmPXA1Bx8vCft8w5HB (this organization; the 4pwrgBdPPBWVY8JzMvGp1p link belongs to another organization and can't be updated from here).
- votetidy.py (Dec 17, user clean-up): Vote screen loses the pill under the photos ("Tap a photo to earn 5" / "N% picked this too"; the cards already show the %, the coins fly to the balance); the 2× Voting / 2× Photos badge sits centred just below the coin balance. Runs after improveflow.py.
- boxwait.py (Dec 17, user: Pairs tile came up and the Lucky Box popped over it): combo boxes (Lucky Box, bigger box, chest) wait while a special tile (Pairs, Joker, Steal, Shield, duels) or the game it opened (Pairs, raid, duel) or any pop is on screen, then open on the Vote screen with the same prize. Test hook `window.__boxTest(3)`. Runs after votetidy.py.
- luckybox.py (Dec 17, user mock-up): Lucky Box / Mystery drop pop in the mock's look: purple ribbon with the reason, chunky "LUCKY BOX!" (Lilita One, gold fill, plum outline), "Tap a gift to win up to" + coin + top prize, three bobbing gifts (teal, red, purple) with gold ribbons and "?" tags on a sunburst, sparkles and confetti, "Odds per gift" columns (2×2 when there are four prizes). Same prizes, odds, near-miss reveal and navy Collect. Runs after boxwait.py.
- raidpick.py (Dec 17, user): Pick your photo shows "Milo · Score 67" instead of "71% chance to win" (and scores in the Change list); the raid pages' banner reads "You vs Sophie" instead of the all-games rivalry record (kept on the Rivals list and in History); name ribbons on the raid pair shrink to fit. Runs after luckybox.py.
- raidlist.py (Dec 17, user): Raid <rival> list hides her scores (no level chip, no % chance) and lists her photos easiest first (lowest score on top, protected 90+ last); a raid (and a win-back, and the Steal-tile raid) is won only by beating the score revealed on the day (ties lose); the extra › after each Raid button is gone. Runs after raidpick.py.
- lvpop.py (Dec 17, user): congratulations pop when a kept improvement takes a photo to Gold (70), Diamond (80) or Elite (90): confetti, photo + new score, level medal, "<Milo> is Gold!", "Now earns you N coins every vote" (+ "safe from raids" at 90), navy Back to voting + "Keep improving". Waits for other pops. Improve screens say Elite (not Platinum) at 90. Test hook `window.__lvPopTest(62, 71)`. Runs after raidlist.py.
- diamondshield.py (Dec 17, user): raid protection moves from 90 to Diamond (80): photos at 80+ have a permanent shield (yours and rivals'); every rule and line that said 90 says 80; the Diamond level-up pop shows "🛡 Permanent shield · can't be raided" (Elite no longer repeats it); the "is home!" bar reads "/ 80" (was "/ 70"). Runs after lvpop.py.
- rivalsub.py (Dec 17, user): "Your rivals" subtitle reads "Select a rival to raid · N raids left today". Runs after diamondshield.py.
- improvegap.py (Dec 17, user): more space between the Improve goal card ("Raid protection at 80") and the touch-up tiles, so the +N pills no longer touch it. Runs after rivalsub.py.
- frfix.py (Dec 17, user: "Daily free roll add a photo not working"): "+ Add a photo" on the Free Roll page opens the photo picker with today's category chosen, and the new photo is entered in today's Free Roll (toast); today's category accepts the app's current photo categories (e.g. Landscapes takes Nature and Travel). Runs after improvegap.py.
- nosplit.py (Dec 17, user): no "Crowd split N/N" note after a close vote. Runs after frfix.py.
- votecoins.py (Dec 17, user agreed): one coin number per vote on the photo you tapped ("+15" with "crowd pick ×2" under it; a miss shows "+5"); the separate crowd-pick bonus pop is merged into it. Same coins. Runs after nosplit.py.
- raidwins.py (Dec 17, user mock-up): "Raid wins" shelf at the top of the Gallery map (was "Won photos"): trophy + ribbon plaque, "Earn N coins per vote until each photo goes back.", swipeable cards (soonest to go back first) with live hh:mm:ss countdown (purple + ringing clock in the last 15 min), time-left bar, "From @rival", coin stack + "N earned" with a "+N" pop as it earns, "Swipe for more · 1–2 of N" and a › button (3+ wins). Test hook `window.__rwTest(6)`. Runs after votecoins.py.
- packpop.py (Dec 17, user): the "Pack ready! Tap to reveal" bar over the Vote screen is replaced by a pop ("Pack ready!", pack art, "Reveal my pack" / "Later"; finished album: "Album complete!" / "Collect 100 coins"), shown once per pack when no special tile, game or other pop is up. Runs after raidwins.py.
- votefeel.py (Dec 17, user prefers the pre-sign-up vote timing): Vote screen after sign-up uses the welcome-vote feel: % appear at once (no count-up), picked photo stays still (no swing/flash), a green "+N 🪙" pill on the photo ("crowd pick ×2" under it when it applies) and 4 coins arcing to the balance that ticks up as they land (no 14-coin burst/ring/big number), result held 1.5 s, next pair fades in. Runs after packpop.py.
- misszero.py (Dec 17, user): a vote pays coins only when you pick the crowd favourite; a miss pays nothing (the flat 5 per vote now comes only with a right pick). Welcome votes before sign-up unchanged. Runs after votefeel.py.
- raidempty.py (Dec 17, user screenshot): raiding with no photo of your own shows "You need a photo" with the rival photo, "Raid with your own photo", "Add a photo" (opens the picker) and "Back to rivals" instead of a bare "Add a photo first." Runs after misszero.py.
- improvebar.py (Dec 18, user): the Improve goal bar (welcome flow and after sign-up, same screen) runs from the start of the level to its goal (40→70 Gold, 70→80 Diamond, 80→90 Elite) instead of the last 10 points, so 57 shows 57% and +4 visibly grows it. Runs after raidempty.py.
- shieldsplus.py (Dec 18, user approved mock-up): shield badge on the protected photo everywhere (blue = won shield, gold = Diamond 80+); a won shield goes onto the photo a raid would hit (best under 80) with a "Shield won!" pop (shield drops onto the photo, "Move shield" picker); "Raid blocked!" pop on return (shield takes the hit and breaks, "Luna is safe", "Raid <rival> back"); pops take turns on Vote (shield, then Lucky Box, then card pack, 3 votes apart); the jar return pop only when full; Gallery map Shields row with Move. Hooks __shWonTest, __shBlockTest, __shMove. Runs after improvebar.py.
- shieldcrack.py (Dec 18, user: "why no shield icon for raid blocked"): on "Raid blocked!" the shield takes the hit and cracks but stays on the photo (it used to fall off and leave none). Runs after shieldsplus.py.
- shieldone.py (Dec 18, user: "1 colour"): Diamond 80+ photos show the same blue shield badge as a photo protected by a won shield (no gold). Runs after shieldcrack.py.
- photobank.py (Dec 18, user: "why are coins appearing from mission bar"): when a voter picks one of your photos, the coins drop into the Photo Bank jar (up to its cap) instead of bursting out of the Your mission bar into your balance. Runs after shieldone.py.
- backvote.py (Dec 18, user): welcome-flow Improve screen link "Enter improved photo" -> "Back to voting" (keeps the improved photo, returns to voting as a guest; sign-up comes at the next step that needs an account). Runs after photobank.py.
- ribbontitle.py (Dec 18, user picked option C): shield pops use the design-system win title, white Fraunces on a tilted navy ribbon; "Luna is safe" moves to the photo corner. Runs after backvote.py.
- stageglow.py (Dec 18, design system v3): the glow-up result (before and after sign-up) is a stage screen: full-screen Yofi stage (moved to a body-level #stgHost while showing), curved ribbon, compare slider in a tilted frame with rays/sparkles and the coral +N tag, one inner panel (Photo score, coins, bar to the goal medal, heading, line), glossy buttons by cost (blue Use improved photo, gold Improve again · 25). Runs after ribbontitle.py.
- panelcream.py (Dec 18, user: "inner tile was never white"): the stage inner panel is the app cream (#FBF1DF, soft gold edge), not white. Runs after stageglow.py.
- gamechips.py (Dec 18, user kept the existing Games list and Photo Duel): cash game tiles get the glossy green price chip. Runs after panelcream.py.
- wordfix.py (Dec 18): "Head-to-head" removed from player text (Duels are open, Quick Duels, 4 rounds, face off); top-level photo earns 20 coins per vote (was 4). Runs after gamechips.py.
- stageshield.py (Dec 18, design system v3): Shield won! and Raid blocked! as stage screens (stage under the top bar, ribbon, 200px tilted frame with the shield, cream panel heading + line, coins-away chip, glossy blue button, one link). Runs after wordfix.py.
- stageduel.py (+ stg_helpers.js) (Dec 18): Photo Duel entry as a v3 stage screen: ribbon, tilted frames captioned You / rival name (real rival photo), coral VS, cream panel with Winner gets $X (follows the entry), Voters pick the winner, $1/$5/$10; glossy green Enter duel; Full rules. Question line, record and How to play removed. Runs after stageshield.py.
- howplay.py (Dec 18, user: need rules on screen): stage duel screens keep How to play as a compact cream card under the button and Full rules link. Runs after stageduel.py.
- howfold.py (Dec 18, user: How to play as a drop-down): How to play folds to one row by default; tap to open/close. Runs after howplay.py.
- howtop.py (Dec 18, user: "add on top"): How to play drop-down moves under the ribbon and holds the full rules too; the Full rules link goes. Runs after howfold.py.
- howcenter.py (Dec 18): folded How to play is a centred pill under the ribbon. Runs after howtop.py.
- stageduels.py (Dec 18): Pairs Duel and Judge Duel get the Photo Duel stage layout (re-uses stageduel + how-to-play scripts for the other duel kinds). Runs after howcenter.py.
- stagetour.py (Dec 18): Photo Knockout, Showdown, Crowd and Streak Championship entry screens as stage screens (prize pool on the stage, photos over the cream card, panel with heading/line/stats, leaderboard + You row on Championships, How to play drop-down, green Play button moved not copied). Runs after stageduels.py. NEXT: check Knockout/Showdown vertical spacing on a phone; Jackpot Duel screen not done; Vote screen v3 (calm cards, blue tabs, blue wordmark) not built; open product questions: one prize cut for all duels (now 15/10/20%), Pairs Duel "Add cash to play" vs "Enter duel", Pairs entry choices, Judge Duel "New judge" labels.
- DONE by stageimprove.py (runs after stagetour.py): the Improve screen (pick touch-ups, "Improve to 61 · 25") must become a stage screen too: blue stage, ribbon "Improve Milo", tilted frame with Hold to compare, cream panel (57 → bar to 70 medal, "Unlock Gold at 70", "Earn 10 coins per vote"), touch-up tiles, gold "Improve to 61 · 25", underlined "Enter original for free"; move "Raid protection at 80" into How to play. Same for before and after sign-up.
- stageimprove.py update (Dec 18, user: "no blue background, use the voting screen background"; "use a pop over"): Improve is a cream pop over the dimmed voting scene, ribbon + tilted frame + cream panel + glossy gold button. Pop starts just under the top menu, ribbon straddles its top edge, "‹ Paris gallery" became the ✕ close (same as other pops).
- improvemock.py (Dec 18, user mock): Improve pop with wide rounded photo, "62 → 66 | Gold at 70" row, bar, "N more points to Gold after upgrade", coins line, raid line, +N chips under tile names. Runs after stageimprove.py.
- improvemock.py v2 (Dec 18, user mock 2): laurel medals with blue ribbon tails (silver current/target, gold goal), "N more points" line removed. TODO: add the medal to the design system and reuse it on glow-up/duels.
- glowmedals.py (Dec 18, user: "we should use medals"): glow-up scores and goal use the Improve-pop medals. Runs after improvemock.py.
- glowgold.py (Dec 18, user): glow-up "Use improved photo" is gold, consistent with the Improve button. Runs after glowmedals.py.
- votecalm.py (Dec 18, user "C and A"): Vote screen calm cream Mission and Photo Bank cards with gold tabs; Yofi wordmark blue app-wide. Runs after glowgold.py.
- stgfvz.py (Dec 18, bug "got stuck improving"): the welcome-flow glow-up stage was under the welcome overlay; #stgHost now sits above #fv when the stage comes from it. Runs after votecalm.py.
- stagelive.py (Dec 18, user): "Milo is live!" as a stage screen with medals, one panel, How it works pill (coins table + shields), blue Keep voting, My gallery link. Runs after stgfvz.py.
- missionmedals.py (Dec 18, user approved): mission photo scores on the Vote screen are small medals (silver <70, gold 70+). Runs after stagelive.py. 
- stagejack.py (Dec 18, user mock): Jackpot Duel pop with blue jackpot top, tilted photos, orange VS, "Win the ribbon and earn stars", Play for $2, How to play link. Runs after missionmedals.py.
- stagejack.py update (Dec 18, user picked option 1 + "ribbon higher, colours more vibrant, less space between card and jackpot"): full brighter stage, jackpot on the stage, cream card from the photos down, coral VS, cream panel; fits a phone screen.
- stagejack.py update (Dec 18, user: "look at spacing here and copy"): spacing from the mock (bigger jackpot and photos, loose heading under a thin divider, roomier entries and button).
- stagejack.py update (Dec 18, user): cream card starts right under the jackpot; photos sized to sit inside the card.
- stagejack.py update (Dec 18, user "we need how it works"): "How it works ⌄" pill centred under the ribbon, opens the 3 steps over the screen.
- stagejack.py update (Dec 18, user): cream panel box back around the heading and entries, like the other duels.
- stagefrp.py (Dec 18, user mock): Daily Free Roll as a stage screen (prize on stage, cream card, photo cards with medals, votes panel, blue "Enter photo for free", How to play with top voters and payouts). Runs after stagejack.py.
- stagemeet.py (Dec 18, user mock): "Meet Milo" as an action pop (gold-edged cream card, ribbon, taped tilted photo with sparkles/hearts/paws, Change photo pill, blue "Score my photo", coin balance top right). Runs after stagefrp.py.
- stagefrp.py update (Dec 18, user: "does not look as good as the upload"): tighter, Jackpot Duel spacing, rays behind the photos, everything on one screen.
- stagefrp.py + stagejack.py update (Dec 18, user: "ribbon at the top of the cards, everything moved up; the design system should always have the ribbon at the top"): card starts at the top of the screen, ribbon on its top edge, prize on a blue band inside the card, dimmed app behind, no sheet handle.
- stagefrp.py update (Dec 18, user "we need the how it works"): "How it works ⌄" pill centred under the ribbon; opens top voters and payouts over the screen.
- stagefrp.py update (Dec 18, user): How it works = 3 rules (enter one photo free / 100 votes / crowd-favourite picks: top 3 cash, 4th–20th coins); top voters and payouts shown on the screen under the button.
- galmedals.py (Dec 18, user "use medals"): Gallery map, destination photo list and duel photo picker scores are medals. Runs after stagemeet.py. Jackpot Duel and Free Roll pills now read "How to play".
- stagejack.py fix: only the Jackpot Duel (not Knockout/Showdown/Championships, which share .pj). tourtop.py (Dec 18): tournament screens start at the top. Runs after galmedals.py.
- smallscore.py (Dec 18, user): small thumbnails (mission card, Gallery map, photo list, duel picker) show the score as a plain white chip, not a medal. Runs after tourtop.py.
- tourcard.py (Dec 18, user approved): Photo Knockout, Showdown, Crowd and Streak Championship take the Jackpot Duel layout (card from the top, ribbon on its edge, blue prize band with How to play pill, photos overlapping, one panel, green Play). Runs after smallscore.py.
- duelcard.py (Dec 18, user): Photo, Pairs and Judge Duel take the prize-game layout (dimmed app, gold-edged card from the top, ribbon on its edge, tight blue band with How to play pill + "Winner gets" prize, photos overlapping, entries panel, green button). Runs after tourcard.py.
- tourcard.py + duelcard.py update (Dec 18, user mocks): Knockout/Showdown/Championships keep the trophy + white prize on the blue band and How to play inside the panel; Photo Duel photos bigger.
- howpanel.py (Dec 18, user): "How to play ⌄" moves from the pill under the ribbon into the cream panel as a blue link on the duels, Jackpot Duel and Free Roll (like the tournaments); the blue band shrinks to close the gap. Runs after duelcard.py.
- ribgap.py (Dec 18, user): every game screen puts its first line under the ribbon at the Jackpot Duel distance (6px into the ribbon tail area) and the ribbon at the same height (bottom at 120px). Runs after howpanel.py.
- pairscta.py (Dec 18, user): Pairs Duel button reads "Enter duel · $1" (not "Add cash to play"); tapping still opens Add cash when short. howpanel fix: the moved link keeps its place in the column. Runs after ribgap.py.
- bandgap.py (Dec 19, user mock): 24px between the last line on the blue band and the top of the photos; 20px between the photos and the links under them; band follows the photos. Runs after pairscta.py.
- dpcard.py (Dec 19, user mock): "While you were away" as a prize pop: ribbon, blue band "Your photos earned 120 coins / 8 votes across 4 photos", photo fan, "Milo led with N votes!", rows, glossy gold Collect. Runs after bandgap.py.
- auditfix.py (Dec 19, user signed off): Welcome vote (blue Yofi, white pills, Welcome gift card with gold tab), First deposit bonus prize pop, "<gallery> is open!" win screen. Runs after dpcard.py.
- shieldpop.py (Dec 19, user mock): Shields sheet as a prize pop (ribbon, "Ready to use N/3", three shield slots, "Protect your photos", blue Keep voting). Runs after auditfix.py.
- shieldpop.py update (Dec 19, user mock): "Active shields" label, glossy filled shield with sparkles. rivalcalm.py: Rivals/History keep navy score pills (user choice), cards get the soft cream edge, Find a rival is cream. Runs after shieldpop.py.
- stagefrp fix (Dec 19): one clock icon on the Free Roll time line. framepop.py applied (Dec 19, user: "Good"): first-frame pop as a prize pop, Keep voting removed. namepop.py not applied (sheet no longer in the flow).
- signpop.py (Dec 19, user: "Ready to compete good"): sign-up pop as a prize pop. Runs after framepop.py.
- profilepop.py (Dec 19, user: "Ok"): profile as a prize pop with Cash/Coins, Cash out (greyed at $0), Voting accuracy (tracked from real votes, shown after 20), stats, best photo, next goal, Settings (holds the old menu + reset). Runs after signpop.py.
- crpop.py (Dec 19, user): every celebrate() pop standardised (ribbon, tilted photo + medal, cream panel, button by cost, link); Ready to improve / Keep voting wording; gold mission chips at 70+. Runs after profilepop.py.
- stagefrp fix (Dec 19, user: "moves in the frame"): no sideways drift; ribbon kept inside the screen.
- frtile.py (Dec 19, user: "use the tile"): Free Roll no longer auto-opens daily; slim tile on the Vote screen above Photo Bank with votes-today bar; opens once by itself at 100 votes. Runs after crpop.py.
- frtile.py v2 (Dec 19, user: "a reveal tile in voting"): no bar tile; after the 10th vote of the day a SPECIAL reveal tile on a vote photo opens the Free Roll. Opens by itself again at 100 votes. Test: __frlTest().
- tilepairs.py: Free Roll and new Pairs Duel reveal tiles in the shared neon tile style (art/frl-tile, art/pairs-tile); Pairs tile can appear while voting and opens the Pairs Duel.
- minichip.py: mission thumbnail scores are small corner badges (bottom-right) so the photo shows; gold at 70+.
- tilehide.py: special tiles no longer vanish after a duel screen has been opened and closed (a closed sheet's leftover content was hiding them).
- pptile.py: the coin Pairs tile now hides behind the crack-to-reveal back like the other special tiles, with neon-style art (art/ppc-tile); revealing it opens the 6-pair coin board.
- imflash.py: Improve pop no longer flashes when a touch-up is tapped (restyle passes run right after each re-render, before paint).
- improvelayout.py: Improve pop per user mock: taller rounded photo with no white frame, sitting below the ribbon; tighter score card and tiles.
- improvewide.py: Improve pop card nearly edge to edge with less side padding, so the photo spans almost the full card (user mock).
- improvewide.py update: photo, score card, tiles and button share the same left/right edges (user).
- improvewide.py update: ribbon narrower (82% of card), straddles the card's top edge and sits fully above the photo (user).
- improvewide.py update: in the welcome Improve pop the card keeps its normal width (the edge-to-edge widening only applies on the Gallery improve screen), so nothing is clipped at the sides (user).
- improvecap.py (Dec 19, user chose '2 steps reach Gold'): under 70 the 1st Improve adds about half the gap to 70, the 2nd lands exactly on 70; at Gold after 2 improves every tile is done and the Gold pop drops 'Keep improving'.
- improveanim.py: glow-up result counts the new score up from the old one, fills the green bar, pops the +N tag and bumps the medal (gold flash at 70).
- ribname.py: photo names no longer vanish from ribbon titles (name colouring skipped SVG text).
- halls.py (Dec 19, user chose 'drop places'): galleries renamed Lobby, Studio, Salon, Atrium, Grand Hall (were Paris, Santorini, Sunlit Coast, Meadow Days, Alpine Glow); Eiffel icon is now a gold picture frame; 'Each room holds 4 of your photos'. Scenes stay as backgrounds.
- frwelcome.py (Dec 19, user: website leads to an initial $100 Free Roll pop): new players (and any link ending #freeroll, for the website's Free Roll button) first see 'Win $100 free today' with the Free Roll art and a blue 'Start voting'. Once per browser (yofi.frw.v1); #freeroll always shows it.
- missionfr.py (Dec 19, user): Your mission card has a second line for today's $100 Free Roll (gold bar, N/100 votes, 'Entry earned' at 100); tap opens the Free Roll.
- homesite.py (Dec 19, user: 'start at the homemade website'): new players open on the landing page again; its main button 'Win $100 free today' opens the Free Roll pop ('Vote 100 times today for your free entry'), whose Start voting begins the opening. Choose your photo stays second. #freeroll links still open the pop directly.
- missioncard.py (Dec 19, user mock): mission card = navy LEVEL pill, 'Unlock Level N', 'k/4 photos at 70+', four photos with score chips and blue checks at 70+, then a '$100 Daily Free Roll · 8 PM' line with bar and N/100 votes. No 'Your mission' tab, room name or icon.
- siteclean.py (Dec 19, user): website loses 'Choose your photo', 'or try one of ours' and the sample photos; subline 'Vote on photos. Win your share of $100 every day.'
- missioncard.py fix (Dec 19, user: 'menu stuck'): the mission card no longer stays on screen over Games and Gallery (its grid rule overrode the app's inline display:none).
- grabdog.py (Dec 19, user chose 'Photo Grab + Guard Dog'): player-facing raid -> grab and shield -> Guard Dog everywhere (text, aria-label, title, alt; code and saved data unchanged); PHOTO GRAB and GUARD DOG tile art (assets/grab.jpg, assets/guarddog.jpg); revealing a Guard Dog opens a prize pop explaining it ('chases off the next photo grab… You have N of 3', blue Got it).
- votefit.py (Dec 19, user): vote photos shrink from the top centre when they'd run into the Photo Bank on shorter screens (no change on tall ones); the gold 'Your mission' tab is back on the mission card.
- votefit.py update (Dec 19, user): LEVEL 1 pill removed from the mission card.
- frrules.py (Dec 19, user): Daily Free Roll = one photo in today's category + 50 votes (was 100); at 8 PM the most-voted photos win $50/$30/$20, 4th-20th 50 coins (was voters). Counts, bars, rules, toasts, page ('Today's top photos', your photo's votes) and welcome pop ('To enter today: add a photo, vote 50 times') updated.
- onboardcopy.py (Dec 19, user signed off the boards): website headline 'Vote on photos. Win real cash.', 'How Yofi pays you' 3 steps replace the jackpot strip and old steps; photo prompt 'Add your photo' with why; '<photo> is live!' How it works open by default (coins per vote, grabs + Guard Dog, cash); mission Free Roll line '📸 0/1 · 🗳️ n/50'.
- onboardcopy.py update (Dec 19, user: 'the home page must be fun, why remove photos and jackpots'): Today's jackpots is back (How Yofi pays you now sits above it), and a hero of two photos head to head (VS, '🏆 $100 today', 'Which is better?') sits above the main button.
- lv2grab.py (Dec 19, user): Photo Grab and Guard Dog move to Level 2 (no grab/guard dog tiles, no grabs on you, grabbing blocked with 'Photo grabs open at Level 2', Guard Dog row hidden on the map, perks Lobby 'Friend challenges and coin bonuses' / Studio 'Grabs, Guard Dogs and duels'). Level 1 gets a FRIEND CHALLENGE reveal tile (art/fch-tile) opening Challenge a friend in coins (100, win 200); the coin version now shows 'Winner gets 200 coins' and a gold 'Invite on WhatsApp'.
- frfunnel.py (Dec 19, user): website 'Win $100 free today' starts the opening and opens the Daily Free Roll page on top; under 'Enter photo for free' a 'Use a Yofi demo photo' link (sample from today's category); either enters that photo in today's Free Roll. After the 5 opening votes (which now count toward the 50) the gift shows, then the same page; closing it goes to Vote.
- frfunnel.py update (Dec 19, user: 'don't repeat the page'): the Free Roll page no longer reopens after the opening votes; the gift pop keeps 'Add my photo' and its Milo link becomes 'Use a Yofi demo photo' (today's category); both enter today's Free Roll.
- pawbadge.py (Dec 19, user): Guard Dog badge = blue shield with a white paw (B); the Yofi demo photo no longer enters the Free Roll (it's just a way to get started); Level 1 friend challenge reveal is 25 coins to win 50.
- imscore.py (Dec 19, user mock): Improve score panel = current medal + 'Photo score' | 'Gold at 70' (no arrow or projected medal; the gain shows on the bar and the button).
- coachtop.py (Dec 19, user: 'hanged'): pops opened during the opening (e.g. 'Almost there! You need 25 more coins' after Improve with no coins) now show above it instead of underneath.
- improveanim.py update (Dec 19, user): glow-up shows one medal that counts up from the old score (old medal and arrow hidden).
- missionflow.py (Dec 19, user on a call: "simplify what a new player is told"): one mission at a time on the Vote screen's mission card. Level 1: vote 20 times (100 coins) → get a photo to 70 (the upload ask; your own photo enters tonight's $100 Free Roll, a Yofi demo photo doesn't) → challenge a friend (Level 2 opens). Level 2: try a photo grab (50) → play your first duel (cash entry from $1, 50) → a 2nd photo at 70 (Level 3). Level 3+: N photos at 70 opens the next level. From day two the day's first mission is the Free Roll (50 votes), then the level mission comes back. Levels open from missions (photos still open them for older saves). Website "Win $100 free today" goes straight into voting; the opening's gift pop is "Your first mission" with Keep voting; the Free Roll page no longer opens by itself before mission 2. Until Level 2: no special tiles, cash balance or Games badge; during mission 1 no Photo Bank. The photo ask runs the opening's photo flow (Meet / score / improve). Fix: sign-up pop no longer says "Milo in Pets" for two-word photo names.
- grabbuy.py (Dec 19, user: "if you get raided you will need to spend big money to get them back"): no more free "Win back" fight. Every way to get a grabbed photo back (daily grabbed pop, Rivals hero, Photo Bank row, Vote banner, Games rows) opens the buy-back pop: gold "Buy it back · 1,000 🪙" (raider keeps 500). The free return after 24 hours stays. Pop buttons that spend coins are now gold.
- coinduel.py (Dec 19, user: "every duel should be coins first and then upsell to real"): Photo Duel, Judge Duel and Pairs Duel open on a Coins | Cash switch, on Coins each time you open one from Games (Photo 100 → win 200, Judge 250 → win 400, Pairs 25 → win 50, gold button); Cash keeps the $ entries. Coin results offer the cash version (Judge Duel's "Ready for real cash?" now shows for coin players too), which opens on Cash. Games labels "Coins or $1/$2". Rival invites stay cash. A coin duel counts for the Level 2 duel mission.
- frcat.py (Dec 19, user: "Free roll category changes daily"): the Daily Free Roll rotates through the app's own categories (Pets, Travel, Nature, Family, Garden, Kitchen, Home) instead of its separate list (Food, Landscapes, Night, Style, People). The Level 1 photo mission is "Get a <today's category> photo to 70"; only a photo in today's category counts and is entered. Demo photos match each category.
- onepop.py (Dec 19, user: "3 pops all saying same, need to consolidate"): when the Level 1 photo mission's photo hits 70 there is one pop, "<photo> is Gold!" with "Free Roll unlocked" (or "Mission complete" for the demo photo), the coins-per-vote line and the Free Roll line. The separate Gold pop and "is live!" screen are skipped for that photo. Missions complete on the Vote screen; the coin-milestone pop waits until Level 2. Fix: pops no longer stall after visiting the Gallery (the grab guard counted an off-screen grab screen).
- duelstage.py (Dec 19, user: "all these duels need to be adjusted to the new standard design"): the duel play screens (Photo Duel live voting and result, cash and coins, friend challenge voting) and the Judge Duel game use the stage template: blue stage, curved ribbon title with the close button, cream sheet, white tilted photo frames with names, coral VS burst, serif heading. Cash and coin versions share these screens.
- duelstage2.py (Dec 19, user: "Fix those all"): Photo Duel result shows names under both photos; Judge Duel result on the stage (ribbon, serif heading, scoreboard with coral VS). After a coin Judge Duel: green "Play for real · win $3.20" + link "Play again · 250 coins" (the "Ready for real cash?" box goes). Win pops get a glossy blue Collect button; a photo that can't load shows the trophy.
- missionnames.py (Dec 19, user: "unlocking levels is confusing, gallery levels need 4 photos"): missions don't mention levels or open Gallery rooms. Rooms open by photos only (4 at 70). Missions unlock games directly: card label "Mission 1 of 3", reward chip names the games (Grabs & duels, Jackpot Duels, Tournaments, Championships), and finishing a set shows "New games open!" with See your new games. A game is open when either the missions or the rooms open it.
- nomisspop.py (Dec 19, user: "Not sure I need these. It's simple to understand on the banner on voting"): the opening's "Your first mission" gift pop no longer shows (the +50 coins still land, the opening closes straight into Vote), and the plain "Mission complete!" pops (vote 20, photo grab, first duel) are a toast "Mission complete · +N coins"; the mission card moves on by itself. The Gold / Free Roll unlocked reveal and "New games open!" stay.
- mission4.py (Dec 19, user: "revert to the original mission where we had 4 photos 1/4 up to 70"): the Vote card is the missioncard.py goal card again (four photo slots, k/4 photos at 70+, $100 Daily Free Roll line). missionflow's one-at-a-time missions are off (`window.__msOff`): no mission rewards/toasts or daily Free Roll mission, and its Level 1 gates are lifted (special tiles, cash balance, Games badge, Photo Bank card show again). Games open by Gallery rooms; Gold / live pops show for every photo. Delete the `__msOff` line to bring missions back.
- frtilehome.py (Dec 19, user on the category home: "I don't mind it ... incorporate the free roll on one of these categories"): the category home stays (no swap to "Choose your photo" + samples, headline kept while the grid shows). Today's Free Roll category tile moves first with a gold "$100 Free Roll" ribbon and ring; subline "Today's $100 Free Roll is <Category>. Add a photo to enter."; tapping it adds a photo in that category and enters it (`__frWant = 1`). Nature = Seasons tile, Kitchen = Baking; on Travel days the Seasons tile becomes Travel. Runs from a small script right after the home markup.
- catpick.py (Dec 20, user: "Not sure about upload any photo CTA. I do like select a category to compete in"): home loses "Or choose any photo", "Get your first photo scored free" and "Tap a category…"; subline "Select a category to compete in." (Free Roll stays on its tile ribbon); bottom "Choose your photo" becomes "Pick a category" (scrolls to the grid).
- frcta.py (Dec 20, user: "keep them on the home page as they were and lead with CTA enter daily free roll"): category tiles back as they were (order, no ribbon/ring, normal add-photo taps); a glossy blue "🏆 Enter the $100 Daily Free Roll" leads under the headline (starts voting, like the old "Win $100 free today"), then "Or select a category to compete in." above the grid.
- frcta2.py (Dec 20, user: "You left off the jackpot duels per category… The CTA needs to be below the photos"): home order is headline → "Select a category to compete in." → category photos → "Enter the $100 Daily Free Roll" → Today's jackpots (Jackpot Duel card per category) → How Yofi pays you → the rest.
- split.py (Dec 20): on the user's iPhone the new preview's main app script (one ~6.7 MB inline <script>) never ran (static home, red wordmark, buttons dead) while small inline scripts did. The preview is now updated from a split copy: `python3 build-skill/split.py build-skill/preview.html <dir>` moves inline scripts over 1 MB into app1.js…, then update the artifact with index.html + app1.js. preview.html in the repo stays single-file for the build chain.
- loadwait.py (Dec 20, iPhone debug strip: "Can't find variable: yWL"): the main script takes a few seconds on a phone; tapping a category or the Free Roll button before it's ready shows "One moment, Yofi is loading…" instead of doing nothing (the app's yWL replaces the stub). Confirmed on the user's iPhone (iOS 18.7, Claude app): with the split publish the app runs and Today's jackpots shows.
- nofrline.py (Dec 20, user: "We need to remove the free roll"; "Photo bank is touching card"): the mission card loses its $100 Daily Free Roll line (just the 4-photos-to-70 goal); vote photos keep 24px clear of the Photo Bank tab (votefit, was 8px).
- photoask.py (Dec 20, user: "We need to get prompted to enter a photo after the initial welcome bonus, as well as register"): with missions off, the gift pop after the 5 welcome votes is the original "Add your photo" (+50 coins, Add my photo, Use a Yofi demo photo) again; after the welcome Improve a guest's main button is "Enter my photo" and opens sign-up ("Ready to compete!", 18+ tick, Apple/Google/email, Maybe later) instead of going straight back to voting.
- glowfit.py (Dec 20, user: "Keep the photo size the same as the first screen"): the glow-up before/after photo uses the Meet screen's size and shape (174x221 in a 9px white tilted frame, 192x239) instead of a 182px square; the free "Enter my photo" button there is glossy blue (design system: blue = free), not gold.
- lockpop.py (Dec 20, user: "The green CTA should not take you to the gallery page", chose a lock pop): tapping a locked game's button on Games (e.g. Photo Duel "Coins or $1" under LEVEL 2) stays on Games and opens a pop with a lock: "<Game> opens at Level N", "Get 4 photos to 70 to open it. You have k of 4.", blue Got it. No toast or jump to the Gallery map.
- cmburst.py (Dec 20, user: "In voting can we get the coins flying out to you like Coin Master"): the vote reward's coin flight (gemExplosion o.mid, on crowd picks) is a fountain of 12–20 big glossy gold ★ coins (34–46px) that pop up out of the picked photo, arc with a little gravity and pour one by one into the coin balance, which counts up and bounces with a gold glow per coin. Other coin rewards keep their animation. Adds `window.__gemX(n, o)` as a test hook.
- chfix.py (Dec 20, user: "That green CTA did not launch the duel"; "The daily free roll appeared but I did not see the tile"): a challenge waiting in My games (e.g. Pairs Duel · Play · $1) opens that duel at any level (was a stale "finish your first 3 missions" toast); the Daily Free Roll card now also tops Games' Cash Play view, not only Coin Play.
- cmburst2.py (Dec 20, user: "Coins need to be bigger and come at me, see Coin Master"): vote coins start at 48–60px and swell to ~2x as they fly out toward the screen (slight blur on the closest), hang a beat, then shrink into the coin balance; 10–16 chunkier coins.
- tilegap.py (Dec 20, user: "I got the reveal tile twice. It should not appear that often"): the special "Tap to crack it open" tile on Vote shows at most once every 15 votes, whichever trigger fires (coins, shield, challenge, steal, Pairs, Free Roll reveal); the grab-a-photo mission button still opens a Steal tile straight away (`__vfForce`).
- l1duels.py (Dec 20, user: "Photo grab came up. It should be moved to level 2. Only duels should appear level 1"): at Level 1 the special Vote tile only offers duels (chal, jduel, prs, ppc, fch, jpd); photo grab, coins, shield, x2 and Free Roll reveal tiles wait for Level 2.
- cmburst3.py (Dec 20, user: "Coins still too small and flying to the banner, not out of the screen towards me"): vote coins pop out of the picked photo at ~70px, then zoom to 4–6x racing out past the screen edges toward the player (blur, fade); they no longer fly to the balance, which counts up and bounces meanwhile.
- bankbest.py (Dec 20, user: "If your photo is at its best you should not be prompted to improve on the jar drop down"): in the Photo Bank breakdown a photo with every category at its best shows "At its best" (no "↑ Improve", no next-level hint); the Vote card's goal ("Get X to 80 · Improve", "can reach …") is worked out again without such photos, and reads "Add another photo" if none are left.
- frcoinoff.py (Dec 20, user: "Remove the free roll off the coin play menu now"): Games' Coin Play view no longer shows the Daily Free Roll card; it stays at the top of Cash Play.
- cmall.py (Dec 20, user: the coin "Animation" still looked old): real votes paid out through votefeel's __vfFly (4 small coins) and gemExplosion without o.mid (bigger rewards with the "+15 …" label); both now use the Coin Master burst (big coins zooming out of the screen toward the player). Only 'small' bursts keep the old look.
- glowfit2.py (Dec 20, user: "keep the size of the photo on screen 1 [Improve] and use the animation on that size"): the glow-up before/after photo matches the Improve screen photo (348px or card width, 348:215, 18px corners, no frame, no tilt), replacing glowfit's Meet size; the blue "Enter my photo" style only goes on the full-size button, not the small link.
- onelive.py (Dec 20, user: "We don't need 'Best friends in Family is live' as we had the pop before. We need to combine them"): after sign-up the opening's "<photo> is live!" pop is replaced by one level pop: "<photo> is Gold!", chip "Gold · Live", "Live in <Category> · earns you N coins every vote", Back to voting. The level pop no longer shows over the opening/sign-up and doesn't repeat for that photo.
- onelive2.py (Dec 20, user: "add some of the text you deleted from the live pop into the one we kept"): the combined Gold · Live pop shows the live pop's next-level progress again: "N points to Diamond", a bar, "Diamond earns 15 coins per vote · 🛡️ Diamond (80+) can't be grabbed" (top level: "Top level! Earns 20 coins per vote"). Still one button.
- onelive3.py (Dec 20, user: "You don't need 2 medals, make the 70 into a medal. Remove the 10 points to Diamond"): the combined pop drops the 🥇 badge; the score is a gold rosette medal with blue ribbons (Diamond/Elite tinted); the "N points to …" heading is gone (bar and the earns/grab line stay).
- jarboost.py (Dec 22, agreed on a call): collecting a full Photo Bank jar starts 2x coins on the next 20 votes (S.boostN, the "2x · N" chip on the coin balance); the Payday pop shows a gold "⚡ 2× coins on your next 20 votes" pill. A new player's first jar fills in 20 minutes, then 3 hours (`jarMs()` replaces the JAR_MS constant). Also fixes the Payday ribbon reading "+0".
- duelend.py (Dec 22, user signed off the mock-up): finished duels show the real result again. stagetour/tourcard were dressing the finished result (.pj.gs.gr) up as a tournament entry (blank opponent, "Voters pick the winner", no button); they now skip results. Photo Duel, Friend challenge, Jackpot Duel, Judge Duel and tournament results are one stage card: ribbon ("You won!", "So close!" within 3 votes, "Not this time"), prize on a win, both photos with WINNER tag and votes, who won by how much, then "Rematch · $1" (a photo that can still improve leads with gold "Improve Milo", rematch as the link). The coin Photo Duel keeps its own result screen. Runs after jarboost.py.
- jarclear.py (Dec 22, user: "make sure that button doesn't overlay the text", "How do people even know that's happened?", signed off): the full jar card reads "Milo earned / 90 coins" clear of Collect; coins burst from the jar (were from the top-left corner); then one pop "2× coins is on!" with "+90 coins collected", "Your next 20 votes pay double", Start voting (replaces the small dark toast); while it runs a gold strip under the vote photos counts down ("2× coins · 18 votes left"), then "2× finished · Fill the jar for more". Runs after duelend.py.
- roadmap.py + roadmap.js + roadmap.css + road-assets/road.json (Dec 22, user's own road design and four clean pictures; "we can upload definitely these new missions one by one"): the missions road replaces the rooms of 4. Gallery opens on Missions (tabs: Missions, My photos, Cards, Rivals, History): Paris → Photo Duel, Santorini → Pairs Duel, Lake Como → Photo Grabs, The Alps → Judge Duel, four missions each, one at a time, +50/+100 coins. State is `S.mr = { lv, i, v0, g0, ev, open }`; `__GM.state().open` now comes from it. Finishing a place shows one pop with the user's own game card, straight into the coin entry page. The Vote card shows the same mission. Special vote tiles are bonus voting only (coins, 2×; guard dogs once grabs are open). Jackpot Duel is always open and never a mission. Tournaments and championships open after the Alps. Rivals can't grab your photos before Lake Como is done. My photos lists every photo; all photos earn. The first coin Photo Duel now really costs the 100 coins its page says. The Rivals Buy back button is gold (was nearly invisible). Test hook: `__mrTest`. Runs after jarclear.py.
- roadmap.js change (Dec 22, user: "We should never open game after a game with no mission", "maybe we need 20 votes in between"): after playing a newly opened game the next mission is always voting. Santorini: Photo Duel, vote 20, photo two, reach 70. Lake Como: Pairs Duel, vote 50, photo three, reach 70. The Alps: win a grab, vote 50, photo four, reach 70. Solo Pairs and the Free Roll are no longer missions (both stay in Games).
- grab4h.py (Dec 22, user on a call: price "1,000", "It's four"): a grabbed photo comes home free after 4 hours (`RH_MS`, was 24), in line with every other grab timing; the buy-back stays 1,000 coins (raider keeps 500). Copy that still said 24 or 48 hours now says 4. Runs after roadmap.py.
- roadmap.js change (Dec 22, user on a call: the welcome already covers voting and a first photo; "vote for 20 and then do the photo duel. That should be Paris"): Paris is Add a photo, Improve photo (both arrive ticked from the welcome, not paid again), Vote 20 (counted from there), Play a Photo Duel. The duel opens after the votes (`at: 3`, +100 coins to play) and playing it finishes Paris ("Next stop: Santorini"). Santorini is now Vote 20, second photo, improve it, reach 70, so a vote still sits between two games. Older saves are moved over once (`S.mr.wl`).
- coinany.py (Dec 22): the coin Photo Duel takes any photo, so Paris can't stall on a photo under 70; cash Photo Duels still need 70+. The under-70 page has the Coins / Cash switch, and "Play for cash" after a coin duel leads to the Cash side ("Improve Milo to 70"). Runs after grab4h.py.
- roadmap.js change (Dec 22, user on a call: "I like that", then "Yeah" to adding the jar and double coins): Paris is Vote 20, Play a Photo Duel, Collect your jar, Vote 20 with 2×; the photo and improve stops are gone because the welcome covers them. The jar is filled when the player reaches that stop (min 60 coins), so the 20-minute first jar can't hold up the road. The voting backdrop now follows the place you're in (`__mrAt`), not the newest open game. The "You've got N coins" pop, which sells Judge Duel, waits until Judge Duel is open. Saves are moved over once (`S.mr.wl = 2`).
- roadmap.js change (Dec 22, user on calls: "play 20 [votes] and then qualify for the free roll", Pairs straight after "just maybe fun", "always want to start it with votes"): Paris is Vote 20, Free Roll (the page opens by itself; enter, or "Not today, next mission"), a free round of Pairs, Vote 20 (the jar is full 10 votes in), then Photo Duel opens with 100 coins. Santorini is Vote 30, second photo, get it to 70, a coin duel with it, then Pairs Duel opens. Lake Como starts with its votes so two games never touch. "Reach 70" now means the photo you added last, and "add a photo" always means a new one. Saves are moved over once (`S.mr.wl = 3`).
- frfirst.py (Dec 22): the Free Roll takes 20 votes on a player's first day and 50 after that (`__frN`), everywhere the count shows; the page names your photo, says "You've qualified!" and shows your entry; in Paris the page and its reveal tile no longer open by themselves mid-vote; the free Pairs round ends with "Today's best" (simulated scores). Runs after coinany.py.
- cash70.py (Dec 22, "we can force it to go 70. And you improve it, and then goes back"): improving a photo from the cash Photo Duel page leads back to that duel at 70 ("Ready for cash!", "Back to my cash duel"). Runs after frfirst.py.
- roadmap.js change (Dec 23, user: "I'm happy with all the changes… do all the changes we spoke about"): the road is 12 places and never ends. Two patterns take turns: odd places are vote, game, vote, game; even places are vote, new photo, reach 70, a game with it. Votes: 20/20 in Paris, rising to 50/30 in Rio. Places 5 to 12 win 500 coins; after Sydney it is Paris again as Level 13 (100 votes, 1,000 coins). When the bar before a game fills, that game pops up straight away ("Unlocked!"), then its result goes back to voting. A finished place gets the star, trophy and confetti pop. Free Roll stop uses its real tile. Saves are moved over once (`S.mr.wl = 4`).
- places.py (Dec 23): the eight new place pictures (`road-assets/places/`), also the voting backdrop; Photo Duels and Judge Duels keep the rival (and photo) shown on the duel page through to the result and into "Play for cash"; Judge Duels count for missions; the coin jar fits the Photo Bank card and always shows the rate; the Improve button stays above the bottom bar; Games runs Coin Play, Free Roll, Jackpot Duels, Quick Duels, with a bigger Jackpot card ("Beat this pet") and the pot as the red badge on Games. Runs after cash70.py.
- pairsduel.py (Dec 23, user on a call: "Fun that. I like that."): a coin Pairs Duel is now a real match against the rival on the page (it was the solo coin round with a name on it). Same 8-pair board, 12 turns: most pairs, then fewer turns, then the faster time. The result shows both runs and offers the cash duel. Runs after places.py.
- jpchamps.py (Dec 23, user on calls: "one jackpot page where you see the category versus the top versus yours… challenge… for $1", "move all of my photos to… redo that one"): Jackpot Duels shows every category with today's top photo against yours, the pot and one button (Challenge or Defend · $1, Improve to 70, Add a photo). Your other photos in the category sit under it; tap one to put it in (`S.jpPick`), tap your big photo to improve it. The My photos tab left the Gallery; old links to it open this page, and the "!" on Gallery went with it. Runs after pairsduel.py.
- pairsstage.py (Dec 23, user: "The pairs entry and win pops not consistent with the others"): Pairs and Pairs Duel results use the shared stage (rays, ribbon, tilted frames, burst VS, prize box, glossy button) and the shared "You win!" pop; the cash entry has the Coins / Cash switch and entry box; names on entry cards are no longer cut off; the Judge Duel result fits the phone; coin results all say "Play for cash". Runs after jpchamps.py.
- trophy.py (Dec 23, user: "Instead of the blue ribbon add a trophy"): the leading photo wears a gold trophy instead of the blue ribbon or crown, and the wording says trophy. Runs after pairsstage.py.
- winfit.py (Dec 23, user: "You win covering trophy"): the prize box in the "You win!" pop sits clear of the trophy and the prize is the big number. Runs after trophy.py.
- waiting.py (Dec 23, user on calls: "even a duel is really a 1 to 2 sit and go", then "Yes 1.7. The flow needs to sit in my games waiting"): cash Photo, Pairs, Judge and Jackpot duels are taken on entry and wait in My games (`S.gw`: Finding your match, Voting now, Result ready) while you keep voting; "Votes are in!" brings the reveal. Cash entry pages show "?" until matched; a rival who challenged you is named. Coin duels stay instant. Matching is simulated (about 15 seconds, then about 30 for votes). A $1 Pairs Duel pays $1.70. Runs after winfit.py.
- roadmap.js change (Dec 23, user: "I played pairs and then got this. So voting in between"): the last game of a place no longer leads straight to "Paris done!". The road shows four ticks and a last step, "Vote 10 to finish"; those 10 votes count towards the next place's first mission.
- smallfit.py (Dec 23, user screenshot: "Banner overlapping bottom"): fits his phone, where the app gets about 393 x 718 to 750. The 2x banner becomes one slim line beside the Photo Bank tab when there's no room; duel entry and result pages scale so the main button is always on screen; the Improve button clears the bottom bar. Test at 393 x 718 as well as 852. Runs after waiting.py.
- improvefit.py (Dec 23, user: "Improve photo size looks wrong and very stretched"): on Improve the photo keeps its own shape and takes the free space; the score box is one line (medal, bar, next medal). Replaces the fit script in places.py. Runs after smallfit.py.
- coinscentre.py (Dec 23, user: "coins coming at me… from center", "do we need the green plus point notification"): coins burst from the VS in the middle; the green "+15" notes are gone and the balance counts up. Runs after improvefit.py.
- coincount.py (Dec 23, user: "Does the coin balance animate when climbing"): the balance climbs once, coin by coin, instead of twice. Runs after coinscentre.py.
- roadmap.js change (Dec 23, user agreed to "Vote 10 before the game in those six places"): in photo places, reaching 70 pays its coins and goes back to voting; "Vote 10, then duel" (or grab) fills before the game pops up. Every game now has voting before and after it.
- jpfull.py (Dec 23, user: "Duel jackpot not opening up full screen with all the categories"): the jackpot card on Games opens the full Jackpot Duels page instead of one category's pop; its button is "Pick a duel". Closing a duel opened from that page returns to it. Runs after coincount.py.
- duelalign.py (Dec 23, user: "Pairs duel button not aligned with other duels"): the three Quick Duels tiles line up (picture, name, button) on Games and Coin Play; names clear of the edges, coin buttons lose their green edge, Friend Challenge button sits inside its card. Runs after jpfull.py.
- coinplayfix.py (Dec 23, user: "Pairs duel is not free, it costs coins"): Coin Play tiles show real prices (Photo 100, Pairs 25, Judge 250) and open the same entry pages as Games, instead of old screens (free solo Pairs, "Start now · Free", straight into judging). Runs after duelalign.py. The solo warm-up round on the Paris road stays free and now uses the "Pairs +50" picture (roadmap.js).
- tonight.py (Dec 23, user approved the mock-ups): "Tonight" schedule card on Games (8 PM Daily Free Roll, 9 PM Crowd Championship $5, 10 PM Streak Championship $5, local time), replacing the Free Roll card and the Hourly section. Each button opens that game's page. Championship spots can be bought ahead, one run each, refunded if the player never got to play. New-day pop-up with the theme and schedule. Free Roll day runs 8 PM to 8 PM local, with a simulated result (50 coins for 4th to 20th). One go per photo in the Free Roll, Showdown and Photo Knockout. Jackpot recap only shows to players who were in it. Runs after coinplayfix.py.
- week.py (Dec 23, user's own design for the daily pop-up, after approving the "Complete the week" mock-up): daily themes are now Mon Nature, Tue Food, Wed Scenery, Thu Pets, Fri Travel, Sat Festive, Sun Love, each with a picture header (week-assets/, cut from the user's image until clean ones arrive). "Your week" fills one day per Free Roll entry: 3 days 200 coins, 5 days 500 coins, 7 a free championship spot (S.tkt). Missed days: that theme's photo + 50 votes. Weeks run Sunday 8 PM to Sunday 8 PM. Runs after tonight.py.
- frontweek.py (Dec 24, user: "That works" to the front page mock-ups, "Don't prefill the name"): front page shows the seven daily themes (today's first), every tile starts the same welcome as the Free Roll button with its category picked, the player types the photo's name (box starts empty; blank = "My pet" / "My photo"), and a photo for another day isn't put in today's Free Roll. Run after week.py.
- weekcatch.py (Dec 24, user: "I am not sure about these 2. Why do we need them", then "Yes"): the "Catch up 50 votes" pop-up is gone. Tapping a missed day in Your week shows the photos that fit (plus a + tile) in the same screen, and the day's tile counts "12/50 votes". The prize reads "Free spot in a $5 championship". Players keep 12 photos (was 6; a full week needs 7): a photo that hasn't been improved is stored once, and when the phone's storage is full older photos are made smaller; photos are never deleted (the old save dropped all but 3). Runs after frontweek.py.
- frclean.py (Dec 24, user's own improved mock-up of the Daily Free Roll page): one screen, no scrolling on 393 x 718: prize, category, one large photo (arrows or swipe for more), vote bar, "Vote to qualify", How to play and Today's top photos inside the same card. The button enters the photo and goes to voting; the day in Your week now fills, and "Pets done!" shows, when the votes are cast (20 on the first day, then 50), not on entry. A photo that never qualified gets its go back. Runs after weekcatch.py.
- prizehead.py (Dec 24, user: "The 100 looks much better in original… true for a lot of the pops", "Pet day you covering the photos"): every blue prize band is plain deep blue with a bigger gold number with depth and round heavy Fraunces (opsz 9); daily pop-up words sit above the pictures, $100 between them. Runs after frclean.py.
- poptidy.py (Dec 24, user: "Go through all pop and Improve"): Photo Bank, card packs and profile photo pops get the ribbon and glossy buttons; long titles clear the ✕; shorter words on the grab, buy-back, 2x, guard dog and win pops; "Ready to improve!" names the real next level; the welcome says 20 votes on day one; "Invite on WhatsApp" fits; one-price duels centre the price. Runs after prizehead.py.
- friendface.py (Dec 24, user: "Yes" to the mock-up): Challenge a Friend shows the whole duel photo with the player's face as a corner badge, a blue "?" for the friend; the invite card has the face and "Larry challenges you"; cash challenges show $ on the invite and in the WhatsApp message (were coins). Runs after poptidy.py.
- resultfix.py (Dec 24, user: "Check those": duel results, Unlocked pops, jackpot news): you are always on the left, from entry through live voting to the result (also Jackpot Duels); a Jackpot rematch keeps the stake you played; Pairs Duel results read like the other duels ("Not this time", "Maya won by 5 pairs", no "You lost $1.00"); last night's jackpot uses the shared prize pop; Judge Duel win shows your face or the trophy, never a stranger; the star over "Paris done!" stays on screen; long ribbon titles clear the ✕. Runs after friendface.py.
- coinclear.py (Dec 24, user: "The pre reg voting needs coin flying out but do not let the coin fly over the balance pre and post"): the five votes before sign-up and the welcome gift use the big coin burst from the VS (8 coins, 18 for the gift; the next pair waits 1.9 s so the result shows); before and after sign-up coins leave sideways and down and are never drawn over the top bar with the balance. Shared `window.__coinOut`. Runs after resultfix.py.
- photohold.py (Dec 24, user: "I don't want the photo position or size to change between these 2 screens", "Remove rivals text"): the glow-up before/after photo sits at the exact place, size and crop it had on Improve (`window.__phHold`, measured just before the change); no "Drag to compare" or "Photo score" words. "<photo> is live!" loses the rivals line, shows what this photo earns now, and fits one screen. Runs after coinclear.py.
- luckystage.py (Dec 24, user: "These 2 are different styles and fonts"): Lucky Box and Mystery Drop use the shared prize pop, same size before and after the pick; the 10-in-a-row chest is now "Big Box!" (it showed the Photo Grab picture). Odds and prizes unchanged. Runs after photohold.py.
- signuphead.py (Dec 24): "Ready to compete!" sign-up pop gets the shared prize header and fits a 718px phone. Runs after luckystage.py.
- coinhigher.py (Dec 24, user: "Coins need to fly a little higher but not over balance"): vote coins pop up first, then fall sideways and down, in sign-up and normal voting; every step is held below the balance. Runs after signuphead.py.
- frflick.py (Dec 24, user: "How can I change the photo need a icon to flick through all photos of same categories"): the Daily Free Roll photo always has ‹ › arrows and dots; they go through every photo in today's category that hasn't had its go, then "Add another pet photo". The page fits his phone (view about 430 x 820). Runs after coinhigher.py.
- missionpay.py (Dec 24, user: "That mission payoff makes no sense as after the pair game you don't unlock the other game immediately"): a mission card shows only what that step gives straight away; the place's prize shows on the "Vote 10 to unlock" step that opens it. The last game pays its own coins at once (Paris: same 100 in total, 50 + 50; places with a 500-coin prize now also pay 100 for the game). Free mission buttons blue, coin ones gold; one 2x tag under the coins. Runs after frflick.py.
- unlockplay.py (Dec 24, user: "Photo duel unlocked in a pop but it took me to the journey gallery and it was locked"): the unlocked pop opens the game it unlocked ("Play Photo Duel"); journey steps to come show their number instead of a padlock, and a game you already have can be played from there. Runs after missionpay.py.
- missionpack.py (Dec 24, user: "Should we build pack reveals into the missions", "Card pack always needs voting before it", "Or we could use a pop to show pack"): one vote mission in every place pays a card pack instead of 50 coins (mission 3 in vote/game places, mission 1 in new-photo places). A pop shows the sealed pack, one tap opens it, the cards flip, the album bar fills. Never opens within 3 votes of another pop (the bar says "Your pack is coming"). A full album pays the 50 coins again. The 50-votes-a-day pack is removed. Runs after unlockplay.py.
- jackfirst.py (Dec 24, user: "there is a delay in loading the jackpot duels on the start page. Check they load before I can click"): the jackpot cards are drawn with the page (small pictures, same day-seeded amounts and leaders as the app, `window.__jp0`), at the same moment as the tiles and the button (4 s instead of 13 s at phone speed on 4G). A tap made while the app is loading is kept and runs when it is ready. Runs after missionpack.py.
- startrow.py (Dec 24, user approved the mock-up): start page shows Jackpot Duels without scrolling: today's category big, the other six days in one row to swipe, shorter jackpot cards right under the Free Roll button. Games keeps its order (user: Jackpot Duels must NOT go above Tonight). Runs after jackfirst.py.
- cardprizes.py (Dec 24, user approved the mock-up): a full album pays 500 coins, each finished row of three 50, three spares swap for a pack, one gold card (about 1 pack in 6, always by the 6th), sets run two weeks (first one Dec 21 to Jan 3). Trades only for the last ordinary card. Coins only, never cash, because packs are random. About 5 mission packs finish an album. Runs after startrow.py.
- homehero.py (Dec 24, the user's own start page design, sent as a picture): one card for today's Free Roll with the button inside, "Coming up" with the next six days in two rows, "Today's jackpots" with a trophy, all inside 820px. The Pets picture is `home-assets/pets-hero.webp`; other themes use their daily picture until there is one like it. Replaces the swipe row and heading of startrow.py. Runs after cardprizes.py.
- homespace.py (Dec 24, user: "The start page pls keep the spacing you don't need to cramp things in"): sizes and spacing measured from the user's picture, scaled to the phone's width; the six day pictures come from the same picture (`home-assets/<theme>.webp`). Do not squeeze this page to fit the screen; the jackpots are reached by scrolling. Runs after homehero.py.
- dayheroes.py (Dec 24, the user sent a finished card for every theme but Pets): each day's Free Roll card on the start page uses his picture edge to edge (`home-assets/<theme>-hero.webp`, his cards with words and button taken out); words, trophy and button are live on top. Runs after homespace.py.
- myweek.py (Dec 24, the user's own design for the Gallery page, sent as a picture): "My week" is the first Gallery tab: today's Free Roll, seven category tiles, My photos, rewards at 3, 5 and 7. Any order; a photo added this week fills its category. One "Add your photo" pop behind every add button for signed-up players (pickPhoto, __fvPick, addCatPhoto, yWL, upload labels), and the tapped category carries through. Photo limit 12 -> 28. "X is live!" leads to My week. Pictures in `home-assets/week/`. Runs last.
- addpage.py (Dec 24, the user's own "Add a photo" design, sent as a picture: "This feel right for add a photo"): a full page behind every add button for signed-up players. The week is one upload a day, any photo counts, Monday to Sunday (3 days 200 coins, 5 days 500 coins, 7 days free entry to the $5 Championship; only a reward that can still be reached is shown). Themes are inspiration only; just the Free Roll has a set theme. My week shows the days with their photos, then the best photo of each theme. Pictures in `home-assets/add/`. Runs last, after myweek.py.
- firstadd.py (Dec 24, user: "The idea is replace the add your photo with the new one"): a new player gets the same Add a photo page after the five votes, with the welcome gift on a gold strip and the theme tapped on the start page glowing. The Photo Bank Add button on Vote opens the page too. Runs last, after addpage.py.
- livevote.py (Dec 24, user: "You don't need to see the week again at the end. Rather go to voting"): the "is live!" pop has one button, to Vote ("Start voting" for the first photo, "Keep voting" after). The day reward pops lose their "See my week" link. Runs last, after firstadd.py.
- livepop.py (Dec 24, the user's own "is live!" design, sent as a picture): one pop for the first and every later photo: his satin ribbon with gold edges, coins and laurel medal cut from the picture (`home-assets/live/`), name sized to fit, medal and next level by score. Runs last, after livevote.py.
- signcard.py (Dec 24, the user's own sign-up design, sent as a picture): "Enter <name> for free", same ribbon, frame and medal as the live pop (`window.__lvTop`). Skipping sign-up no longer says the photo is live. Runs after livepop.py.
- satin.py (Dec 24, user: "I like the ribbon reflection and shading", "fix all the ribbons"): every curved title ribbon is dressed in his satin ribbon (`home-assets/live/ribbon.webp`) as it appears; text sizes itself. Runs last. New pops can keep using the old ribbon helper: it is restyled automatically.
- gallery.py (Dec 24, the user's own gallery design, sent as a picture): the first Gallery tab is "Gallery": theme chips, one big photo with the wavy medal, Improve and points to the next level, the theme's photos in threes, then the other themes and "Still to add". The week and Free Roll now live only on the Add a photo page, which opens on the first visit of a day until that day has a photo. Runs last. Medals on Improve and Glow-up stay round (user: "Don't change medals").
- cashtap.py (Dec 24, user: "Make sure real cash text clickable on start"): the blue "real cash" in the start headline does the same as "Enter a photo for free", also while loading. Runs last.
- direct.py (Dec 24, 19:12 and 19:20 feedback): start page buttons open the camera roll at once (the 50 coins come with the first photo, no votes first; also works while loading); a theme already chosen goes straight to the camera roll, the Add a photo page is only for "any photo"; the week card shows the photos of the week; Crop or rotate on the photo step (4:5 frame, drag, pinch, zoom, straighten, rotate); no flash between Improve and Glow-up (cards are dressed before paint); voting starts with fresh matchups each visit, none twice until all are seen; Back to voting fits under Improve; flying coins are sharp star coins. Runs last.
- freetop.py (Dec 24, 19:32, user: "Move game of the week to top of add a photo"; read as the daily Free Roll card): Free Roll first, then Your week, then inspiration. Runs last, after direct.py.
- nodays.py (Dec 24, 19:35, user: "Start page we not locking days to theme"): start page tiles have no day labels, heading "Need inspiration?", clean pictures from `home-assets/add/`; the photo step no longer names a day. Only today's Free Roll has a set theme. Runs last, after freetop.py.
- anypop.py (Dec 24, 20:21, user design picture "Add your photo"): this pop opens before the camera roll whenever a photo is added inside the app, with or without a category (20:22: "And when there is too I think"). Art in `home-assets/anypop/`. The full Add a photo page opens on the first visit of a day and from "See my week". The start page still goes straight to the camera roll. Runs last, after nodays.py.
- startpop.py (Dec 24, 21:51, user: "Start page enter a photo not going to new page"): the "Add your photo" pop opens from the start page too (hero, "real cash", theme and jackpot tiles). Replaces the "start page goes straight to the camera roll" rule. Runs last, after anypop.py.
- nopush.py (Dec 24, 21:54, user: "Remove the category push"): the "Add your photo" pop has the same words and pictures everywhere ("Any photo counts."). A tapped category is still remembered for the next screen. Runs last, after startpop.py.
- cropimp.py (Dec 24, 23:48, user: "You don't need change photo as you just uploaded. We don't have crop and rotate"): no "Change photo"; "Crop or rotate" on the photo; Crop button on Improve until the first improvement; Improve and glow-up show the whole photo; ribbon and card edges not cut off. Runs after nopush.py.
- catdirect.py (Dec 24, 23:54, user: "when a category is selected you cannot take people to the add a photo pop"): a chosen category always opens the camera roll straight away (Free Roll, theme tiles, jackpots, missions, and the start page tiles). The "Add your photo" pop is only for buttons with no category and the start page main button. Pop text shrinks to fit. Runs last, after cropimp.py.
- reels.py (Dec 25, 00:05, user: "Let's add the coin master [mechanic] to the game", after his wife said voting is "not fast enough not interactive enough"): each pick stops one of three reels; a match with the crowd lands the target symbol. 2 of 3 = 10 coins, 3 of 3 = 50 coins, a free grab (once unlocked) or a card pack. Replaces the three gift dots and their streak gift boxes. Next pair in about 0.5-0.7 s (was about 1.9 s). Runs last, after catdirect.py.
- spinpay.py (Dec 25, 00:27, user: "clicking the tile is ... the spin button ... make the slot start and stop, the payoff"; 00:28: "The background sound I mean", "With a win sound"): every vote spins all three reels, stopping at 0.32/0.56/0.82 s. Match = three coins, +10 (more on a streak) and the star-coin burst; miss = coin, heart, something else. Original background loop, spin, stop, win and miss sounds made in code; speaker button beside the reels (`S.sndOff`). Replaces the one-reel-per-pick rule and the 50-coin, grab and pack prizes of reels.py. Runs last, after reels.py.
- hopscotch.py (Dec 25, 00:36, user uploaded "Hopscotch-Loop.wav"): background music on the Vote screen is his loop (`home-assets/sound/hopscotch-loop.mp3`, 128 BPM, 30 s, gapless). Spin, stop, win and miss sounds stay the ones made in code. Licence to be confirmed by the user before going live. Runs last, after spinpay.py.
- hopwin.py (Dec 25, 00:38, user uploaded "Hopscotch-Win.mp3", "Win sound"): plays the moment the third coin stops, music stays low under it (`home-assets/sound/hopscotch-win.mp3`). Licence to be confirmed by the user before going live. Runs last, after hopscotch.py.
- reelspecials.py (Dec 25, 00:49, user: "Have the reveal tiles now all appear on the 1/2/3 positions of the slot and not the tile reveals"): Joker, 2x votes, 2x photos, Guard Dog and Photo Grab land as three of a kind on the reels; no card ever covers a photo. Runs after hopwin.py.
- boosts.py (Dec 25, 00:50 to 00:58): one 2x badge beside the reels, 2x photos on the Photo Bank tab, title never under the Win pill; music starts only on the Vote screen and is his "Hopscotch Upbeat" upload (`home-assets/sound/hopscotch-upbeat.mp3`). Runs last, after reelspecials.py.
- raidreels.py (Dec 25, 08:42, user design picture "Reel wins", "Let's use these"): his jester hat, 2x thumb, 2x photo, corgi shield and raccoon on the reels in a gold frame with cream cells; coin and heart drawn to match (`home-assets/reeltiles/`). "Photo Raid" replaces "Photo Grab" in all player text. Photo Raid can land by itself once raids are unlocked. Reels are anchored above the Photo Bank tab. The raid screen itself is unchanged: his new "Pick a photo to challenge" screen is waiting for his choice (08:44: "compare both before we change"). Runs last, after boosts.py.
- raidlogo.py (Dec 25, 08:54, user: "Keep the original but use the new photo raid logo with 3 elements"): when three raccoons land, the original Rivals raid screen opens with the "Photo Raid!" sign and three raccoons in place of "Your rivals". The separate "Pick a photo to challenge" screen was not chosen. Runs last, after raidreels.py.
- raidback.py (Dec 25, 08:56, user: "Good"): after losing a raid won on the reels, "Back to voting" is the main button and Improve is the link. Raids from the Rivals tab are unchanged. Runs last, after raidlogo.py.
- reeltest.py (Dec 25, 08:56, user: "Let's play the new voting with the new elements"): TESTING ONLY, leave out before going live. Profile > Settings > "Test: play every reel win" lands each special in turn on the next crowd matches. Runs last, after raidback.py.
- bigphotos.py (Dec 25, 09:07, user: "You reduced the size of the voting photos. I prefer them bigger and the reel smaller"): reel tiles 77 > 50px (42 on short phones); photos fill the height between the title and the reels at full width. Runs last, after reeltest.py.
- grabword.py (Dec 25, 09:55, user: "It's called grabs"): "Photo Raid" is "Photo Grab" again, and raid/raided read grab/grabbed everywhere, including the reels and the raccoon sign. This is the settled name. Runs last, after bigphotos.py.
- grabhub.py (Dec 25, 10:52, user: "I like the icon. Let's build it"): raccoon icon beside the reels with a red 1 when a photo is taken; opens Grabs (Grab side with rivals, Guard side with Guard Dogs). Rivals leaves the Gallery menu. "Win back · Free" replaces the 1,000 coin button and uses one daily grab; buying back is the link. Also adds the preview-only button "Test: a rival grabs your photo" (remove before live, with reeltest.py). Runs last, after grabword.py.
- grabguard.py (Dec 25, 11:14, user: "Perfect" to five preview pictures): names stay Grab and Guard, "Protected" is the label on a safe photo. Three Guard Dogs open Guard to pick the photo to protect, then "Back to voting" (leaving without picking puts the dog on the best photo under 80; no photo to guard = the old pop). The icon opens Guard while a grab hasn't been looked at (red 1), otherwise Grab. The grabbed photo card moves from Grab to Guard; unprotected photos show points left to 80 and Improve. Runs last, after grabhub.py.
- Dec 25: the Skill preview's link is https://claude.ai/artifact/MGCxihxC9PSoTmho4Egaob (KVpZbmPXA1Bx8vCft8w5HB belongs to another organization and can't be updated from this one).
- startroutes.py (Dec 25, 12:02, user: "daily free roll should open the daily free roll pop", "Start voting free"): start page main button and "real cash" open the Daily Free Roll pop over the page; the six pictures and "Start voting free" open the welcome voting; after 5 votes a voter gets the sign-up card "Keep your 75 coins". Replaces the start page rules in startpop.py and catdirect.py (jackpot tiles unchanged). Runs last, after grabguard.py.
- fivecount.py (Dec 25, 12:12, user: "Ok"): the five welcome votes count: a new player sees 5 of 20 in the Daily Free Roll and in the first Paris mission. Runs last, after startroutes.py.
- votepct.py (Dec 25, 12:22, user: "Only show the perc of votes per tile if you don't win coins and align both tile percentages"; "I entered daily free roll on sign up and it asked me to enter again on mission"): percentages only on a miss, level and centred, held 0.9 s; none on the welcome votes. A photo already in today's Free Roll completes the mission step by itself ("You're in for $100!"). Runs last, after fivecount.py.
- lastspin.py (Dec 25, 13:14, user: "Let's try this"): mission payoff on the reels. Countdown from 3 votes to go, the prize flies onto the reels before the last vote, the last spin always lands it (third reel slows with a drum roll), the tiles merge and the unlocked pop opens. Short version for missions that only pay coins. Adds the preview-only button "Test: mission payoff" (remove before live). Runs last, after votepct.py.
- photofit.py (Dec 25, 13:40, user: "The photo side space should not be there / The green part of progress bar makes no sense", picked "B"): on Improve and glow-up the frame takes the photo's own shape (no blurred sides, nothing trimmed), same size on both screens; the progress bar is one solid blue. Runs last, after lastspin.py.
- packcta.py (Dec 25, 14:50, user: "When you on a pack you should have CTA to take you to see our collection", "Yes" to the mock-up): after the cards flip "See my collection" is the main button and "Keep voting" the link; the collection opens with the new cards glowing and tagged "New". "Album" reads "collection" or "set" in card texts. Runs after photofit.py.
- welreel.py (Dec 25, 14:50, user: "We need to build the voting pre reg with the slot", "Yes" to the mock-up): the five welcome votes spin the reels (three coins, +5 each), the fifth lands three gifts with a drum roll, then the sign-up card, which adds "Next: match the crowd to win 10". Total stays 75 coins. Runs last, after packcta.py.
- duelgap.py (Dec 25, 18:06, user: "After the photo dual. The pairs unlocked immediately... it needs at least 10 votes", "Ok" to the pictures): any vote mission that opens a game needs 10 votes after the last duel result (`S.mr.gv`), so a cash duel's late result or a duel replayed from Games can't be followed straight away by an unlock. Runs last, after welreel.py.
- resultwait.py (Dec 25, 18:06, user: "Preview results coming in", "Ok"): while a cash duel is out, the unlock card says "Duel result coming" with the duel's own votes on the bar ("9 of 15 votes in"), then "Your result is in! Tap to see it"; the 10 votes start after the result. Before live: real matching can take up to an hour, so let the unlock carry on if no match is found in a couple of minutes. Runs last, after duelgap.py.
- resultwords.py (Dec 25, 18:33, user: "Is that consistent with other results of games notifications", "How do we fix" after the pictures): all four cash duels use one set of words on the mission card, the pop-up and My games: "Voting now · 9 of 15 votes" or "Maya is playing", then "Your result is in!" and "Watch the reveal". Nightly games keep "Winners are in". Runs last, after resultwait.py.
- galcard.py (Dec 25, 21:05, the user's own second gallery design, sent as a picture, after "Why photos formatted that stretched"): one white card holds the big photo with its theme tag, medal, name, Improve and a points bar between level marks (70 coin, 80 diamond, 90 purple gem); the other themes are photo tiles two across (was thin strips); "+ Add photo" sits beside the title. Theme chips and the big bottom button are gone. A theme with 2+ photos shows them as small pictures in the card; an odd tile row is filled by a theme still to add. "Vote to earn N more" on the Gallery button is now "Earn N more" so it fits. Gallery tabs use the serif. Runs last, after resultwords.py.
- galcat.py (Dec 25, 21:14, the user's own design, sent as a picture: "On. A category"): tapping a category tile, or the category tag on the big photo, opens that category's page: "‹ My gallery", name and count, + Add photo straight into that category, a big photo with arrows, "1 of 3" and swipe, the Improve card, then all its photos three across with names and medals (blue ring and tick on the one showing; "Add another" while there are fewer than three). The small pictures inside the My gallery card are gone. Runs last, after galcard.py.
- galweek.py (Dec 25, 21:35, user: "Is that steak hidden. Should it show in the gallery too", "Weekly complete", "The steel may need to be ontop of the photo", "Yes" to the pictures): "Complete the week" card above the big photo on My gallery: seven days, a blue + on today (opens Add your photo) and "Today wins 200" or "2 more to 500", only prizes that can still be reached. Once today is done it is one line ("3 of 7"); tap to open the days. Same days and prizes as before. "Complete the week" replaces "1-day streak" and "Your week" in the Add your photo pop and the week pops. Runs last, after galcat.py.
- comeback.py (Dec 25, 22:09, user: "Could we combine a photo grab with coins earned", "Find the grab a photo element we used earlier", "Yes. Make it fun"): one "While you were away" pop for overnight coins, a full Photo Bank, a grab and a blocked grab. Coin stack from the user's picture (assets/coinstack.webp), the reel raccoon cut out (assets/raccoon_cut.webp) snatches the photo; Collect, then the same button becomes "Win Milo back · Free" (or "Buy … back · 1,000"). Closing always pays the coins. Runs last, after galweek.py.
- comebackart.py (Dec 25, 22:27, the user's two pictures: "James grabbed Milo!" with the raccoon, "Grab blocked!" with the guard dog): the come-back pop now matches them. Characters are cut from the pictures into a body and a front (paws, frame, shield) layer (assets/away_*.webp), so they rise behind the player's own photo and then grip it. One button; links only on the plain coins pop. Runs last, after comeback.py.
- awayshield.py (Dec 25, 22:44, user: "Grab blocked needs a shield too"): a big shield stamps onto the photo on "Grab blocked!", with a blue "Guard Dog used" pill where the grab panel has its countdown (a blocked grab uses up that photo's shield). Runs last, after comebackart.py.
- comebackhero.py (Dec 25, 22:59, the user's picture "Milo is safe!"): the come-back pop tells the story first: guard dog (sky blue) or raccoon (lilac) panel under the ribbon, then "Photo Bank / +5 coins" (or "11 new votes"), then one outlined photo list. Also TEST ONLY Settings > "Test: guard dog blocks a grab". Runs last, after awayshield.py.
- askphoto.py (Dec 25, 23:02, user: "When I started to vote for free. I still need to prompt for to upload a photo"): after five free votes and sign-up the "Add your photo" pop opens straight away (replaces the welcome toast); guests get it after five more votes. Asked once more later, then never again; another pop that asks for a photo counts. Runs last, after comebackhero.py.
- photogate.py (Dec 25, 23:17, user: "We need to get the user to upload a phot before they see this screen"): after the five free votes, signing up or "Keep voting without signing up" goes to "Add your photo" on the welcome screen; the main Vote screen shows once a photo is in (or the X is tapped, then asked again after 5 votes; a reload asks straight away). Runs last, after askphoto.py.
- signart.py (Dec 25, 23:30, the user's picture "You earned 75 coins!"): the sign-up card after the five free votes: pets and coin stack behind the ribbon, "5 votes complete!", "Sign up for free to keep your coins.", "Keep voting as a guest". The number is the real balance (5 x 5 coins + 50 gift). Runs last, after photogate.py.
- `missionfree.py`: Paris, already in the Free Roll: mission 2 is Pairs instead of a finished Free Roll. Runs after signart.py.
- `slotall.py`: every game and mission lands on the reels on the last vote; the card pack lands halfway through its mission; "Next mission!" pops for New photo and Get to 70. Runs last, after missionfree.py.
- `newphoto.py`: the "New photo" mission opens one pop (camera tile, +50 when you add it, +5 every vote it gets) instead of two. Runs after slotall.py.
- `nobox.py`: anything that lands on the reels opens with no cream box: ribbon, glowing tile, white words, button on the dimmed Vote screen. Runs last, after newphoto.py.
- `milopay.py`: "Get Milo to 70" shows points to go and its two coin rewards; "New photo" gets the "Keep voting" link and the same text sizes as the other reel pops. Runs last, after nobox.py.
- `taptile.py`: the glowing reel tile is the whole pop. It waits for a tap ("Tap to play") and goes straight there, with "Keep voting" under it. Runs last, after milopay.py.
- `duelcards.py`: Poison and Reverse cards, won in packs and used in coin Photo Duels (never cash); a Settings test button. Runs after taptile.py.
- `grablv1.py`: a first grab in level 1 instead of the Free Roll; Lake Como unlocks Judge Duel, The Alps pays 500 coins; new players start 0-0 with rivals. Runs last, after duelcards.py.
- `duellive.py`: the live coin duel and its result from Larry's pictures: flying Poison bottle, "You're 3 behind!", "Send it back", sounds. Runs after grablv1.py.
- `bigcards.py`: Cards page with bigger cards, no names, no coins per row. Runs after duellive.py.
- `weaponicon.py`: weapons move from the Cards page to an icon on the Vote screen. Runs last, after bigcards.py.
- `mycards.py`: the "My Duel Cards" pop from Larry's picture and his gold-framed card art everywhere. Runs last, after weaponicon.py.
- `cardanim.py`: the Poison bottle tumbles, shatters and drips; the Reverse card leaps up and its arrows spin the bottle back. Runs last, after mycards.py.
- `twospot.py` (after cardanim.py): the 2x badge sits between the reels and the Duel Cards icon, so both show.
- `jarfull.py` (after twospot.py): a full Photo Bank jar is packed with coins and moves, with Collect under it.
- `mystery.py` (after jarfull.py): Cards page and mystery/gold card pops from four pictures, new puppies 7 to 9, one pack picture. Art in assets/cards.
- `emptycards.py` (after mystery.py): Duel Cards you have none of are faded without nested filters (blank on iPhone), 2x badge says "12 left". Rule: never put a CSS filter inside another filter.
- `twochip.py` (after emptycards.py): 2x is a gold Win chip with a small "2x · 12 left" tag, no badge beside the reels.
- `missionsync.py` (after twochip.py): one mission count for the Vote card, Missions page, Cards page and reels; duels no longer reset or lower it; a pack mark on the bar.
- `packbar.py` (after missionsync.py): the pack mission shows as two full bars, "Vote 10 times" (pack) then "Vote 10 more times" (next step). Rule: a reward lands when a bar fills.
- `grabwon.py` (after packbar.py): a won grab gets its own photo reveal; the coin jar always shows and only pays out when full.
- `duelsfirst.py` (after grabwon.py): Quick Duels above Jackpot Duels on the Games page.
- `pickrival.py` (after duelsfirst.py): the Grab page from a picture, art in assets/raccoon_peek.webp; own photos per rival; vote coins no longer fly over the Grab page.
- `bankpanel.py` (after pickrival.py): the Photo Bank panel from a picture; photos outside the seven themes now earn too.
- `cardslink.py` (after bankpanel.py): Duel Cards tile on the Cards page, no flash on the Photo Bank line, sizes follow the real menu position. Test at 430x820 with 35px bottom padding: that is Larry's phone.
- `allduels.py` (after cardslink.py): Poison and Reverse in cash Photo Duels and Judge Duels, one duel engine (openGemBattle with opt.cash / opt.jd). BEFORE LIVE: cards come from random packs and can decide cash results, needs a legal view.
- `cardscene.py` (after allduels.py): the Cards page from a picture, scenery of the next pack's place, plain silhouettes in assets/cards/sq_.
- `packopen.py` (after cardscene.py): pack opening from Larry's GIF, art in assets/cards/pack_*.webp; sounds for packs and slot reveals (window.__wReel: rise, shine, rip, fly, land, pop, rustle).
- `burncards.py` (after packopen.py): Duel Cards cost 250 coins (PRICE), none in packs, one free Poison, matched cards in cash duels (e.hand), every coin-sale path removed.
- `accmeter.py` (after burncards.py): voting accuracy meter (LOW 45, STOP 30, last 20 votes), new vote title, mission count.
- `revonly.py` (after accmeter.py): Reverse only shows in a duel when you are poisoned.
- `twoperlevel.py` (after revonly.py): photos can be improved twice per level up to Elite (90); later edits are half strength.
- `lostimprove.py` (after twoperlevel.py): losing a Photo Duel offers Improve, then a rematch.

- glowbig.py (Dec 27, 15:13-15:14, user's glow-up picture + "How did noosa get a shield. I missed that" + "Just say improve"): big before/after glow-up with rosette in the level's colour for every improvement; crossing 80 stamps the paw shield on the photo and adds "No one can grab <photo>"; the repeat "is Diamond!" pop after it is gone; free "Use improved photo" is blue; Photo Bank button always says Improve; tapping a shield in Photo Bank explains it. Runs last, after lostimprove.py.

- cardgames.py (Dec 27, 16:38-16:41, "Yes add them where ever it makes sense"): Poison and Reverse in Pairs Duel (2 of 12 turns; bar under the board; cash settles both sides at the reveal) and Jackpot Duels (3 votes, on the shared duel screen; stars and trophy follow the final winner). Not in Knockout, Showdown, Championships or Free Roll (many players, one prize pool). BEFORE LIVE: same legal check as allduels.py. Runs last, after glowbig.py.

- cardfriend.py (Dec 27, 17:10, "Obviously all coins game version of these should get it too"): Friend Challenge plays on the shared duel screen with Poison and Reverse, coins and cash; coin wins there say "Added to your coins". Photo, Judge and Pairs coin duels already had the cards. Runs last, after cardgames.py.

- stakes100.py (Dec 27, 17:23, "Ok"): coin Pairs Duel is 100 to win 200 (was 25/50); coin Friend Challenge is 100 or 250 (25 and 50 removed), its reel tile says WIN 200 COINS. Runs last, after cardfriend.py.

- rollwide.py (Dec 28, 00:07-00:17, two user pictures; "The tile replaces nature in the relevant day"): new Daily Free Roll page with one wide picture for the day (home-assets/roll/), camera and "Add your <theme> photo" on it, no vote bar. RULE CHANGE from his picture: "No minimum votes", an entered photo is in straight away (window.__frN = 0; was 20 on day one, then 50). Button kept blue (free). Runs last, after stakes100.py.

- fairvote.py (Dec 28, 10:12, "If you get it wrong, we shouldn't be rewarding you"; "Yeah, that's fine" to the 50/60 numbers): wrong picks pay nothing anywhere (the Photo Bank used to drop coins in on any vote, now only on a right pick while coins are on; it still fills with time). Accuracy meter pauses coins below 50% (was 30) and shows at 60% or lower (was 45). Crowd splits of 54/46 or closer don't move the meter. Runs last, after rollwide.py.

- notick.py (Dec 28, 10:49, "You don’t need a green tick"): the accuracy button on Vote has no tick while coins are on; the pause sign stays when they are paused. Runs last, after fairvote.py.

- winright.py (Dec 28, 10:58, "the specific win sound and the coins should be reserved for a right vote"): no coin on the reels, no win sound and no coins of any kind on a wrong pick. The last vote of a mission (and of the card pack) has to be a right one; a wrong pick waits. Runs last, after notick.py.

- pricier.py (Dec 28, 10:59): improving costs 50 under 70 (25 on a new photo), 1,500 and 2,500 to Diamond, 6,000 and 10,000 to Elite, about 20,000 from 70 to 90. Runs last, after winright.py.

- potion.py (Dec 28, 11:09, "Happy with potion"): win a Duel Card at 85% accuracy (17 of the last 20), Poison and Reverse turn about, 20 new votes between wins, none while holding 2 of that card; shown in the panel under the dial only. Cash duels give both players one Poison and one Reverse; own cards are for coin duels. Checks still needed before live: legal view on Poison in cash duels. Runs last, after pricier.py.

- bestof.py (Dec 28, 11:16-11:42, "Let’s just call it best of category", "you choose your category"): Jackpot Duels are now Best of Category. One jackpot shared by all seven categories, a tile picker, $1 entries, one star per win, most stars takes 30% and stars share 70%. The photo to beat scores 80 or more. Never pay in settle() before S.jpNews is set: painting the wallet calls lgS() again. Runs last, after potion.py.

- cardbar.py (Dec 28, 12:02, "The duel cards should only show cards you have earned"): My Duel Cards has no prices and no empty cards, and shows the potion bar. Buying is only on the duel screens. Runs last, after bestof.py.

- topten.py (Dec 28, 12:03, "1. Yes"): Best of Category pays the 10 players with the most stars. 1st takes 30%, 2nd to 10th split 70% by stars. Runs last, after cardbar.py.

- cardmeter.py (Dec 28, 12:14, "I like 85 perc and the voting stats"): My Duel Cards shows the accuracy dial, "Reach 85% to win a ..." and "Get 17 of your last 20 right" in place of the purple bar. The accuracy pop uses the same words. Runs last, after topten.py.

- onejack.py (Dec 28, 12:17, "The start page has all the jackpot duels. Needs fixing"): one Best of Category card on the start page in place of seven, opening the current photo step. The $2 and prize-per-category wording is gone. Runs last, after cardmeter.py.

- grabsound.py (Dec 28, 12:20, "No sound in raids", "I like the balance on navy background like the pre reg"): sounds for every step of a grab and for the While you were away pop (window.__snd), never the voting win sound. The cash and coins bar is white on navy #1E3A6E everywhere. Runs last, after onejack.py.

- duelsound.py (Dec 28, 12:29, "All the duels need sound"): start, every vote or point, drum roll, win, loss and draw sounds in Photo, Judge, Pairs, Friend and Best of Category duels and the two championships; coin pings on the winnings pop. Never the voting win sound. Runs last, after grabsound.py.

- nobigwords.py (Dec 28, 13:51, "All I wanted you to do was remove the wording, just add it back now as it was"): the start page Best of Category card is the onejack.py one again, without "One big jackpot". crownfun.py (moving photos, crown) was undone and removed: do not redesign this card.

- improveone.py (Dec 28, 13:38, "pop up improve click takes you to old improve screen with smaller photo"): one Improve screen everywhere. The in-app one (#studio) now hides the top bar and menu and uses the same card and big photo as the new-photo step. Runs last, after nobigwords.py.
- startpick.py (Dec 28, 13:55, user picture): start page top is "Pick a category" (six tiles, tap selects, "Vote for free" starts there) and the Best of Category card with a green "Add my photo". Free Roll hero removed from this page, Log in moved to the bottom links. Food, Festive and Love got their own opening vote. Tile art: `home-assets/start/`. Run last, after improveone.py. Corrected at 17:22 ("please keep whatever was there"): the header, Log in, headline and Free Roll above the tiles are back exactly as before; Scenery takes the tile of the day's Free Roll theme.
- earlymeter.py (Dec 29, 10:12, "My accuracy was very bad from start but the meter did not appear"): the accuracy meter shows after 5 counted votes at 60% or lower (was 20). Coins still pause only after 20 votes; the pop says how many are left. Run last, after startpick.py.
- noclose.py (Dec 29, 10:23, "Remove very close matches rule"): every vote moves the accuracy meter and judge rank, however close the crowd split; the "Very close calls don't count" line is gone. Run last, after earlymeter.py.
- stop40.py (Dec 29, 10:26, "Drop that to 40 perc"): coins pause below 40% accuracy (was 50), 8 of the last 20. The meter still shows at 60% or lower. Run last, after noclose.py.
- x2right.py (Dec 29, 10:32 and 10:33): a full jar gives 2x coins on the next 20 votes, no carry over; every vote uses one up and only right ones pay double. Run last, after stop40.py.
- nostreak.py (Dec 29, 10:33, "don't like 15 streak. Remove that"): the +15 "1-day streak" burst after the 3rd vote is gone, and the "Need more coins?" pop no longer promises it. Run last, after x2right.py.
- User decision (Dec 29, 10:54): the accuracy pause only stops voting coins. Missions always pay their coin prize, also while paused (missionright.py, which held them back, was removed).
- freshcount.py (Dec 29, 11:05, "I selected 20 wrong ones in a row and accuracy did not show again"): inside the Claude app "Start again" resets without reloading, and the accuracy counter kept the old player's vote total, so new votes didn't count until they passed it. It now starts over; same for special reel wins, the wait between pops and card packs. Any new module-level counter copied from S must handle S going back to 0. Run last, after nostreak.py.
- stopat40.py (Dec 29, 11:35, "At 40 perc you should not earn coins"): voting coins pause at 40% or lower (was: below 40), from the 5th counted vote when the meter first shows (was: after 20). A right pick that lifts the player above 40% pays at once; missions still pay. Run last, after freshcount.py.
- rightlook.py (Dec 29, 12:15, "My accuracy score was going up as I was getting more wrong"): the score was right, but a right pick while coins are paused had losing reels and a grey label. The reels now land on three green ticks with a green "Right pick!" (still no coins). Run last, after stopat40.py.
- tentwenty.py (Dec 29, 12:29, user rule "1-3 - 10, 4 upwards 20"): right picks 1 to 3 in a row pay 10 coins, from the 4th in a row 20; a wrong pick starts again; 2x doubles it. The 35/55 steps, the hidden +5 every third vote and the +1/+2 for high accuracy are gone. Label: "4 in a row! +20". Run last, after rightlook.py.
- widephoto.py (Dec 29, 12:31, "I want this first screen to have the photo as wide as second"): the Improve photo fills the card's width (382px on a 430 phone, same as the glow-up screen) at the same height as before, for every photo shape; cropped at 50% 42% like the glow-up. Run last, after tentwenty.py.
- mygames.py (Dec 29, 12:39, "Yes" to the picture): the icon right of the reels is the Photo Duel picture and opens My games, with a red number for challenges waiting plus results ready. My games (one page, from Vote and from Games) lists Challenges waiting, Playing now and My Duel Cards; a card opens the Duel Cards pop. The number on the Games page button counts the same things. Challenges load without opening Games first. Run last, after widephoto.py.
- pairsclear.py (Dec 29, 12:45, screenshot, "The duel getting covered"): in Pairs Duel the Poison "−2" hangs under the rival's face, card rows no longer cover each other, and the voting card's gold edge no longer shows under the top bar. Run last, after mygames.py.
- onegame.py (Dec 29, 13:12, "We opened duel from new icon and we had pairs open"): while a Pairs board is played the bottom menu is hidden (it used to switch tabs behind the board) and another duel's "Your result is in!" waits; the menu comes back with the result. The My games icon is two photos and VS with no game name (`home-assets/icons/mygames.webp`). Run last, after pairsclear.py.
- duelopen.py (Dec 29, 14:39, "With duel I was locked out form entering while voting"): a cash Photo, Judge or Best of Category duel can be opened while it is being voted on, from My games ("Go to duel"), "You're in!" or its card on Vote. Poison and Reverse work there. The score, cards used and any Poison on its way are kept on the entry (`e.d`), so leaving and coming back carries on. Money and stars settle when the last vote is seen. The red number also counts a live duel not opened yet. Run last, after onegame.py.
- poisonshow.py (Dec 29, 15:05, screenshot, "I did not see his points reduce. Then he reversed it on me but it was too quick"): in Pairs Duel, Poison and Reverse play on their own stage over the board: both players with a turn count, a slow bottle, the count dropping one turn at a time, a Reverse shown in steps, and "Keep playing" to go on. 8 seconds to send Poison back (was 5.6). The rival's turns show under their name on the score bar. Run last, after duelopen.py.
- pairslive.py (Dec 29, 15:17, "Agreed"): in Pairs Duel the rival's pairs climb after each of your turns instead of "?", with "David found a pair!". Simulated: the run's final pairs and turns are unchanged, only spread over the turns; Poison stops it at turn 10. When you are behind, the Poison bar says "David is 2 ahead!". A cash game with no match yet keeps "?". Run last, after poisonshow.py.
- poisondim.py (Dec 29, 20:33, "Maybe just dim the background 25 perc"): in Photo, Judge and Best of Category duels the background dims 25% while Poison is in the air; the bottle, card panel and buttons stay bright and the light returns just after the splash. Uses an overlay with a box-shadow, so nothing scrolls. Run last, after pairslive.py.
- pairsdim.py (Dec 29, 20:46, "Use it for other duels too"): in Pairs Duel, Poison and Reverse play over the board like the other duels: the board dims 25%, the bottle flies between the faces on the score bar and the board, the card panel sits at the bottom, and the turns count down on the score bar and in the panel. Replaces the full stage from poisonshow.py; same rules, 8 seconds to answer, "Keep playing" to go on. Run last, after poisondim.py.
- slowback.py (Dec 29, 21:01, "Ok"): in Photo, Judge and Best of Category duels the bottle's flight back after a Reverse takes 1.25 seconds (was 0.56), matching Pairs. Run last, after pairsdim.py.
- landmid.py (Dec 29, 21:15, "The poison does not land on middle of the other photo"): in Photo, Judge and Best of Category duels the bottle's skull lands on the exact middle of the photo (measured from the photo), and the splash, splat and -3 share that centre. Run last, after slowback.py.
- mystars.py (Dec 30, 08:33, "It's not clear how many stars I have when I challenge"): on the Best of Category challenge screen your photo shows your stars in the same badge as the rival's, the panel heading says where you stand for the top 10, and "How to play" explains stars, midnight and the 30% for 1st. Run last, after landmid.py.
- goldstars.py (Dec 30, 08:44, "Let's highlight them a bit more"): on the Best of Category challenge screen both star counts are large glossy gold badges on the photo corners, and "You have 3 stars · 5 more for the top 10" sits in a gold strip. Run last, after mystars.py.
- howstars.py (Dec 30, 08:50 "the text doesn't make sense", 09:17 "Good"): Best of Category's "How to play" is four plain numbered steps, the gold strip counts wins ("5 more wins for the top 10"), and the rival's badge shows their stars across all categories, from the same leaderboard as the top 10. Run last, after goldstars.py.
- `loginhome.py` (after howstars.py, last): Log in opens over the start page; closing the box returns to it; logging in or creating an account lands on the full Vote screen.
- `loginsso.py` (Dec 30, 09:58 "Ok" to the picture; after loginhome.py, last): the start page's Log in and Create account boxes offer Apple, Google or email, like the main sign-up; the old username form is gone from the start page. Simulated.
- `guardfit.py` (Dec 30, 10:04, screenshot; after loginsso.py, last): Guard rows show a blue "Vote" and "Need 1,425 more" when you can't afford to improve (the long button squashed the name); gold Yofi coin on every "Vote to earn" button; Grab/Guard background fades out.
- `bankgold.py` (Dec 30, 10:14, two screenshots; after guardfit.py, last): gold Improve in the Photo Bank page, no gold square above the jar. Same day `split.py`: all styles and the start page's own scripts load before app2.js, so the start page is finished while the big script downloads.
- `jarnudge.py` (Dec 30, 10:06 idea, in his 10:29 picture; after bankgold.py): for 5 votes after Collect the Photo Bank card says "Milo can be Diamond / 10 -> 15 coins per vote" with a gold Improve, only if the player can afford it.
- `doublecoins.py` (Dec 30, 10:29, his finished picture; art in doublecoins-art/): "Double Coins!" pop-up after Collect replaces "2x coins is on!".
- `improvepop.py` (Dec 30, 10:34): Improve without enough coins opens "Keep voting!" straight away (Photo Bank, Guard, Gallery).
- `duelicon.py` (Dec 30, 10:37 "Use bottom one"; last): the My games icon on Vote is the DUEL icon.
- `improveall.py` (Dec 30, 10:42; after duelicon.py): every Improve button always says Improve, and without enough coins it always opens the coins pop-up (the "Vote to earn 1,425 more" relabelling is off).
- `coinstogo.py` (Dec 30, 10:43, his finished picture; art in togo-art/; last): "1,140 coins to go!" replaces the "Keep voting!" pop-up wherever coins are short.
- `improvelock.py` (Dec 30, 10:53; after coinstogo.py, last): in the Photo Bank, Guard and Gallery, Improve is grey and can't be tapped until there are enough coins, and shows how many more are needed. The coins pop-up stays on result screens and the Improve screen.
- `improveask.py` (Dec 30, 10:55; after improvelock.py, last): nothing suggests Improve unless the player can afford it (welcome-back jar pop, "You've got X coins" pop, Photo Grab result, banner).
- `nopic.py` (Dec 30, 11:24; after improveask.py): no "Add your profile photo" step before challenging a friend; it can still be added from the profile.
- `nosharp.py` (Dec 30, 11:25; last): the black "sharp eye" banner while voting is gone (both messages); the 20 coins for 8 of 10 right are still paid.
- `spaceout.py` (Dec 30, 11:28; after nosharp.py, last): rewards no longer pile up after a place is finished. The next mission starts at 0, and there are at least 5 votes between a pop-up and the Free Roll tile or a card pack.
- `allmissions.py` (Dec 30, 11:41 and 11:59 "Rule at least 10 votes"; after spaceout.py, last): Photo Duel and Free Roll are missions in Santorini, with a small Skip; at least 10 votes between a duel, a card pack, a duel result, the Free Roll and a new photo; nothing of these opens by itself while voting.
- `daygift.py` (Dec 30, 12:55 "Ok fix one", 13:01 "Ok" to the pictures; after allmissions.py, last): the first visit of each new day adds a Daily gift to "While you were away", 250 coins a day since the last visit, up to 750; also for players with no photo. A blue panel shows how close the next game is. The pop now pays the Photo Bank instead of emptying it unpaid, and starts the next 3 hours and 2x.
- `grabalert.py` (Dec 30, 13:07 "Let’s build notifications of raids"; after daygift.py, last): grab alerts. A small ask bar over the mission card 3 votes after the first grab (and once more after a rival first grabs one), a "Grab alerts" switch on Guard, and three alerts (grabbed, Guard Dog saved it, home) on a pretend lock screen: profile > Settings > "Test: grab alerts on a lock screen". Real phone alerts need the real app; launch rules are in the script.
- `duelalert.py` (Dec 30, 13:13 "Great"; after grabalert.py, last): a duel result alert ("Did Milo win?") that opens the reveal and never says who won, an ask bar after the first cash duel, and one "Alerts" switch on Guard for grabs and duel results. Test: profile > Settings > "Test: duel result alert".
- `firstpair.py` (Dec 30, 13:38 "2", same-category pairs; after duelalert.py, last): the first pair each time a returning player opened the app was drawn before the same-category rule loaded, so it was mixed and was judged on another pair. It is drawn again once the rule is in place.
- `pairrotate.py` (Dec 30, 14:35 "We cannot ever show the same pair we need to rotate the pairs and count the number of correct votes per showing"; after firstpair.py, last): the feed never deals a pair twice while an unseen one is left (kept between visits), every pair has its own count and one fixed winner, and 23 pictures already in the app join the feed until real photos arrive (133 pairs, was 14). Test: profile > Settings > "Test: pair counts". Judge Duel and the championships still deal their own pairs.
- `daily10.py` (Dec 30, 15:11 "Let’s build those", his finished start screen; art in daily10-art/; after pairrotate.py, last): the Daily 10, one free game a day with the same 10 pairs for everyone, score at 8 AM the next day, 10 coins a right pick, a score to share. It takes the mission card’s place on Vote. 3 in 10 pairs are kept for it. Crowd and player numbers are simulated. Test: profile > Settings > "Test: Daily 10, next morning".
- `dayscore.py` (Dec 30, 15:29, his finished picture; after daily10.py, last): the Daily 10 score screen: big 7/10 that counts up, a line by score, closest call with both percentages, coins earned. Uses the app’s star coins, not the paw coins in the picture.
- `daily5.py` (Dec 30, 16:08, **parked, not applied**): the four-photo Daily 5 (15 seconds, 100/60/30/0 points, "Top 8% today", final rank at 8 AM). Built and played through, then held because Larry suggested a hosted quiz show instead. To fix if it comes back: "You beat 16% today" runs past the card.
- `dailyquiz.py` (Dec 30, 16:19, Larry’s idea and OK; art in quiz-art/; after dayscore.py, last; skip daily5.py): the Daily Quiz replaces the Daily 10. A golden retriever host, 10 photos, A B C, 6 seconds each, what the crowd chose, runs ("3 in a row"), "Top 9% today" with a chart, 10 coins a right answer, final rank at 8 AM. Fact questions have one right answer; crowd questions follow the most popular one. 30 questions = 3 days. Check every new fact by hand. Crowd numbers are simulated.
- `quizdemo.py` (Dec 30, 16:40): makes the separate "Yofi - Daily Quiz demo" link, which opens straight on the quiz and deals the next 10 questions on every open. Not part of preview.html.
- `dailyquiz.py`, updated Dec 30, 16:43: 4 seconds to answer (was 6), the host speaks (`quizvoice.py` records quiz-art/voice/*.mp3; run it again when a question changes), and after the reveal the photo turns into a bar chart of what the crowd chose. preview.html was rebuilt from the version before the quiz with the new script.
- `photoquiz.py` (Dec 30, 17:40, Larry's finished six-screen picture; after dailyquiz.py, last): your photo in the Daily Quiz: Your turn, Pick a question, Pick the right answer, It's in, You're in the show (+200 coins), You stumped them. Claude writes the questions and answers from the photo and turns away photos of children: the artifact must declare `sample: {images: true}` (preview and demo both do). Host art cut from his picture (quiz-art/hostphoto.webp). The review and the answers are simulated. Test: Settings > "Test: my photo in the quiz".
- `shieldcoin.py` (Dec 30, 18:07 to 18:18, Larry: "take the coins it's more incentive to shield", "no 3 day rule", "shield should also be put in Missions"; after photoquiz.py, last): a grab takes half your coins (at most 2,000, once a day), the 1,000 coin buy-back is gone, and every screen says why to improve: Improve ("Protect Milo at 80"), Gallery ("22 points to a shield"), the raccoon icon (red or blue shield), Guard, the grab pop ("Protect Milo") and the "Win a shield" mission. Shows from level 2. Test: Settings > "Test: a rival grabs your photo".
- `shieldprice.py` (Dec 30, 18:38, Larry: "That’s good"; after shieldcoin.py, last): improvements from 70 to 79 cost 500 coins each (were 1,500 and 2,500), so a new photo at 58 reaches its shield for 1,100 coins (was 4,100). 80 and up unchanged.
- `grabcoins.py` (Dec 30, 18:41, Larry: "Ok"; after shieldprice.py, last): winning a grab also takes 100 to 300 of the rival’s coins (by the photo’s score, 3 grabs a day). Shown in the list, before the grab, on the win pop and in History. Rivals’ coins are simulated.
- `whyimprove.py` (Dec 30, 18:48, Larry: "Why am I improving"; after grabcoins.py, last): the shield panel on Improve and "N points to a shield" in the Gallery show at every level, not only from level 2. Rebuild the quiz demo with quizdemo.py after every change to preview.html: he opened an old copy there.
- `grabclear.py` (Dec 30, 18:51, Larry: "Not clear what is going on"; after whyimprove.py, last): grabbing explains itself. "Win their photo and coins" on the first screen, "Beat its score and it’s yours" above their photos, both scores on the photos before you grab (theirs is ?), "Can Milo beat it?", then "Is theirs below 74?" and "Yes! 74 beats 66".
- `grabdemo.py` (Dec 30, 18:51): makes the separate "Yofi - Photo Grab demo" link, which opens straight on Grab and starts fresh every time. Not part of preview.html. Rebuild it, like quizdemo.py, after every change to preview.html.
- `popsee.py` (Dec 30, 19:04, Larry: "the not enough coins pop did not come up as I clicked improve"; after grabclear.py, last): improveone.py hid everything beside the panes while Improve was open, so pop-ups opened but could not be seen. Only the bars hide now. Test pop-ups with elementFromPoint or a screenshot, not by their text.
- `quizday2.py` (Dec 30, 19:07, Larry: "When will I see the daily quiz"; after popsee.py, last): day 1 the quiz shows after the first mission (20 votes); from the next day it always shows from 8 AM, even with that mission unfinished. The daily "Add a photo" page waits until the quiz is played or 10 votes are in. "Improve again" stays on one line.
- `nextday.py` (Dec 30, 19:07): makes the separate "Yofi - Next day demo" link: a brand new player signs up, then "Day 1 Next ›" (top left) moves the app's clock to 8:05 the next morning. Not part of preview.html. Rebuild it with the other demos.
- `poisonmid.py` (Dec 30, 19:27 and 19:35, Larry: "center of the card you throw it into"; after quizday2.py, last): in Photo, Judge and Best of Category duels the bottle flies to the middle of the card it is aimed at and waits there (it hung between the two cards); splat and -3 share that centre.
- `quizfirst.py` (Dec 30, 19:28, Larry: "add it to first mission of the day"; after poisonmid.py): the Daily Quiz is the first mission every day, day 1 included; the tab says "First mission".
- `nextstart.py` (Dec 30, 19:30, Larry: "I need that link on the starting page"; after quizfirst.py, last): **TEST ONLY, leave it out of a push to live.** "Test: next day" on the start page opens the next morning as a ready-made player; the old save comes back once the page is closed. nextday.py now builds on it.
- `dayroad.py` (Dec 30, 19:28 to 20:06, Larry: daily quiz, free roll, raid, duel, pairs; "never 2 duels in a row", "10 votes in between each reveal", "the mission starts with 10"; after nextstart.py, last): **the daily missions**, replacing the four missions per city. 10 votes, "Tap to reveal", play, 10 votes, and so on: Daily Quiz, Daily Free Roll (any photo counts; pays a Poison and a Reverse), Photo Duel, Shield, Photo Grab, Pairs, Judge Duel, Day complete (500 coins and a card pack; the next city opens at 8 AM). A first day has the first four. Skipped ones come back at the end. State in S.mr.dy; test hooks in window.__mrTest. In live: skip nextstart.py, keep this one.
- `dayresult.py` (Dec 30, 20:30, Larry: "daily mission 1/7 etc", "day complete should show you your photo voting results for the day and earning"; after dayroad.py, last): the tab says "Daily mission 1/7"; Day complete shows the best photo's votes and share, your own picks, and the day's coins by source with a total. Tapping the bar afterwards opens it again. Photo votes and shares are simulated.
- `graborder.py` (Dec 30, 20:41, Larry: "Move photo grab before first duel"; after dayresult.py, last): the day is Quiz, Free Roll, Photo Grab, Photo Duel, Shield, Pairs, Judge Duel. The first day has the first five. The shield mission always shows its prize at once.
- `parissame.py` (Dec 30, 20:55, Larry: "I would make Paris the same as Santorini"; after graborder.py, last): the first day has the same seven missions as every other day.
- `journey.py` (Dec 30, 21:00 to 21:02, Larry, screenshot: "We need the journey here and for all", "and be highlighted on the map"; after parissame.py): the Missions page is a road through the city, seven stops and the card pack glowing at the end; under it all twelve cities. dayroad.py's list is gone.
- `cardsend.py` (Dec 30, 21:01, Larry: "Pack cards should come at end"; after journey.py, last): Poison, Reverse and the card pack are paid at Day complete with the 500 coins; the Free Roll's photo pays 50 coins.
- `dailyrival.py` (Dec 30, 21:06, Larry: "You also need to be challenged every day and raided every day"; after cardsend.py): exactly one raid a day on the first open after 8 AM (a shield blocks it), and the Photo Duel mission is a challenge from that rival ("You're challenged! Beat Sophie!"). With your only photo grabbed, duel and grab missions ask for another photo.
- `nomystery.py` (Dec 30, 21:13 and 21:16, Larry: "What all these question marks", "Every stop needs an icon"; after dailyrival.py, last): every stop on the journey shows its icon and name; the Vote bar says "Next: Daily Quiz"; no "?" tiles anywhere.
- `duelday.py` (after `nomystery.py`): eight daily missions (Pairs Duel added after the solo Pairs warm-up); Judge Duel for coins is 100 to win 200, like the other two. **Coins first, then cash:** every duel opens on Coins unless the tapped button says cash; a coin duel won pays its coins and then shows "Play for cash"; a lost one never does. After Day complete the Vote bar shows the jackpot offer ("Play · $1") once a day, with Skip.
- `losscash.py` (Dec 30, 21:41, Larry; after `duelday.py`): "Play for cash" and "Back to voting" on every coin duel result, won or lost. Replaces duelday's no-offer-after-a-loss, and Improve/Rematch after a lost coin Photo Duel.
- `quizcard.py` (Dec 30, 21:40, Larry; last): Daily Quiz icon in the duel style (`art/quiz-tile.jpg`, drawn by `art/quiz-tile.py`); Day complete pays the card pack and 500 coins only, Poison and Reverse are earned by voting (`potion.py`).
- `quiznodog.py` (Dec 30, 21:46, Larry; last): the Daily Quiz icon is a photo, a gold stopwatch and two star paddles, no dog.
- `jarname.py` (Dec 30; last): with coins in the Photo Bank, the name is the photo that earned them, the same one as the picture.
- `heartfirst.py` (Dec 30, 22:32, Larry): while votes are needed the Vote bar leads with the heart; the mission's icon sits at the end of the progress bar.
- `missioncheck.py` (Dec 30, 22:33, Larry: "Check all missions"; last): quiz buttons blue (free), solo Pairs called Pairs, "All 8 done!" on the last votes, Photo Bank text clear of the picture on 360px phones.
- `rollicon.py` (Dec 30, 22:42, Larry; last): the Daily Free Roll mission shows its trophy tile everywhere, not a pet photo; the pop says "Today: Pets", "Winners at 8 PM".
- `newguard.py` (Dec 30, 22:43 and 22:52, Larry; last): one German shepherd guard dog everywhere (reels, Guard tab, prize pop, "is safe!" pop, "Shield won!"), a Shield mission tile in the duel style. Art: `art/guard-*`, `art/shield-tile.*`.
- `globe.py` (Dec 30, 23:10, Larry's design picture; last): "Your journey" under the missions road is a live globe (pins, route, plane = missions done today), a strip of three cities, "& 9 more" for all twelve. Art: `art/globe.webp`, made from `art/journey-design.png` by `art/globe-make.py`.
- `globemoment.py` (Dec 30, 23:19 and 23:21, Larry; last): Missions starts on the globe and zooms into today's city (first open each day; tap skips), a globe button zooms back out, and after the day's card pack the plane flies to the next city. No globe under the road. Test hook `window.__gbWorld('in'|'view'|'end')`.
- `dogbadge.py` (Dec 30, 23:48, Larry; last): the guard dog replaces every blue paw shield, bigger; Improve in My gallery is gold with its price ("Improve 50") and opens the coins pop when short. Replaces improvelock.py's grey "Need 50".
- `shieldbig.py` (Dec 30, 23:52, Larry; last): new shield drawing, big gold rim with the dog smaller inside it, everywhere, and larger badges.
- `larryshield.py` (Dec 30, 23:55, Larry's own picture `art/guard-larry.png`; last): his German shepherd shield everywhere; the same dog holds the photo on "Milo is safe!".
- `rolldesign.py` (Dec 31, 00:02, Larry's picture `art/roll-design.png`): the Daily Free Roll page as he drew it; winners "tonight" or "tomorrow" by the clock.
- `consistent.py` (Dec 31, 00:07, Larry: "Check for consistency of today's changes"; last): one name for the shield, one star coin, rivals' duels open on coins, every photo earns, finishing Santorini opens the tournaments, locks name a mission, times by the clock, the city you are in behind Grab, Guard and History, profile shows city and day.

## nokids.py (Dec 31, 2026): no photos of children
Runs after `consistent.py`. The four feed photos that showed a child, and their wide versions, are replaced: Best friends (dog and cat), Disco star → Sunset smiles (adult couple), Big eyes (puppy), Pine road (same photo, walkers painted out). Pictures and the script that makes them are in `art/feed/`. Never add photos of children to the feed. Decided the same day: no free first improvement for new players.

## rollany.py and gamesfit.py (Dec 31, 2026, 00:30, Larry: "Daily free now can take any photo ... just have button below the photo"; "it just enter your best photo")
Run after `nokids.py`, in this order. **rollany.py:** the Daily Free Roll has no category of the day. Headline "Enter your best photo" with the best photo that has not played yet already in place (dots or a swipe show up to 8 others), one "Add a new photo" button under it, then "Enter free". A new photo goes straight in. Each photo still gets one go. After entering: "Your photo is in!"; every photo already used: "Enter a new photo". Games row, mission pop, How to play and the level 1 mission match. Your week keeps its daily themes. **gamesfit.py:** nothing covered or cut on Games at 360px.

## starroll.py (Dec 31, 2026, 09:28, Larry: "Yea same as jackpot duel")
Runs after `gamesfit.py`. The Daily Free Roll ranks like Best of Category: a photo only faces photos from its own category, every win is 1 star, all categories share one board, most stars at 8 PM win. Today's top photos shows the photos with category and stars; How to play and the winners pop match. Simulated: rivals' stars and the player's count (grows with votes, capped below 3rd). Real build: give every photo the same number of match-ups, or stars measure exposure instead of quality.

## rollnew.py (Dec 31, 2026, 09:38, Larry: "make the free roll use a new photo")
Runs after `starroll.py`. Replaces the "best photo" pick of `rollany.py`: only a photo added in the last 24 hours can enter the Daily Free Roll, so every day needs a new photo. Mission and page say "Add a new photo" and "Choose a photo"; the photo goes straight in. Any category, stars rule unchanged. The mission is done only by entering. A separate "New photo" mission was tried and dropped the same minute: one step does both.

## rollname.py (Dec 31, 2026, 09:49, Larry: "rename it to new photo daily free roll. Only available for new photos")
Runs after `rollnew.py`. The game is now "New Photo Daily Free Roll" everywhere it is named. In a sentence after that, "the Free Roll" is fine. Page note: "Free entry • Only for new photos". Trophy tile pill: NEW PHOTO (`art/frl-tile.svg` → `.jpg`). Two lines on the Games row; smaller label on the missions road so it fits at 360px.

## rolltile.py (Dec 31, 2026, 09:53, Larry: "Remove not today next mission. Remove 4th to 20th. In initial pop only show the tile no ribbon and button text and button")
Runs after `rollname.py`. The New Photo Daily Free Roll mission shows only its tile ("Tap to open"); a tap opens the Free Roll page directly, no ribbon pop. "Not today, next mission" is off the page (Skip stays on the mission bar). Only the top 3 win ($50, $30, $20): the 4th to 20th coins, wording and payout are gone. Upright mission tiles keep their shape on "Tap to open".

## rollvotes.py (Dec 31, 2026, 10:08, Larry: "It is not based on stars")
Runs after `rolltile.py`. The New Photo Daily Free Roll counts votes: most votes at 8 PM win, own category only, one shared board, top 3 share $100. Replaces the star wording of `starroll.py`. Stars belong only to Best of Category.

## rollcoins.py (Dec 31, 2026, 10:28, Larry: "I would still give coins to up to 20th place but not advertise on header")
Runs after `rollvotes.py`. 4th to 20th in the New Photo Daily Free Roll win 50 coins each again. Said in How to play, under Today's top photos and on the winners pop. Never put it on the blue header.

## aicat.py (Dec 31, 2026, 10:31, Larry: "AI should select a category not just default pets")
Runs after `rollcoins.py`. Claude looks at the photo on the "Your photo" pop and picks the category (artifact `sample` permission with images; granted on the Skill preview and the quiz demo). "Checking your photo" while it looks. No answer in 12 seconds or no permission: "Choose a category", never a guess. A category the player picked or came in with is kept. The old colour count that fell back to Pets is gone. Test hook `window.__catAITest`.
Open: two category lists are in use. This pop and Best of Category: Pets, Travel, Nature, Family, Garden, Kitchen, Home. Gallery, start page and Your week: Pets, Travel, Nature, Scenery, Food, Festive, Love.

## oneask.py (Dec 31, 2026, 10:37 and 11:11, Larry: "Thinking of replacing this pop for daily new photo free roll", "Ok")
Runs after `aicat.py`. The "Add your photo / Any photo counts" pop is replaced by the New Photo Daily Free Roll page for signed-in players: every general add button opens it; already in today, the camera roll opens straight away; a button for one category still opens the camera roll. The automatic asks (after sign-up and at 15 votes) are gone: only the mission asks, at 20 votes. With no photo, Photo Duel and Shield wait ("After your photo") and come after the Free Roll at the end of the day. "3 days done!" carries the $5 Championship ticket line. The start page card says "New photo" instead of the day's category.

## everyday.py (Dec 31, 2026, 11:30, Larry: "I would do that 3 days are done after every day")
Runs after `oneask.py`. "1 day done!", "2 days done!" ... shows after every day's photo, not only days 3, 5 and 7. A day with no prize says how many more days to the next prize still reachable this week, else "Come back tomorrow" or "A new week starts on Monday". It also carries "Earns you N coins every vote" and stands in for "is live!" on the photo that fills the day, so a pop never follows a pop. More photos the same day still get "is live!". Prizes unchanged.

## afterreg.py (Dec 31, 2026, 12:05, Larry: "We need the daily free roll pop straight after reg")
Runs after `everyday.py`. The New Photo Daily Free Roll page opens once, straight after registration, for anyone not already in today's Free Roll. Close it and voting starts; the mission asks at its normal time. Add a photo and the Free Roll mission ticks itself. Not shown to people who skip signing up.

## firstphoto.py (Dec 31, 2026, 12:18, Larry: "Ok")
Runs after `afterreg.py`. The Free Roll heading says "Add your first photo" while a player has no photos, "Add a new photo" after that.

## slidefx.py (Dec 31, 2026, 12:20, Larry: "Add some amazing transition slide effects to the app")
Runs after `firstphoto.py`. One script at the end of the page; no game logic changes. Games, missions, the Free Roll page and the day page open as a growing gold-rimmed circle from the tap (0.6 s). Each new voting pair slides in from both sides and the VS pops (0.5 s). Cards on Games and Gallery rise one after another. Pop-up cards drop in. A soft whoosh on screens and tabs when the speaker is on, never on votes. Off on phones set to reduce motion. New full-screen pages: add their id to `BIG`.

## slidesnd.py (Dec 31, 2026, 12:33, Larry: "Yes" to sounds for the slide effects)
Runs after `slidefx.py` and replaces its single whoosh. `open`: whoosh ending in three sparkles (games, missions, Free Roll, day page). `tab` + `deal`: soft whoosh and five quiet ticks (ticks on Games and Gallery only; Vote gets just the whoosh). `vs`: a light tock as the VS lands. `pop`: a soft boop on pop-up cards. Photos slide in silently and every sound sits below the right-vote sound. Made in code, no audio files. Follows the speaker button; the sound engine wakes on the player's tap for iPhones.

## stumpfirst.py, quizclear.py, goldcta.py (Dec 31, 2026, 12:43 to 12:46, Larry)
Run in this order after `slidesnd.py`.
- `stumpfirst.py`: "Can you stump the crowd?" comes right after the quiz coins for everyone (it only showed once 8 AM alerts were on). "Not now" returns to the score with "Tell me at 8 AM". The screen follows his picture: how it works in two short lines above and below the host, wide coin pill.
- `quizclear.py`: finishing the Daily Quiz now clears its mission, and its coins show on "Day complete!" (the two parts wrote the day differently, so it never matched). "Mission done!" waits until the quiz closes.
- `goldcta.py`: every blue main button is gold ("Make all CTA golden"). One rule at the end of the page. Green stays for real money; tabs, switches, close buttons, the top bar and My games are untouched. `data-nogold` keeps a button blue.

## quizfriend.py (Dec 31, 2026, 12:57, Larry: "have a challenge you friend link" on the quiz results)
Runs after `goldcta.py`. "Share my score" is now "Challenge a friend" on the results; it opens the score card with "Send challenge" and "Back to my score". The message has the score, never the answers, and no web address until Yofi has a public link.

## openjourney.py (Dec 31, 2026, 12:48 and 13:06, Larry)
Runs after `quizfriend.py`. Once a day the Vote screen gives way to the globe, which zooms into today's city; the "You" marker drives to today's mission and a gold Continue names it. Returning players: the whole "While you were away" pop first. New players: on day 0, after sign-up, the Free Roll page and "1 day done!"; guests right after choosing to stay a guest. Waits while the camera roll or any pop is open. Also: "1 day done!" no longer turns up the next morning, and starting from the start page's photo button no longer shows "My photo is live!" and "1 day done!" back to back.

## rollstay.py, tileplay.py, blueback.py (Dec 31, 2026, 13:22 to 13:26, Larry)
Run in this order after `openjourney.py`.
- `rollstay.py`: "Choose a photo" opens the phone's photo menu over the Free Roll page, which closes only once a photo is picked. Photo Bank with no photo: "Photos earn you coins".
- `tileplay.py`: the "New mission!" screen after the tile is gone; the tile starts the game. "You're challenged!" before the Photo Duel stays.
- `blueback.py`: gold main buttons only inside the Daily Quiz; everywhere else blue = free, gold = coins, green = cash again. Start page: the pets no longer cover "New photo"; "Top 10 photos share it" fits.

## globefirst.py (Dec 31, 2026, 13:42, Larry: "Why am I still opening on the voting screen from start page")
Runs after `blueback.py`. "Vote for free" on the start page plays the globe, the zoom into Paris and the road with Continue, then the voting starts. It does not repeat after signing up. Drawn in its own layer (`#jwDay0`) because the app is not open yet. Starting with a photo still shows it once the player is in.

## loginglobe.py (Dec 31, 2026, 14:16, Larry: "It should appear on login")
Runs after `globefirst.py`. Every login (or account made from the Log in box) opens on the globe at once, even if it already played that day. Opening the app while still signed in stays once a day.

## grabduel.py (Dec 31, 2026, 14:30, Larry's two pictures: art/grab-design.png)
Runs after `loginglobe.py`. Photo Grab's fight screen: "Can you beat Maya?" with one gold "Reveal score", then "Maya wins!" (crown, glow, "Play again") or "You win!". Replaces the pill, the cream card and "Checking their score". Play again uses one of the 3 daily grabs; with none left it offers Improve or Back to voting. "Change photo" swaps in the next photo. The round arrow goes back to the rival's photos.

## grabwin.py (Dec 31, 2026, 14:55, Larry: "The won celebration is not consistent with everything we have")
Runs after `grabduel.py`. A won grab uses the shared `winPop` ("You win!", trophy, coins counting up, Collect my coins) like every duel, with the won photo and "for 4 hours". `winPop` takes `o.note` for that line and shows the star coin in every game. The loose confetti on the fight screen is gone. Any new game: end a win with `winPop`, never a new pop.

### winshow.py (Dec 31, Larry's "You win!" picture: "Use this and animate", "similar for all wins")
Runs after `grabwin.py`. `winPop` and `waShow` (nightly and tournament prizes) share one animated screen, `winShow`: ribbon, coin stack and counting number on turning rays, photo in a gold frame, one line, one button. The raccoon is for Photo Grab wins only; other games stamp a trophy. Cash shows green notes. Art: `art/grabwin-make.py`. Off with reduced motion.

### noflash.py (Dec 31, Larry: "Changing bets and coins va cash is flashing")
Runs after `winshow.py`, last. Changing the entry or switching Coins and Cash rebuilt the duel pop in up to 10 visible steps. The repeating timers that finish the pop now all run before the phone draws. New timers that mention the duel pop join in by themselves. The cash button also fits a 640px-tall phone.

### dueldesign.py (Dec 31, Larry's two pictures: Photo Duel entry and "You're in!")
Runs after `noflash.py`, last. One card (`.du2`) for the Photo, Judge and Pairs Duel entry, plus the "You're in!" screen. Built in one go, so no timers and no flash. Coins: the rival you pick is the one you play, at once. Cash: the rival is hidden, "Found when you enter", then "Finding your rival…" with the refund promise; if the rival turns up while it is open the photo flips. "Change photo" works until then. The hidden player is "your rival" everywhere (was "your match"). Also: scenery, love and festive photos now draw rivals from a matching category (they drew from any), and the rival's photo always exists.

### duelpolish.py (Dec 31, Larry: "Compare to originality not as good")
Runs after `dueldesign.py`, last. Uses Larry's own ribbon, star coin, notes, shield and "?" (cut from his two pictures by `art/duel-make.py`), sturdier and tighter lettering, his card tilt and spacing, a button with a dark rim and bright top, softer rays. When a picture arrives, cut its artwork and compare side by side at the same size before showing it.

### duelsame.py (Dec 31, Larry: "Check all duels are consistent if this is better")
Runs after `duelpolish.py`, last. Challenge a Friend and the Best of Category entry ("Best of Nature") use the shared `.du2` card. One round coral VS on every duel screen (entry, voting, ten pairs, results). His ribbon on every title in the app through `satin.py`. Same rimmed buttons on entry, result and win screens. Voting photo cards stand clear of the edges. Cash wins use his notes. Fixed: the rival's name on a Poison card broke off into a grey pill. Not done: the WhatsApp invite preview page keeps its older look.

### invitecard.py (Dec 31, 17:15, Larry approved the mock-up)
Runs after `duelsame.py`, last. The friend invite page uses the shared `.du2` card: what the friend sees, 50 free coins, "Send on WhatsApp" (gold for coins, green for cash), "Copy link instead". No scrolling. WhatsApp message wording tidied. The link still needs a public web address.

### gallerysee.py (Dec 31, 17:33, Larry: "I added another photo it not showing")
Runs after `invitecard.py`, last. My gallery shows every photo of the big photo's category as small tiles under it (tap to swap; more than six gives "+N more"). A photo just added becomes the big one. Fixed: `grabduel.py`'s `.gv-ph` style also hit the gallery's big photo and squashed it; it is now limited to `.gv-p` on the Grab screen. Before naming a new class, check that the gallery (`gv-`, `gc-`, `gx-`) does not use it.

### globeafter.py (Dec 31, 18:22 and 18:25, Larry: new players get the globe "only ... after sign up", "after the 5 free votes")
Runs after `gallerysee.py`, last. Order for a new player: start page, 5 free votes, sign up, New Photo Daily Free Roll page, then the globe and road. "Vote for free" no longer plays the globe first (undoes that part of `globefirst.py`). Guests who skip signing up do not get it. Signed-up players: once a day and on every login, as before.

### mustsign.py (Dec 31, 22:45, Larry: "Remove that", the guest skip)
Runs after `globeafter.py`, last. After the 5 free votes everyone signs up: no "Keep voting as a guest" link, no X. Closing a photo page, reloading or a guest saved from before all lead back to sign-up (or to the unused free votes first). The welcome gift is paid once. The Photo Grab and Daily Quiz demos now start with a signed-up player.

### noglimpse.py (Dec 31, 23:54, Larry: "I got a glimpse of voting before the globe after sign up")
Runs after `mustsign.py`, last. While the globe is still to come, a cover in the globe's own cream (`#jwVeil`, in `#shell`, under the pops) hides the vote screen and road: after sign-up, after the Free Roll page, after "1 day done!", on the first open of the day and on login. It goes once the globe is up, or after 4 seconds if nothing comes.

### freezetabs.py (Jan 1, 00:30, Larry: "Freeze the menu panel with scrolling")
Runs after `noglimpse.py`, last. The Gallery / Missions / Cards / History bar sticks under the top bar while the page scrolls, on all four pages. Cards and History needed `overflow: clip` instead of hidden. The bars start within a few pixels of each other.

- `rollopen.py` (after `freezetabs.py`): the Free Roll mission tile always opens the Free Roll page. With a photo already in, it shows "Your photo is in!"; closing it pays the 50 coins and moves to the next mission. The free entry counter idea (300 right votes) was turned down by Larry on Jan 1, 2027.

### duelback.py (Jan 1, 02:08, Larry: "I like challenge after a raid", "That's good")
Runs after `rollopen.py`, last. On the "While you were away" grab pop, the link under Protect is "Duel James": a coin Photo Duel with the rival who took the photo. Only when Photo Duel is open, another photo is at 70+ and there are 100 coins; otherwise the link is as before ("Win Lake back · Free" or "Keep voting"). Win back stays in the Photo Bank, Gallery and Guard. Also: the Poison offer in a duel follows the score as votes come in (it was written once and went out of date). A Photo Grab "race" on votes was turned down the same night: it repeats the duels.

### duelfirst.py (Jan 1, 09:15, Larry: "the duel should be the main button", then "Ok" to the pictures)
Runs after `duelback.py`, last. Right after a grab the main button is "Duel James" with "Win Lake back · Free" under it (no Protect while the rival still has the photo). No duel possible: "Win Lake back" (blue) with "Keep voting"; neither: "Keep voting". When the photo comes home, "Lake is back!" offers "Protect Lake" and "Back to voting" (a photo at 80+ or with a shield keeps the old pop). The Photo Grab demo's test button becomes "Test: 4 hours later" while a photo is grabbed.

### wonback.py (Jan 1, 09:41, Larry sent four pictures of the moment)
Runs after `duelfirst.py`, last. Winning a photo back: about a second after the scores, the photo leaves the rival on a gold trail, crosses to You and lands on the "Back in your gallery!" card with "Back to voting". Tap skips to the card; X leaves the scores and "Back to rivals" underneath. `#wbk`, drawn in a shadow root. Win back only: a normal grab win keeps its own pop.
- wonback.py, 09:59 (Larry: "I did not see the animation where we won. And their cards come to us", "Set up a loss"): a grab win now flies the photo to you before the raccoon win pop; a loss or draw has its own ending ("Sophie keeps it!", purple). The Photo Grab demo loses the first fight and then alternates; "Test: next fight, you lose / win" switches it (demo only, grabdemo.py).

### grabback.py (Jan 1, 10:17, Larry: "What I don't is the 2 CTA ... We want people to try grab it back. So let's remove the duel")
Runs after `wonback.py`, last. After a grab the "While you were away" pop has one button, "Win Lake back", and the X. With no other photo or no grabs left today it is "Keep voting". Replaces the duel part of `duelback.py` and `duelfirst.py`; the Poison fix and "Lake is back!" with Protect stay.

### keepsit.py, heist.py (Jan 1, 10:51-11:29, Larry: "this look too similar to a duel", "increase the size of the photo", his win and lose pictures, "add in animations and sound effects")
Run in that order after grabback.py. Photo Grab is now a heist: one big locked photo with the raccoon, a row of your photos to play, and his two ending screens in the same scene.
- **Rule:** each photo can grab once a day (new day 8 AM, `p.grD`). This replaces 3 grabs a day. A bonus grab (`stlDay().n < 0`) lets any photo play. No photo ready: "Add a photo".
- **Win:** the lock opens, the photo flies over (wonback.py), then "You grabbed it!" with the coins, "View in Gallery" and "Back to voting". It replaces the "You win!" pop and the "Back in your gallery!" card. Winning back uses the same screen.
- **Lose:** "Sophie keeps it!", crying raccoon, "Try again" (another photo) and "Back to voting". It replaces the purple card, so the arrow is gone.
- **My gallery** has a "Photos you grabbed" section at the end while you hold any; "View in Gallery" goes there.
- **Sounds:** `unlock`, `clank`, `sob`, `drip`, `giggle` in `__wReel`. Raccoons are cut from his picture (`assets/raccoon_happy.webp`, `raccoon_cry.webp`).
- grabdemo.py has four of your photos, and its forced scores stay inside the range shown (69 to 85).
- **The reveal (11:45, Larry: "The photo is squashed", "I can't see my score to beat ... have the raccoon face change as the score moves against us"):** their score climbs towards yours. Their face slides along a track to your mark. Happy raccoon and green while under, worried and amber within 3 points, crying and red once past (`hsMood`, `hsStep`; sounds `beat`, `uhoh`). On short phones the photo narrows as it gets shorter and the whole scene scales, so it is never a thin strip.
- **Whose score (13:58-14:05, Larry):** the rival's face stays in the photo's top corner while their score climbs, until you win. A name tag on the lock was tried and turned down.
- **Winning back (13:42, Larry: "it needs to be another photo of mayas I have to beat"):** the photo and score to beat is one of the rival's own (`curT`: the one closest in score to yours, under 80, not already taken). Your grabbed photo peeks out from behind theirs (14:12), and it flies home when you win.
- **Photos you grabbed (12:28, Larry):** the score is the same medal as the rest of My gallery (`window.__gxMed`). My gallery no longer has a fixed `aspect-ratio`, which ended the page early and let the tabs slide up under the header.
- **Your score on the bar (12:19, Larry):** a gold plate with purple digits like the lock, labelled "Your score", on a post at your mark; the rival's name moves under their face.
- **Fixed scores (14:34, Larry):** a rival's photo has one score that never changes; the higher score wins. Hidden behind "?" until played, then it stays on the lock (`S.gkn`). A photo that can't win shows "Too low to win"; if none can, the button is "Improve …".
- **Winners rest 3 days (14:41, Larry, to get more photos added):** `p.grU`. Losers, a player's first ever win and win-backs are ready at 8 AM. A win's second button is "Add a photo"; adding or improving from a grab leads back to that grab (`hsret`).
- **Rivals never show your own photo (14:47):** checked by picture and name in `photosOf`.
- **Slower near the line (12:01, Larry):** each point takes 0.075s far away, then 0.23, 0.32, 0.44, 0.62, 0.85 and 1s as it reaches your score (`NR` in heist.py). The fight's length follows the climb (`T`).

### awayone.py (Jan 1, 11:57, Larry: two pops for one grab, "We need them combined")
Runs after heist.py. The old "Maya grabbed your photo!" pop is never used; "While you were away" shows the grab, coins lost, countdown, daily gift and Photo Bank together, then "Collect" turns into "Win Lake back". The countdown has its own purple bar with gold digits (12:13). A grab is told once (`p.told`). See the script for the cause.

### soundkit.py (Jan 1, 12:01, Larry: "sound effects ... could be better", "consistent with whole app")
Runs last. One set of real-instrument sounds (`sounds/*.mp3`, mixed by `sounds/mix.py` from VCSL, CC0) behind the shared sound names, so Photo Grab, duels, pops and coins match. The voting reels, music and Daily Quiz voice are unchanged.

### scoremed.py (Jan 1, 12:37, Larry: "Make sure we keep consistency of score formatting")
Runs after awayone.py and before soundkit.py. A photo's score is always the medal: silver under 70, gold 70+, light blue 80+, purple 90+. It replaces the navy pills, navy circles, white pills and gold-only medals. See the script for where, and what is left alone.

### bankgem.py (Jan 1, 12:47, Larry: "Why does photo bank have star at end of progress bar")
Runs after scoremed.py and before soundkit.py. Photo Bank bars end in the next level (80 or 90 diamond, gold 70 medal) and, under 80, fill like the bars in My gallery.

### medalsonly.py (Jan 1, 13:42-13:43, Larry: "Let's keep medals", "Welcome gift should only be there on first ever photo")
Runs after bankgem.py and before soundkit.py. Every 80 and 90 goal is a medal too (gallery bars, Photo Bank, glow-up, coins sheet); no gem shapes or emoji. The welcome gift line only shows on the first photo ever.

### catpage.py (Jan 1 2027, 15:37-15:55, Larry: his picture of Best of Category, "Should we add a jackpot duel to the duels icon page off voting")
Runs after soundkit.py. Best of Category keeps the top bar and bottom tabs: one jackpot card with the photo to beat, seven category pictures cut from his picture (`assets/cat`), one question, one button. With photos in the category: pick one, then "Challenge · $1"; under 70 "Improve to 70"; grabbed "Get it back". "Free to add. $1 to play." under "Add your photo". The "you VS the best" card and "Other photos" list are gone.
My games (DUEL icon on Vote) gets one Best of Category card under the challenges, for the category where the player's own photo is strongest; it replaces "No games waiting" and is hidden until the first city is done (`mjCard`).

### rivalpage.py (Jan 1 2027, 17:26, Larry: his picture of one rival's photos)
Runs after catpage.py. "‹ Rivals" pill beside the tabs, face beside "Grab from James", bigger photos, an "Easiest" ribbon on the lowest-scoring photo you can still grab, "Guarded" with the guard dog for 80+ (was "Can't be grabbed"), the city as the full background. The dog is cut from the app's own Guard art (`assets/guard_shield.webp`, brown eyes; the one in his picture had blue eyes, 17:54). The line says "to grab it", not "to keep it", because a grabbed photo stays 4 hours.

### winbackfix.py (Jan 1 2027, 18:29, Larry: "Win lake back CTA from pop and nothing loaded")
Runs after rivalpage.py. The globe's cream cover no longer sits over the win-back page on the first open of a day; it only covers the vote screen. Quick taps count, a photo already home opens the gallery with a note, and the coin total is right on the page that opens.
With no other photo to play (18:51, approved 18:57), the pop's button has a second line: "Win Lake back" / "Add a photo first", in the style of the missions "Continue" button.

### Pushed live: Jan 1 2027, 19:00 (Larry: "Push live")
`golive.py preview.html ../index.html` makes the live page: no "Test: next day", no "Test: ..." buttons in Settings. Then `split.py ../index.html <folder>` and update "Yofi - Skill" (X7D9i9tSLA7jaEzbR31Zkn) with index.html, app1.js and app2.js, with the `sample` capability (images) like the preview. Checked with a save from the old live app: coins, cash and photos carry over. The live version before this was from Dec 9 (artifact version 1796824186-1467; `index.html` in the commit before this one).

### grabown.py (Jan 1 2027, 22:06; pushed live 22:10, Larry: "I got this but it was for a photo I grabbed")
Runs after winbackfix.py. A grabbed photo only earns for you: "Ready to improve!", the "!" on Gallery, the other improve offers and the contest pickers all skip it. Your own photo is skipped for "Ready to improve!" while a rival has it.

### saveroad.py (Jan 1 2027, 22:45, Larry: "we just simplify and you save your progress and move through as you progress"; in the preview 23:50)
Runs after grabown.py. The missions no longer start again at 8 AM: a player carries on at the mission they stopped at, in the same city, until all eight are done. Then 500 coins, a card pack and "Santorini opens at 8 AM". The Daily Quiz stays daily as the first row of the Games list, now called "Today". Words: "Mission 5/8", "4 more missions open Santorini", "Paris complete". It replaced citysteps.py (daily reset with a carried count, and the order picking up where you left off), which was in the preview for an hour.
The Next day demo now opens on day 2 as a signed-up player who stopped at 4 of 8.
The quiz day runs 8 AM to 8 AM (Jan 2 2027, 06:34, Larry: "What happened to the daily quizz"): a road made before 8 AM used to leave the quiz out, and a saved road never got it back. Now every road has all eight, and a saved road without the quiz gets it as the next mission.
- `onepairs.py` (Jan 2 2027, 08:19, Larry: "I don't think every day should have 2 pairs games. The duel is the only 1 to keep"): solo Pairs is gone everywhere. Seven missions a city: Daily Quiz, Free Roll, Pairs Duel, Photo Grab, Photo Duel, Shield, Judge Duel. Replaces pairscoin.py. Runs after saveroad.py.
- `grabyou.py` (08:14, Larry: "your score animated up first on the progress bar, and then we saw your opponents start"): the Photo Grab bar plays your score first, then the rival climbs towards it. Runs after onepairs.py.
- `bankcalm.py` (08:20, Larry: "Why is bottom banner saying win back"): the Photo Bank bar only talks about earning; the raccoon icon's red 1 tells about a grabbed photo. Runs after grabyou.py.
- `shieldquiet.py` (Jan 2 2027, 08:25, Larry: "This popped up late and after I got another pop"): a shield from the reels has no pop; the label over the reels says "Shield won! 2 of 3". No random shield within 30 votes of the last one, when the Shield mission is next, or with 3 already. Runs after bankcalm.py.
- `finowed.py` (Jan 2 2027, 08:29, Larry: "I came back to Santorini's and missed the card rip"): a finished city's 500 coins and card pack wait until collected and opened (`S.finOw`), through leaving, reloading, tapping beside the pop or the next day. The "Next stop" globe comes after the pack. Players who may have lost a pack get one, once. Runs after shieldquiet.py, last.
- `jpafter.py` (Jan 2 2027, 08:41, Larry: "What about jackpot duel, it's similar to photo duel", "Ok"): winning a coin Photo Duel offers Best of Category with that photo ("Challenge · $1") in place of "Play for cash"; losing keeps "Play for cash". Free Roll theme photos count in their matching category. Not a mission: it is cash only and never required. Runs after finowed.py.
- `catentry.py` (08:53-09:00, Larry: "They seem inconsistent", "Prizes awarded to most stars", "Add a trophy to tess photo", "You only challenge category holder"): the Best of Category entry card follows the Photo Duel card slot by slot; trophy on the category holder's photo (yours when you hold it); short lines say most stars, never a number of wins or top 10. Runs after jpafter.py, last.
- `votesonly.py` (Jan 2 2027, 11:06, Larry: "That duel is based on votes", "Score is only about grabs and coins... confusing as real duels don't use"): score decides coins per vote and Photo Grabs, never a duel (70 to enter stays). Stand-in votes are 50/50, Free Roll rank is random; no score medal or guard dog badge on duel cards and results; a lost duel offers Rematch, not Improve. Runs after catentry.py, last.
- `rolltime.py` (Jan 2 2027, 12:11, Larry: "Is it clear it is 9pm" -> "Stay" at 8 PM): the mission bar says "$100 / Winners 8 PM" and the Free Roll tile on the Missions road has an "8 PM" tag. Locks in Games show the city's real mission number. Runs after votesonly.py, last.
- `nextkeep.py` (Jan 2 2027, 14:44, Larry: "I click next day and I get the 5 free votes again"): **TEST ONLY**, golive.py removes it. "Test: next day" keeps its day in localStorage too (10 minutes), so a phone that drops sessionStorage no longer restarts as a new player; its player is signed up and at mission 5 of 7 in Paris. Runs after rolltime.py, last.
- `cityflow.py` (Jan 2 2027, 15:06, Larry: end pop "should not be on a dark background", "pack comes first", "then maybe 5 votes to complete. I hate pop after pop", zoom into the next city): all missions done -> card pack -> back to voting -> 5 votes -> one bright full screen ("Paris complete!", best photo, gold seal, Collect 500 coins) -> flight -> zoom into the next city -> voting with that city behind it. Replaces the dark results pop and the end globe. Runs after nextkeep.py, last.
- `enddemo.py`: demo link "Yofi - Paris finish demo", opens one vote before the end of Paris. Never part of the preview.
  - 15:28 fix (Larry: "Got stuck here"): the hidden next-city screen's button lay invisibly over Collect, so a tap closed Paris and it came back. Never set `visibility:visible` on a child of a hidden screen; the next screen is now `display:none` until landing. The slot also pays coins instead of a bonus Grab until the city is finished.
- `stop50.py` (Jan 2 2027, 15:53, Larry: "I want to move threshold up to 50"): voting coins pause at 50% accuracy or lower (was 40). Meter still shows at 60% or lower; missions still pay. Demo players start at 65%. Runs after cityflow.py, last.
- `landed.py` (Jan 2 2027, 16:11): after landing the Vote bar says "You’re in Santorini!" / "Missions start tomorrow, 8 AM" ("today" after midnight); same words on the welcome screen, map, Missions page and profile. Runs after stop50.py, last.
  - 16:16 (Larry): the jackpot offer in the Vote bar reads "Jackpot Duel $729" / "Play · $1" (was "$728 jackpot").
  - 16:18 (Larry: "That is not the jackpot duel icon"): the offer shows the Jackpot Duel icon (assets/jackpotduel.jpg), not the trophy.
- `jackname.py` (Jan 2 2027, 16:22, Larry: "Good"): Best of Category is called Jackpot Duel everywhere again. "Best of Pets" stays on a category photo and its duel ribbon. Runs after landed.py, last.
- `jackhow.py` (Jan 2 2027, 16:29, Larry: "how it works is not well formatted in jackpot duel"): one "How to play" card (`window.__jackHow()`): three steps, then 1st place and 2nd to 10th amounts from today's jackpot. Opens from the Jackpot Duel page and its entry card. Runs after jackname.py, last.
- `autopair.py` (Jan 2 2027, 16:49, Larry: "Build and let me preview"): Jackpot Duel without picking a category. Your photos in one row, highest playable first; the rival is the best in that photo's category. "Challenge · $1" pays and goes straight to "You're in!". Every way in (Games, Vote bar, rematch, My games, Photo Duel win) opens this page. Runs after jackhow.py, last.
  - 17:04: page redrawn to Larry's picture (trophy banner, YOU + photo name, blue VS, score pills, blue tick, "Challenge for $1"). The Games tab now lights up when open, like Vote and Gallery.
  - 17:12 (Larry: "Good"): VS is coral like the other duels; pushed live.
- `nocoins.py` (Jan 2 2027, 17:21, Larry: "This needs text. Not enough coins", "it is taking me back to first photo I upload"): pop titled "Not enough coins"; "Keep voting" closes the first-photo steps and keeps the photo; the first photo keeps its 25-coin price until 70; "1 day done!" waits until after "Ready to improve!"; that pop opens the Improve screen directly. Runs after autopair.py, last.
- `logingift.py` (Jan 2 2027, 17:51, Larry: "Ok"): the 50-coin welcome gift also goes to a player who logs in before adding their very first photo. Runs after nocoins.py, last.
- `impsteps.py` (Jan 2 2027, 18:14, Larry sent a picture of the Improve screen): score bar alone in its card; one white box under it with 70 = coins per vote + cash, 80 = rivals can’t grab. From 70 the first row goes and the photo gets taller. Medals keep app colours (70 gold, 80 diamond blue). Runs after logingift.py, last.
- `bankbanner.py` (+ `assets/photocoins.webp`, Jan 2 2027, 18:47, Larry sent a second picture, "Use this bottom banner"; replaced a navy and gold version from 18:34): players with no photos see the Photo Bank tab and a cream card, "Your photos earn coins", navy "+ Add Photo"; tap the card or tab. The jar comes back with the first photo. Runs after impsteps.py, last.
- `grabadd.py` (Jan 2 2027, 18:51, Larry: "Win lake back after grab upload photo. Stuck"): adding a photo from a grab goes straight to the camera roll; "Score my photo" shows our own category list (the phone’s pop-up list could fail to open); every way out of the photo steps lands back on the grab; the week pop waits 5 votes; 25-coin price kept; huge photos scaled first. Runs after bankbanner.py, last.
- `goal80.py` (Jan 2 2027, 19:27, Larry: "the medal flashes 70 to 80"): the Improve card shows the 80 goal, the white box and the right bar from the first frame while a new photo is scored. Runs after grabadd.py, last.
- `winbackgrab.py` (Jan 2 2027, 19:56, Larry: "Yea preview"): winning a photo back is under Grab, not Guard: Grab tab lit, "Zoe has Lake / Win it back" first in Pick a rival, the red 1 on Grab, the raccoon on Vote opens Grab. Improve says the score you need to win it back; a too-low photo is named with its score, and the Improve button has its price. Runs after goal80.py, last.
- `guardempty.py` (Jan 2 2027, 20:04, Larry: "Why is winning back on guard"): no win-back on Guard. With nothing to guard it says "Nothing to guard yet" with "Add a photo", which comes back to Guard. Runs after winbackgrab.py, last.
- `protectwon.py` (Jan 2 2027, 20:29, from the 20:13 mock-up): after winning a photo back the button is "Protect Lake" and opens its Improve screen; the card shows its score and 80 as medals with an arrow (21:53); a photo that is already safe keeps "View in Gallery". The Improve button with its price stays on one line. Runs after guardempty.py, last.
- `stagephotos.py` (last, after `protectwon.py`; Jan 2 2027): Photo Duel and Jackpot Duel share the blue stage and a "Choose your photo" row with medal scores. Photo Duel: tap a photo to switch, tap the rival's name to change rival, balances sit in the Coins / Cash switch. Jackpot Duel: ribbon card, cup banner with the jackpot, same row; every state (improve to 70, grabbed photo, no photos, free ticket) keeps its one button.
  - 22:47 (Larry: "the sizing of the banner and cup is not right"): the cup is bigger (90px), the banner 94px tall with even space around the words, "Top 10 share it at midnight"; the star line is shorter so it fits.
- `gameformat.py` (last, after `stagephotos.py`; Jan 2 2027, from Larry's 23:04 picture, approved 23:36): one entry screen for all seven games (Jackpot, Photo, Pairs, Judge, Challenge a Friend, Photo Knockout, Showdown). Dark blurred background; blue top fading to cream; icon + big gold prize (cup = shared or tournament prize, coin/notes with "Win" = one-on-one); big photos across the join with equal 19px captions; "Choose your photo" with medals; Coins / Cash switch where there is a choice; How to play above one big button; no balance. Each How to play opens the same three-step card (full rules one tap away). Photo Knockout and Showdown enter the photo you pick, and show "Improve to 70" when no photo is at 70 (before, the tap did nothing). The demo's sample photos no longer turn up as a rival's photo.
