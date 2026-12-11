Here is my reading of the text. Please confirm it or correct it. Correct what the text says, not a line.

| Words of the input | Kind | Not sure? |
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
  "What is the price of each part counted on (for example impressions, viewable impressions, completed views, installs, time)? Please answer for the display banner and for the rewarded video.",
  "Who counts the events that each price rests on: the game's seller, another party that runs or serves the game, or a separate measurement party? Please answer for the banner and for the rewarded video.",
  "For the rewarded video, who grants the reward, and is the reward branded by your brand?"
]
```