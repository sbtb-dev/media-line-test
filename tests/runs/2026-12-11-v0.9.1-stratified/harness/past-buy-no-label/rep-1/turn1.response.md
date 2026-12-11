**Buyer:** the brand this offer is addressed to ("your brand"). The text names no other payer for the banner.

**My reading of the text**

| Words of the input | Kind | Not sure? |
|---|---|---|
| This offer is for your brand. | context | no |
| We run a mobile puzzle game. | context | no |
| You can have a display banner on the home screen of the game. | offered | no |
| Northwind Cereal put rewarded video between our levels last summer, and its repeat visits rose by a fifth. | past_buy | no |
| Players love the game. | claim | no |

Please confirm this reading or correct it. You can change the kind of a row, split a row, or merge rows. I do not take a line from you. I place each part from the seller's text.

```json reading
[
  {"source": "This offer is for your brand.", "kind": "context", "sure": true},
  {"source": "We run a mobile puzzle game.", "kind": "context", "sure": true},
  {"source": "You can have a display banner on the home screen of the game.", "kind": "offered", "sure": true},
  {"source": "Northwind Cereal put rewarded video between our levels last summer, and its repeat visits rose by a fifth.", "kind": "past_buy", "sure": true},
  {"source": "Players love the game.", "kind": "claim", "sure": true}
]
```

```json questions
[
  "What is the display banner on the home screen priced on (for example viewable impressions, time on screen, or something else)?",
  "Who counts the event that the banner's price or claim rests on: the game's seller, another host, or a party that is not a host?"
]
```