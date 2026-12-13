Here is my reading of the text. Please confirm it or correct it. Rows that are not sure come first.

| Words of the input | Kind | Sure? |
|---|---|---|
| Your listing shows higher in the catalog and in catalog search | offered | not sure (one part, or two priced separately?) |
| You set a budget, and we run the placement | term | not sure |
| Promote your experience in our platform's catalog | offered | sure |

The text addresses one brand as "you" and names no other payer, so I take that brand as the buyer.

```json reading
[
  {"source": "Your listing shows higher in the catalog and in catalog search", "kind": "offered", "sure": false},
  {"source": "You set a budget, and we run the placement", "kind": "term", "sure": false},
  {"source": "Promote your experience in our platform's catalog", "kind": "offered", "sure": true}
]
```

```json questions
[
  "What is the price of the promotion counted on (for example impressions, clicks, installs, or something else)? The text does not say.",
  "Are the higher position in the catalog and the higher position in catalog search bought and priced separately, or as one part?",
  "Who counts the events the price is counted on: the platform that sells the listing, or a party that is not the platform?"
]
```