# Yofi

A real-money photo skill site that feels like a county fair: cream paper, navy and gold, a red wordmark, and photos front and centre. Votes decide the contests, coins reward voting, and cash is always clearly cash.

Use this system for every screen, pop, card and new feature in Yofi - Skill. If something you need isn't here, add it here first, then build it.

## Principles

1. **Colour says what it costs.** Blue = free, gold = coins, green = real money. A player should know the price of a tap before reading the label.
2. **The photo is the hero.** Pops and cards are built around the player's photo; everything else frames it.
3. **One thing at a time.** One pop on screen, one main button and one link per pop or card, one line of text under a title.
4. **Earned delight, honest money.** Celebrate real wins loudly (the navy ribbon title); keep costs, prizes and odds plain and visible.

## Colour

| Role | Token | Hex |
|---|---|---|
| Page | `cream-100` | #f7f0e6 |
| Cards and pops | `card` | #fffdf9 |
| Borders and ledges | `line` | #e2d5be |
| Text | `ink` | #14213d |
| Helper line | `muted` | #5d4b44 |
| Free buttons, ribbons, progress | `royal-300` → `royal-700` (glossy) | #4c86f5 → #1c45b5 |
| Text navy, player names | `navy` | #2d4e86 |
| Stage background | `stage-top` → `stage-bottom` | #3c74e8 → #1c3f9e |
| Coin buttons | `gold-200` → `gold-400` | #fbe28a → #f3c04a |
| Cash buttons and $ | `cash-500` → `cash-600` | #2e9a5c → #21784a |
| Photo names | `burgundy` | #8e2530 |
| Wordmark | `royal-700` (white on the stage) | #1c3f9e |
| Shields | `shield` | #3d73c4 |
| Celebration accent (tags, VS, sparkles; never buttons) | `coral` | #dc4b3e |
| Win ribbon | `ribbon-top` → `navy`, tails `ribbon-tail` | #3f6fc0 → #2d4e86, #1e3a6e |

