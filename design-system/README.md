# Yofi

A real-money photo skill site that feels like a county fair: cream paper, navy and gold, a red wordmark, and photos front and centre. Votes decide the contests, coins reward voting, and cash is always clearly cash.

Use this system for every screen, pop, card and new feature in Yofi - Skill. If something you need isn't here, add it here first, then build it.

## Principles

1. **Colour says what it costs.** Navy = free, gold = coins, green = real money. A player should know the price of a tap before reading the label.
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
| Free actions, links, player names | `navy` | #2d4e86 |
| Coin buttons | `gold-200` → `gold-400` | #fbe28a → #f3c04a |
| Cash buttons and $ | `cash-500` → `cash-600` | #2e9a5c → #21784a |
| Photo names | `burgundy` | #8e2530 |
| Wordmark | `brand-red` | #9e2f2a |
| Shields | `shield` | #3d73c4 |

Never put `ink` (#14213d) on a button: free buttons are `navy`. White on `cash-500` is 3.6:1, so cash labels stay 18px+ and 900 weight.

## Type

- **Fraunces** (`--font-display`): titles, card tabs, big numbers. Never on buttons.
- **Nunito Sans** (`--font-ui`), bold and up: buttons, chips, labels, body.
- Win titles (`celebrate` style, `y-pop--win`): white Fraunces 900 on a tilted navy ribbon. Only for real wins; every other title is plain Fraunces in ink.

## Shape and depth

Pills for buttons and chips (`radius-pill`), 16px cards, 24px pops, 12px photos. Depth comes from a solid ledge under each element (`ledge-card`, `ledge-navy`, `ledge-gold`, `ledge-cash`), not soft blur, except the `pop` shadow over the dimmed screen.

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
