Here is my reading of the text before I place anything. Please confirm it or correct it. A correction can change the kind of a row, split a row, or merge rows. It cannot name a line.

The buyer is your brand. The text addresses your company as "you" and names no other party that pays. The publisher is the payer of the fee.

| Words of the input | Kind | Sure? |
|---|---|---|
| We will pay your company a fee to show your brand marks in our game. | offered | not sure |
| We are a game publisher. | context | sure |

I am not sure of the first row. It reads as money paid to the brand, which is outside the test. It could also hold a separate thing that your brand pays for.

```json reading
[
  {"source": "We will pay your company a fee to show your brand marks in our game", "kind": "offered", "sure": false},
  {"source": "We are a game publisher.", "kind": "context", "sure": true}
]
```

```json questions
[
  "Does your brand pay the publisher anything for this, such as a build, media given in exchange, or a fee for the placement itself? Or is the publisher's fee the only payment?"
]
```