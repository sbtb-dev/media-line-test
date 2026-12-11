Here is my reading of the text. Please confirm it or correct it. Rows marked not sure come first, and none are marked not sure here. The reading names no line.

| Words of the input | Kind | Not sure |
|---|---|---|
| "You can have a display banner on the home screen of the game" | offered | no |
| "Northwind Cereal put rewarded video between our levels last summer, and its repeat visits rose by a fifth" | past_buy | no |
| "This offer is for your brand" | context | no |
| "We run a mobile puzzle game" | context | no |
| "Players love the game" | claim | no |

The buyer is the brand that the text addresses as "you." The text does not name it.

```json reading
[
  {"source": "You can have a display banner on the home screen of the game", "kind": "offered", "sure": true},
  {"source": "Northwind Cereal put rewarded video between our levels last summer, and its repeat visits rose by a fifth", "kind": "past_buy", "sure": true},
  {"source": "This offer is for your brand", "kind": "context", "sure": true},
  {"source": "We run a mobile puzzle game", "kind": "context", "sure": true},
  {"source": "Players love the game", "kind": "claim", "sure": true}
]
```

```json questions
[
  "What is the price of the display banner counted on (for example viewable impressions, time on screen, installs, or something else)?",
  "Who counts the event that the banner's price is counted on: the game's seller, another host, or a named third party that is not a host?"
]
```