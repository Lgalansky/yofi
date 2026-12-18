# Button
One button style in three colours, where the colour says what tapping it costs.

| Variant | Class | Use for | Never for |
|---|---|---|---|
| Free (glossy royal blue) | `y-btn y-btn--free` | Voting, navigation, Collect, Move, Raid (free raids) | Anything that spends coins or cash |
| Coins | `y-btn y-btn--coin` | Touch-ups, Daily Cup, anything paid in coins | Cash |
| Cash | `y-btn y-btn--cash` | Cash entries, Photo Duel, Finals, deposits | Coins or free actions |
| Secondary | `y-link` | The second action: Later, Move shield, Not now | A primary action |

Rules
- Every button is glossy and uses Fraunces 900 (25px; 19px for `y-btn--sm`), signed off Dec 18.
- A price sits inside the button: "Play · $2", or the label then a divider and the coin price (`y-price`). Never loose text beside it.
- Top-of-Vote cards show no price on the button ("Improve", "Collect"); the price shows on the next screen.
- Labels start with a verb and are at most 3 words.
- At most one main button and one `y-link` per pop or card.
- The consumer provides the label and the click handler.
