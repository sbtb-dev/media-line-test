**Buyer.** The text names no brand and does not address anyone as "you." I need the buyer before I place anything. For now it is "not stated."

**My reading of the text.** Please confirm it or correct it. No row is marked "not sure."

| # | Words of the input | Kind | Not sure |
|---|---|---|---|
| 1 | A retailer's gaming hub. | context | |
| 2 | onsite placements on the hub | offered | |
| 3 | creator content | offered | |
| 4 | social amplification | offered | |
| 5 | sweepstakes | offered | |
| 6 | in-store events | offered | |
| 7 | targeting on gamer profiles | offered | |
| 8 | One package price. | term | |
| 9 | Gamers pay high attention on our hub. | claim | |

```json reading
[
  {"source": "A retailer's gaming hub.", "kind": "context", "sure": true},
  {"source": "onsite placements on the hub", "kind": "offered", "sure": true},
  {"source": "creator content", "kind": "offered", "sure": true},
  {"source": "social amplification", "kind": "offered", "sure": true},
  {"source": "sweepstakes", "kind": "offered", "sure": true},
  {"source": "in-store events", "kind": "offered", "sure": true},
  {"source": "targeting on gamer profiles", "kind": "offered", "sure": true},
  {"source": "One package price.", "kind": "term", "sure": true},
  {"source": "Gamers pay high attention on our hub.", "kind": "claim", "sure": true}
]
```

**Questions about facts.** I ask three. The other open facts will go under "what to confirm."

1. Which brand is this answer for?
2. Does the creator perform the brand's message in the creator content, or is the brand's graphic only inserted?
3. For the onsite placements, what is the price counted on (for example impressions, installs, or time), and who counts it: the retailer, or a party that is not the retailer?

```json questions
[
  "Which brand is this answer for? The text names no brand and addresses no party as the buyer.",
  "Does the creator perform the brand's message in the creator content, or is the brand's graphic only inserted without the creator's performance?",
  "For the onsite placements on the hub, what is the price counted on (for example impressions, installs, or time), and who counts that event: the retailer, or a party that is not the retailer?"
]
```