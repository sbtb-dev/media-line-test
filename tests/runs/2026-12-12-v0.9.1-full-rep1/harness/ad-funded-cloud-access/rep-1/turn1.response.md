I read this as an offer. Here is my reading of the text, before I place anything. The rows I am not sure of come first. Please confirm or correct each row's kind.

| Words of the input | Kind | Not sure? |
|---|---|---|
| A player watches a two-minute block of ads, then streams for one hour | offered | not sure |
| The ads run before the session and do not interrupt gameplay | term | not sure |
| The seller describes the unit in minutes of access | term | not sure |
| A console maker tests ad-supported cloud streaming | context | |

```json reading
[
  {"source": "A player watches a two-minute block of ads, then streams for one hour", "kind": "offered", "sure": false},
  {"source": "The ads run before the session and do not interrupt gameplay", "kind": "term", "sure": false},
  {"source": "The seller describes the unit in minutes of access", "kind": "term", "sure": false},
  {"source": "A console maker tests ad-supported cloud streaming", "kind": "context", "sure": true}
]
```

```json questions
[
  "The text names no brand as the buyer and addresses no party as \"you\". Which brand is this answer written for?",
  "Who counts the minutes of access that the unit is described in: the console maker, the game publisher, or a named party that is neither?",
  "Who grants the one hour of streaming that the player gets after the ads: the console maker, another host of the game, or the brand?"
]
```