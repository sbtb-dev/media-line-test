Here is my reading of the text. Please confirm it or correct it. The rows I am not sure of come first.

| Words of the input | Kind | Not sure |
|---|---|---|
| Your logo appears on a billboard inside the game | offered | yes |
| You commit to a media campaign to promote the launch | offered | yes |
| you get the right to use our game characters on your product packaging | offered | no |

The buyer is the brand addressed as "you". No other payer is named.

```json reading
[
  {"source": "Your logo appears on a billboard inside the game", "kind": "offered", "sure": false},
  {"source": "You commit to a media campaign to promote the launch", "kind": "offered", "sure": false},
  {"source": "you get the right to use our game characters on your product packaging", "kind": "offered", "sure": true}
]
```

```json questions
[
  "For the billboard inside the game: is it a standard ad creative in a slot, or a branded object that is part of the game's content? Also, what is the price counted on, and who counts it?",
  "For the media campaign: is it money committed to the seller before units are named, or is it the brand's own media given to the seller in exchange for the other parts?",
  "Who pays whom for the character license and for the billboard: does the brand pay the seller, or is the brand paid? Is it one payment or separate payments?"
]
```