Never put `ink` (#14213d) on a button: free buttons are `navy`. White on `cash-500` is 3.6:1, so cash labels stay 18px+ and 900 weight.

## Type

- **Fraunces** (`--font-display`): ribbons, headings, card tabs, big numbers and **buttons** (glossy, 25px; 19px small).
- **Nunito Sans** (`--font-ui`), bold and up: the line under a heading (19px), labels, chips, links.
- Win and game titles (`celebrate` style): white Fraunces 900 on the navy ribbon banner with folded ends (`y-ribbon`). Every other title is plain Fraunces in ink.
- Buttons stay Nunito Sans.

## Shape and depth

Pills for buttons and chips, 16px cards, 30px stage sheets, tilted white frames for hero photos. Buttons, coins and medals are glossy: a highlight across the top, a solid ledge under, a soft shadow.

## Stage screens (v3, signed off Dec 18)

Every win and every game screen is a **stage screen**, built from one template, top to bottom:

1. Top bar (white Yofi wordmark, balances) on the **Yofi stage**: royal-blue gradient with soft gold lights and rays (`y-stage`). The same stage everywhere, never the gallery scene.
2. **Ribbon** (`y-stage__ribbon`): the curved royal ribbon with folded ends, always in the same spot, straddling the top of the cream sheet with its ends over the stage. 2–3 words.
3. **Label** (optional, small style): "⛰ Landscapes", "Photo score".
4. **Photo**: one photo in a tilted white frame, 200px, or the duel pair with the coral VS burst. Gold rays behind (`y-stage__glow`).
5. **Result** (optional): score → score coins and the bar to the goal medal.
6. **Heading** (`y-stage__heading`, 30px Fraunces): one line. "9 points to Gold", "Winner gets $3.60", "*Luna* is protected".
7. **Line** (`y-stage__line`, 19px): one sentence. "Earn 10 coins per vote at Gold".
8. **Chip** (optional, small style): "⏱ Results in 20 min".
9. **One glossy button**, colour by cost (blue free, gold coins, green cash), then **one link**.

Hierarchy: only two serif levels on a stage screen (ribbon, heading). Everything else is the line or the small style.

Game entry screens put a **How to play** drop-down at the top, under the ribbon: one folded cream pill, centred under the ribbon ("📷 How to play ⌄") that opens to up to 3 short steps and then the full rules. No separate Full rules link; the button ends the screen.

Decoration, always in the same places: a burst mark at each ribbon end; around the photo a gold sparkle top-left, a coral squiggle left and a coral sparkle bottom-right; for a duel, a burst over each frame. The `+N points` coral tag hangs off the photo's bottom-right. Shield badge: big (≈70px) when the shield is the reward, small (≈34px) everywhere else.


Stage pops size to their content and sit centred on the stage (blue shows above and below a short pop). The result, heading and line sit together in one **inner panel** (`y-stage__panel`: cream #fbf1df, a shade deeper than the sheet, 22px corners, soft gold edge; never white), with the photo above it and the button below: photo → panel → button → link on every pop.

**Vote screen (option A, Dec 18):** calm cream cards (`card`, 2px `line` border, `ledge-card`) with blue tabs; cream top bar with the blue wordmark; the two vote photos tilted ±2.5°; the Photo Bank card anchored just above the bottom menu; the bottom menu (Vote, Games, Gallery) always visible. No gold frames on everyday cards.

Everyday screens (Vote, Gallery) stay calm: no stage, no rays, no bursts, no tilt. Cards there have **blue tabs** (`y-card__tab--blue`), one title size and one line size, and the same glossy buttons.

## Game screen spacing (signed off Dec 18)

Every game and prize screen (Photo, Pairs, Judge and Jackpot Duel, Knockout, Showdown, Championships, Daily Free Roll) uses one layout and one rhythm, top to bottom, with no empty bands:
1. Dimmed app behind; the card starts just under the app's top bar, cream with a gold edge.
2. Ribbon title across the card's top edge, ✕ on its right end.
3. Blue band inside the card, only as tall as its content; its first line sits **6px into the ribbon's tail area** (the Jackpot Duel's "Tonight's jackpot" spacing), the same on every screen, and every ribbon sits at the same height: label ("Winner gets", "Prize pool", "Tonight's jackpot"), the big prize, one line. No pill here.
4. **24px between the band's last line and the top of the photos** (never tight against them). The two photos (or avatars) overlap the band's bottom edge, half blue, half cream, with the coral VS between; names under them, and the small links (Milo ✎, Change rival) **20px below the photos**.
5. One cream panel: the heading if the prize isn't already in the band, the entries or leaderboard, the status line, then **"How to play ⌄" as a blue link at the bottom of the panel**.
6. One button (green = cash, blue = free), nothing after it.
When anything is removed or moved, close the gap it leaves: everything below moves up.

## Ribbon always on the card's top edge (signed off Dec 18)

Every win, game and action screen puts its curved ribbon title across the **top edge of its card**, and the card starts just under the app's top bar (no empty space above it). Prize screens (Jackpot Duel, Daily Free Roll) carry the prize on a **blue band inside the card** under the ribbon: label, big gold amount between sparkles, one line, the time. The card is cream with a gold edge; the photos overlap from the blue band into the cream part; then one cream panel, one button, one link.

**Backgrounds (signed off Dec 18):** win screens (glow-up, Shield won, Raid blocked, "Milo is live!") keep the full bright blue stage with rays behind the card, so wins feel like a celebration. Prize-game pops (Jackpot Duel, Daily Free Roll) and action pops (Improve, Meet Milo) sit over the dimmed app with a gold-edged card.

## Prize header (user's own design, Dec 24)

The blue band on every prize pop is **plain deep blue** (#2166F2 centre → #1650D2 → #0E3FB6), never rays or a gold glow behind the number; full-screen win stages keep their rays. The prize is solid gold (#FFDD17) with a light top edge (#FFF49A) and a 4px dark gold side (#DB8E00 → #AE6400), as big as the band allows (54 to 72px). The label above and the line below are white Fraunces 900. All Fraunces on the band uses its round, heavy cut: `font-variation-settings: 'opsz' 9`. Text never covers a picture: words go above the pictures, the prize between them. Long ribbon titles shrink so they stop short of the ✕.

## Sides in a duel (Dec 24)

You are always on the **left** and your score is royal blue; the rival is always on the right in coral. The same on the entry page, live voting, the result and lists. A lost duel says who won and by how much; it never shows the entry as a loss amount.

## Things stay put between steps (Dec 24)

When one screen turns into the next step of the same action, the thing the player is looking at must not move or change size: the photo from Improve to its glow-up, the gifts from "pick one" to "you got". Only its content changes; the rest of the screen fits around it.

## Person and photo (Dec 24)

When a photo belongs to someone the player knows (Challenge a Friend, its invite), the photo shows square in its white frame and the person's face sits on its corner as a 54px round badge with a 3px white ring (their initial on royal blue without a picture; a dashed + badge while the seat is empty). Never crop the photo being judged to a circle.

## Pills on cream cards (signed off Dec 19)

On cream cards, small status pills (rival scores 1–1 / 3–1, history results) are **glossy navy with white serif numbers**: they read as a strong, tappable marker on the calm card. Photo scores on thumbnails are medals (see Medals), never chips.

## Vote screen (signed off Dec 18)

Mission and Photo Bank are calm cream cards (#FFFCF4, soft 1.5px #E8DCC2 border, no gold frame) with gold tabs in Fraunces 900 navy text. The Yofi wordmark is blue #1C3F9E with no stroke.

## Action pops (signed off Dec 18)

Screens where the player spends coins on their photo (Improve) are **action pops**: a cream pop over the dimmed voting background (never the blue stage), starting just under the top menu, with the curved ribbon title straddling its top edge and a ✕ in the corner. Inside: a wide rounded photo (straight, not tilted), one cream panel, the choice tiles (name with a pale blue +N chip), one glossy gold button with the price inside, one underlined link.

## Medals

A photo's own score is **always the medal**, at every size (Larry, Jan 1 2027): a scalloped rosette with ribbon tails and the number in navy Fraunces 900. Silver with a blue ribbon below 70, gold at 70+, light blue (Diamond) at 80+, purple (Elite) at 90+. It sits on the photo's bottom-right corner (top-left on duel photos), 38 to 42px on thumbnails, 50px on duel photos, about 70px on big photos. This replaces the plain white chip on small thumbnails. Goals to reach (70, 80, 90) are medals as well, never gem shapes or a gem emoji, and so is the big one on the glow-up screen. One thing is not a photo score and looks different on purpose: the gold lock with its matching plate in Photo Grab (the live contest). Never coins for scores; coins are only for coin amounts.

**The improve flow stays gold:** Improve ("Improve to 66 · 50") and the glow-up that follows ("Use improved photo", no price shown) both use the gold coin button, so the flow reads as one purchase.

## Pops

Every pop uses the `Pop` component: kicker (optional), title, photo, one line, one button, one link. On the Vote screen pops take turns: raid news, level-up, shield, Lucky Box, card pack, at least 3 votes apart, never over a game tile or a game.

## Motion

Short and physical: buttons press down 3px; rewards drop in with a small overshoot (about .5–.8s); coins arc to the balance. Every animation stops under reduced motion.

## Voice and tone

See the **Voice and tone** section. In short: plain words, whose photo and what you get, short titles, verb-first buttons.

## Checklist for any change

- Uses tokens and components from here; no new colours, fonts or button styles.
- Button colour matches what it costs; price inside the button.
- At most 2 actions on a screen or pop.
- Text fits a 393px phone with no "…"; shorten the words, not the font.
- Works with no photos, one photo and many photos.
- Copy follows Voice and tone.

## Title ribbon (Dec 24, 2026)
The curved title ribbon is the satin one with gold edges and folded ends: `ribbon-satin.webp`. White Fraunces 900 title on the curve, sized to fit. It replaces the flat drawn ribbon everywhere.

## Reel pops (Dec 26, 2026)
Anything that lands on the voting reels is a glowing tile, not a pop: white frame, gold glow, one white Fraunces line that starts with "Tap to" (photo names gold italic), "+50 coins" in gold only when it is a photo mission, and a white "Keep voting" link, on a navy dim. Tapping goes straight to the game or screen; anything longer belongs there. Card packs have no link.
Only finished places ("Paris done!") get the ribbon, star, trophy and a button, with no cream box. The cream box stays for ordinary messages.
The dark navy dim is only for reveals that come off the voting reels (user, Dec 26, 2026). Duels, games and every other screen keep their own cream and blue look; messages there sit in a cream panel with a gold border.

## Duel weapons (Dec 26, 2026, from Larry's pictures)
Art: `build-skill/assets/duelcard_psn.webp`, `duelcard_rev.webp` (gold frames), `duel_bottle.webp`. They live behind the card-fan icon beside the reels on the Vote screen ("My Duel Cards"; never call them weapons in the app), not on the Cards page.
Live coin duel: LIVE VOTING pill, big polaroids with a gold VS, blue score for you and purple for the rival, one blue bar, then the cards panel. Poison panel gold, attack panel purple, hit panel green. Gold button uses a weapon. Poison is a bottle that flies and smashes; the hit photo gets a green wash and "-3". Cash duels never show weapons.
Cards page: three wide photo cards, no names, no coin column.

## Mystery cards (Dec 26, 2026)
- Cards page: bright purple, navy book with gold edge, silver-framed cards, ornate gold frame for the gold card. Missing cards show a puppy silhouette and open a pop.
- Pop: cream card with gold edge and ✕ on the corner, Fraunces title, purple set name and number, tilted card on a glow (blue, or gold for the gold card), one line with the key part in blue, one line under it, one gold button with the pack on it.
- Say only what is true for that player: votes to go, pack ready, spares to swap, a rival who will trade.
- Pack art is the purple and gold wrapper everywhere.

## Photo Bank panel and Pick a rival (Dec 27, 2026)
- Panel: navy top with the glass jar, cream list, gold edge, round cream close button. Big photo rows for one or two photos, smaller rows after that. Grabbed photos sit on light blue.
- The jar pays out only when full. Until then the button is a quiet "Collect when full".
- Pick a rival: the place's backdrop, title on the left, gold pill with grabs left, raccoon peeking over the first card, three of each rival's real photos.
- Level names: Gold 70, Diamond 80, Elite 90.

## Cards in every duel (Dec 27, 2026)
- Coin Photo Duel, cash Photo Duel and Judge Duel share one live screen. The ribbon carries a gold coin or a green $.
- Poison takes 3 votes off a photo (of 15) or 2 points off a judge (of 10). Reverse sends it back.
- Judge Duel: ten picks with no cards, then both scores are revealed pair by pair with ticks and crosses. The cards work during the reveal.
- A poisoned photo sits out Photo Duels for 4 hours, coin and cash.

## Cards page (from Larry's picture, Dec 27, 2026)
- Scenery of the place the next pack is in, fading into purple. Set name in cream-to-gold letters with a purple edge and a gold swoosh.
- Board: count and cyan bar left, coins and set reward right. Missing cards are plain silhouettes; the gold card has laurels and a GOLD plate. A new card is tilted with a teal NEW corner and glow.
- One line under the board, then the gold pack button and the cream Duel Cards tile.

## Pack opening and reveal sounds (from Larry's animation, Dec 27, 2026)
- Full purple screen with turning rays: sealed pack, Tap to open, tear, flash, card rises from the torn pack, one gold button (Next card, then Add to set). Cards then fly into their places on the Cards page, where the count ticks up.
- Frames: rainbow foil for new, gold for the gold card, silver for spares. Titles: New card!, Gold card!, Spare card, Duel card!
- Every reveal has a sound: tear, whoosh, shimmer, fly, land. The slot tile has the whoosh and shimmer as it grows, a pop when tapped. All follow the speaker button.

## Buying Duel Cards with coins (Dec 27, 2026)
- Poison and Reverse cost 250 coins each, or are won at 85% voting accuracy (17 of 20; hold 2 of each). They are for coin duels. In cash duels both players always get one of each. Card packs hold only puppies; the first coin duel gives one free Poison.
- The price sits on a gold button with the coin (My Duel Cards) or inside the action ("Poison · 250", "Send it back · 250"). When coins are spent, a gold "−250" rises and coins scatter.
- A Reverse is never bought automatically: no tap, no charge.
- Cash duels: small cards under both photos, a green tick when held, "+250" to add one. At most one of each, both players the same, nothing for sale once it starts.
- Coins are never sold. When a player is short, the button leads to voting.

## Voting accuracy meter (from Larry's pictures, Dec 27, 2026)
- Accuracy = matches in the last 20 votes. The meter pill shows on top of the photos at 45% or lower; the needle moves by itself after every vote. Green tick = coins on, amber pause = coins paused (below 30%).
- Pop: "Voting accuracy", red to 30, yellow to 62, green above; needle sweeps up as the number counts.
- Vote title: "Which will the crowd pick?", full width. No "Win 10" chip; the 2x chip sits at the top of the photos.
- Voting missions show the count ("3 / 15") beside the title, or beside the bar when the title is long.

## Reverse only when poisoned (Dec 27, 2026)
- A live duel shows one card, Poison, until it is used; then the prize line. Reverse appears only in "Maya sent Poison!". Cash duels without a Poison show the prize line.

## Two improvements per level (Dec 27, 2026)
- A photo can be improved at most twice per level: to Gold (70), Diamond (80), Elite (90). The second lands exactly on the level. About 20,000 coins from 70 to 90 (50 a time under 70, then 1,500, 2,500, 6,000 and 10,000). "At its best" only shows at 90.

## Losing a Photo Duel (Dec 27, 2026)
- Main button is gold "Improve Milo · 150" with "Milo is just 2 points from Diamond!"; the link is the rematch. The improvement runs at once and the glow-up offers "Rematch · 100".
- Short of coins: blue "Vote to earn coins". Photo at 90: Rematch is the main button. After a cash loss the glow-up goes back to voting, never to another cash bet.

## Glow-up screen (Dec 27, user picture)
Ribbon, gold-edged cream sheet, wide before/after photo (4px white edge, 26px corners), then on its bottom edge: old score oval, gold arrow, 92px rosette (cut-stone face: silver, gold, diamond, elite), teal +points tag (this screen only). One 37px heading, one icon line in blue (coins stack), a second icon line with the paw shield only when a photo reaches 80. Button by cost, one link.

## Poison bar (Dec 27)
In Pairs Duel the bar under the board carries the Duel Card: card art 40px, one bold line, one small line, gold button ("Use", or the price; buying takes a second tap). Purple bar = a rival sent Poison (answer with Reverse), green bar = you were hit. Turns lost to Poison stay green on the turn dots; the player who was hit wears a green "-2" badge, also on the result.

## Daily Free Roll page (Dec 28, user picture)

**Dec 31:** no category of the day. It takes a new photo each day. Headline "Add a new photo" with a blue "Choose a photo" button; once added, "Enter your new photo", a soft blue "Use a different photo" pill, then "Enter free".
Blue prize head, 22px category heading, wide picture (178px, 4px white edge, 24px corners) with a navy camera ring and white label, 27px free (blue) button, one note line, full-width cream "Today's top photos", "How to play" link. A player's own upright photo sits in the middle of a soft blurred copy of itself.

- The cash and coins bar at the top is white on navy #1E3A6E with a 3px white ring, the same as the coins on the welcome votes (Dec 28).

Start page (Dec 28, 2026, `startpick.py`): category tiles are photos with a white bold name at the bottom; the selected one has a blue ring and a blue tick. One blue button below, then the navy, gold-edged Jackpot Duel card with one green button.

Vote reels while coins are paused (Dec 29, 2026, `rightlook.py`): a right pick lands on three green ticks with a green "Right pick!" label; a wrong pick keeps mixed reels and the grey "Not this time".

My games icon (Dec 29, 2026, `mygames.py`): right of the reels on Vote, 54px picture of two photos and VS (no game name) with a white edge and gold ring. A red number means something needs the player; no number when nothing does.

**Poison moment (all duels, Dec 29):** no new screen. The duel dims 25% (black overlay, never a CSS filter); the bottle, the Reverse arrows and the card panel stay bright. The panel (green Poison, purple Reverse) sits at the bottom with the card, one heading, one line and at most one button. A green splash with the number lands on the player who is hit and the score drops one at a time. In Pairs Duel the board waits for "Keep playing" (blue).

- Welcome back (Dec 30, `daygift.py`): "While you were away" has a gift row above the photos and a light blue panel (#E6EFFD, 1.5px #A9C6F5 edge) with "Next: ..." in 20px serif, one line and four small progress bars. The panel is left out when a grab scene shows.

- Ask bar and switch row (Dec 30, `grabalert.py`): cream card, 2px #EBC667 edge, 20px corners, gold bell, 18px serif title, one 14px line. The ask bar covers the mission card for a few votes and never stops voting; one blue button and a small ✕. The switch is blue when on.

- Daily 10 (Dec 30, `daily10.py`, from Larry’s picture): bright blue stage (#014AD9 to #013BC6 with a light glow), ribbon, white Fraunces heading, one navy pill with a gold edge, one big yellow button with navy Nunito Sans 27px, one underlined link, a gold round VS. The button is yellow although the game is free: his picture wins over the blue-is-free rule on these screens. The card on Vote keeps the blue button.

- Daily Quiz (Dec 30, `dailyquiz.py`, replaces the Daily 10 on the same blue stage): the host in a 76px gold-ringed circle with a white speech bubble (Nunito Sans 900, 19px); photo with a white frame and a 58px countdown ring; three white answer bars, 56px, with a blue A B C tile. After the tap: the right answer turns pale gold with a green tick, a wrong pick gets a red cross. Then the photo turns into a bar chart on navy ("What the crowd chose"): three columns grow over about a second, pale blue, the right one gold, percentages in Nunito Sans 900 22px, a white "You" tag beside the letter. The host circle has a small navy speaker badge: tap it for sound off or on. Yellow line for a right answer, white for a wrong one.

- Photo quiz (Dec 30, `photoquiz.py`, from Larry’s picture): same blue stage and ribbon. Big headings in Nunito Sans 900 (37 to 43px, white) with one gold word. Choices are white bars, 58px, the chosen one gold with a green tick. "AI suggested" pill: blue with a light blue edge and gold stars. Status pill: same blue, outlined. +200 coins: gold pill under the app’s star coins. One yellow button, at most one link.

- Shield messages (Dec 30, `shieldcoin.py`): "shield" is the word for protection; the picture is the blue paw shield with a gold edge (`__shieldSvg`), red with ! when a photo can be grabbed. What a player can lose is in red (#C8322B) and always their own number. On Improve it sits in a white panel, one 21px serif heading and one line. Coins lost: red pill (#D5303A) with a minus.

- Grab screens (Dec 30, `grabclear.py`): the title is the question or the answer of that step, the two scores sit on the photos (navy tag, ? while hidden), the prize is the one big line, and the rule is one plain sentence under it.

- Daily missions (Dec 30, `dayroad.py`, `nomystery.py`): every mission always shows its own icon and name, never a "?". The Vote bar shows "N votes to go" while voting and the mission with its button when it is open. Reveal pops use the unlocked-game pop. The Missions page is a list of cream rows (blue while "?", gold edge when open, gold tick when done) with the gold "Day complete" row last.

- Journey map (Dec 30, `journey.py`, replaces the list of rows): white-edged road with a dashed centre line, gold as far as the player has come and light blue after; stops are 74px circles with a cream name pill; the next stop pulses with a gold "N votes to go" pill (blue when it is Play). The prize at the end sits on a gold medallion, bigger than the stops. Cities are 4 across, gold edge when open or done, navy tint and a lock when not.
- **Coins first, then cash (Dec 30):** every coin duel result, won or lost, has two actions: the green "Play for cash · win $X" and the link "Back to voting". A win pays its coins first. Cash is never needed to finish the day.
- **Mission icons:** portrait tile 420 x 473, near-black navy, neon blue double frame, one glossy picture on top, two lines of heavy cream capitals below (Photo Duel, Judge Duel, Daily Quiz: `build-skill/art/quiz-tile.jpg`).
- **Journey globe (Dec 30):** gold pin with the landmark = today, gold pin with a lock = tomorrow, small gold tick = done, grey lock = later. The plane shows today's missions done, never anything else.
- **Guard Dog shield (Dec 30):** the only shield art is Larry's picture, `build-skill/art/guard-larry.png`. Never redraw it.
- **Words and marks (Dec 31):** "shield", never "Guard Dog" in text (the dog is the picture). Every coin is the star coin. Duel buttons are gold because duels open on coins. The next city "opens at 8 AM"; Free Roll winners are "tonight" or "tomorrow at 8 PM".

## Motion between screens (Dec 31, 2026)
Full-screen pages open as a circle with a gold rim from the tapped spot (600 ms). Voting pairs slide in from both sides, then the VS pops (480 ms). Tab cards rise 44px, 70 ms apart. Pop-up cards drop in (420 ms). Never delay a tap, and show nothing when the phone asks for reduced motion. Sounds go with each, always quieter than the right-vote sound; photos slide in silently. Code: `build-skill/slidefx.py`, `slidesnd.py`.

## Button colours in the Daily Quiz (Dec 31, 2026)
Main buttons on the Daily Quiz screens and the Photo Grab fight screen are glossy gold (#FFE79A → #F8C93E → #E5A21C, letters #2A1E00). Everywhere else: blue = free, gold = coins, green = cash.

## One win pop (Dec 31, 2026)
Since Dec 31 it is animated (`winshow.py`): coin stack and counting number, photo in a gold frame; raccoon for Photo Grab wins only, a trophy for every other game, green notes for cash.
Every game won, photo grabs included, ends on the same pop: ribbon "You win!", the photo with a trophy, the prize as the big number with the star coin (or $), one line, "Collect my coins". Never make a new win pop for a game.

## Duel entry and "You're in!" (Dec 31, 2026)
Card `.du2` in `build-skill/dueldesign.py`, from `art/duel-design.png` and `art/duelin-design.png`: rays background, ribbon, "Win 200 coins" with the number in blue, two white photo cards, round coral VS, blue Coins/Cash switch, balance and How to play on one row, one button ("Enter for 100 coins" gold, "Enter for $5" green). "Keep voting" on "You're in!" is gold, as Larry drew it: the third exception to blue = free, after the Daily Quiz and the Photo Grab fight.
Artwork for these screens is cut from his pictures (`build-skill/art/du-*.webp`): use it, not drawn copies.

## All duels are one family (Dec 31, 2026)
Every duel entry (Photo, Judge, Pairs, Friend, Jackpot Duel) is the `.du2` card. One VS badge: round, coral, white rim, 59px. Photo cards: white, 4 to 5 degree tilt, clear of the card's edges. You are blue, your rival purple. Buttons: dark rim, bright top edge, no floating shine bar. Never add a new VS or entry card for one game.

Jackpot Duel page (Jan 2, 2027, Larry's picture, `autopair.py`): blue banner with the gold trophy (`build-skill/assets/jdcup.webp`) and the jackpot; two white photo cards tilted 4 degrees with a YOU pill and the photo's name; the usual coral VS; "Choose your photo" tiles with navy score pills, blue ring and tick on the chosen one; one green button "Challenge for $1". Score pills are for this page only: elsewhere scores are medals.
