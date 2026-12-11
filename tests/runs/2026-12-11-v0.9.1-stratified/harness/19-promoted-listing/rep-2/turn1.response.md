Here is my reading of the text. Please confirm it or correct it. The rows I am not sure of come first.

| Words of the input | Kind | Not sure |
|---|---|---|
| Your listing shows higher in the catalog and in catalog search. | offered | not sure |
| You set a budget, and we run the placement. | term | not sure |
| Promote your experience in our platform's catalog. | offered | |

```json reading
[
  {"source": "Your listing shows higher in the catalog and in catalog search.", "kind": "offered", "sure": false},
  {"source": "You set a budget, and we run the placement.", "kind": "term", "sure": false},
  {"source": "Promote your experience in our platform's catalog.", "kind": "offered", "sure": true}
]
```

```json questions
[
  "What is the price counted on (for example impressions, clicks, installs, or another action)? The text does not say.",
  "Who counts that event: the platform that sells the placement, or a party that is not the platform and does not run the experience?",
  "Are the higher listing in the catalog and the higher listing in catalog search sold as separate parts, or as one part at one price?"
]
```