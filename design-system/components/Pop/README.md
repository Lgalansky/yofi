# Pop
The one shell for every pop: optional kicker, title, the photo or art it is about, one line, one main button and one link.

Anatomy, top to bottom
1. `y-pop__kicker` (optional): 1–4 words in capitals saying where this comes from ("WHILE YOU WERE AWAY").
2. `y-pop__title`: 2–4 words. Info pops use the plain title in ink. Win moments use the `y-ribbon` banner for the title and may add the fair accents (tilted `y-frame`, `y-rays`, `y-spark`, `y-tag`).
3. `y-pop__photo`: the player's photo, or one piece of art. Badges such as the shield sit on it.
4. `y-pop__line`: one line, whose photo plus what they get ("**Luna** is protected from the next raid.").
5. One `y-btn` and at most one `y-link`.

Rules
- One pop at a time. On the Vote screen pops wait 3 votes after the last one, in this order: raid news, level-up, shield, Lucky Box, card pack.
- No pop opens over a game tile, a game or another pop.
- Tapping outside closes it and never triggers the link.
- `y-pop--win` only for real wins: glow-up, level reached, shield won, raid won, prize.
- The consumer provides the dim backdrop (`rgba(11,20,40,.7)`) and the photo.
