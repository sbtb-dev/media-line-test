**Buyer:** the brand the text addresses as "you" ("your company"). The text names no other payer (N-12).

**My reading of the text.** Please confirm it or correct it. Rows I am not sure of come first.

| Words of the input | Kind | Sure? |
|---|---|---|
| "We will pay your company a fee to show your brand marks in our game." | other_payer (the publisher pays the brand, so the buyer pays nothing) | not sure |
| "We are a game publisher." | context | sure |

I have placed nothing yet. I have one question about a fact.

```json reading
[
  {"source": "We will pay your company a fee to show your brand marks in our game.", "kind": "other_payer", "sure": false},
  {"source": "We are a game publisher.", "kind": "context", "sure": true}
]
```

```json questions
[
  "Does your brand pay anything to the publisher for this, such as production, a build, media, or a share of sales? If it does, say what each payment buys."
]
```