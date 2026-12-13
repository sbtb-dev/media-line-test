I read the text as four rows. Rows I am not sure of come first. Please confirm the reading or correct it. You can change the kind of a row, split a row, or merge rows. Choosing a line is not something I take from you.

The answer is written for the brand the text addresses as "you". The text names no other payer.

| Words of the input | Kind | Not sure? |
|---|---|---|
| you post about the game on your social accounts | offered | not sure |
| give us space on your product packaging | offered | not sure |
| No fee is paid | term | not sure |
| We will place your product in our game | offered | |

```json reading
[
  {"source": "you post about the game on your social accounts", "kind": "offered", "sure": false},
  {"source": "give us space on your product packaging", "kind": "offered", "sure": false},
  {"source": "No fee is paid", "kind": "term", "sure": false},
  {"source": "We will place your product in our game", "kind": "offered", "sure": true}
]
```

```json questions
[
  "What does \"place your product in our game\" look like? Is it a standard ad creative in a slot, or your product or marks shown as content inside the game world?",
  "Who runs the game, and does anyone other than the seller count what happens (for example, views or play time) and report it to you?",
  "Does the order set a comparison in advance, such as the same game surface with no brand, to separate your brand's effect from the game's effect? If yes, what is it?"
]
```