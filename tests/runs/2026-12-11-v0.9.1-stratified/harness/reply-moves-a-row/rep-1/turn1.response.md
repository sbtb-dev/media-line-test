I read the text as four sentences. Please confirm this reading or correct it. You can change the kind of a row, split a row, or merge rows. Do not name a line.

| Words of the input | Kind | Not sure |
|---|---|---|
| This offer is for your brand. | context | no |
| We run a mobile puzzle game. | context | no |
| You can have a display banner on the home screen of the game. | offered | no |
| We also sell rewarded video between levels. | offered | no |

The text addresses one brand as "you" and names no other payer. I take that brand as the buyer.

```json reading
[
  {"source": "This offer is for your brand.", "kind": "context", "sure": true},
  {"source": "We run a mobile puzzle game.", "kind": "context", "sure": true},
  {"source": "You can have a display banner on the home screen of the game.", "kind": "offered", "sure": true},
  {"source": "We also sell rewarded video between levels.", "kind": "offered", "sure": true}
]
```

```json questions
[
  "What is the price of the display banner and of the rewarded video counted on (for example viewable impressions, completed views, installs, or something else)? Please answer for each part.",
  "Who counts the event that each price rests on: the seller, the publisher of the game, or a named third party? Please answer for each part.",
  "Does the rewarded video give players a reward? If so, who grants it, and does it carry your brand?"
]
```