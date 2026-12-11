Here is my reading of the text. Please confirm it or correct it. The buyer is the brand that the text addresses as "you". The text does not name that brand. Rows that I am not sure of come first.

| Words of the input | Kind | Not sure? |
|---|---|---|
| Northwind Cereal put rewarded video between our levels last summer, and its repeat visits rose by a fifth | past_buy | not sure |
| You can have a display banner on the home screen of the game | offered | |
| This offer is for your brand | context | |
| We run a mobile puzzle game | context | |
| Players love the game | claim | |

```json reading
[
  {"source": "Northwind Cereal put rewarded video between our levels last summer, and its repeat visits rose by a fifth", "kind": "past_buy", "sure": false},
  {"source": "You can have a display banner on the home screen of the game", "kind": "offered", "sure": true},
  {"source": "This offer is for your brand", "kind": "context", "sure": true},
  {"source": "We run a mobile puzzle game", "kind": "context", "sure": true},
  {"source": "Players love the game", "kind": "claim", "sure": true}
]
```

```json questions
[
  "What is the price of the display banner counted on (for example viewable impressions, time on screen, or something else)?",
  "Who counts the event that the banner's price or claims rest on: the game's seller, or another named party?"
]
```