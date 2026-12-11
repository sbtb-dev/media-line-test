I read the text as follows. Rows I am not sure of come first. Please confirm the reading or correct it. You can change a row's kind, split it, or merge rows.

| Words of the input | Kind | Sure? |
|---|---|---|
| "Our retail network reaches gamers beyond our own site" | claim | not sure |
| "targeted with our first-party gaming audience data" | offered | not sure |
| "display banners" | offered | sure |
| "video spots on other sites and apps" | offered | sure |
| "Priced on viewable impressions for display and completed views for video" | term | sure |

```json reading
[
  {"source": "Our retail network reaches gamers beyond our own site", "kind": "claim", "sure": false},
  {"source": "targeted with our first-party gaming audience data", "kind": "offered", "sure": false},
  {"source": "display banners", "kind": "offered", "sure": true},
  {"source": "video spots on other sites and apps", "kind": "offered", "sure": true},
  {"source": "Priced on viewable impressions for display and completed views for video", "kind": "term", "sure": true}
]
```

```json questions
[
  "The text names no brand as the buyer. Which brand is this answer written for?",
  "Who counts the viewable impressions and the completed views: the seller, the sites and apps that carry the ads, or a named third party?",
  "Are the display banners and the video spots sold as two separate payments, or as one package at one price?"
]
```