I read the offer as follows. Please confirm it or correct it. The buyer is the brand the text addresses as "you". No other party pays, so I did not ask about the buyer.

| Words of the input | Kind | Not sure? |
|---|---|---|
| "You can have a display banner on the home screen of the game." | offered | no |
| "We also sell rewarded video between levels." | offered | no |
| "This offer is for your brand." | context | no |
| "We run a mobile puzzle game." | context | no |

```json reading
[
  {"source": "You can have a display banner on the home screen of the game.", "kind": "offered", "sure": true},
  {"source": "We also sell rewarded video between levels.", "kind": "offered", "sure": true},
  {"source": "This offer is for your brand.", "kind": "context", "sure": true},
  {"source": "We run a mobile puzzle game.", "kind": "context", "sure": true}
]
```

```json questions
[
  "What is the price counted on for the banner and for the rewarded video (for example viewable impressions, completed views, installs, or time)?",
  "Who counts the event that the price rests on for each part, and does any party other than the seller serve ads in or run the game?",
  "Does the rewarded video give a reward, and if so, who grants it and is it branded by your brand?"
]
```