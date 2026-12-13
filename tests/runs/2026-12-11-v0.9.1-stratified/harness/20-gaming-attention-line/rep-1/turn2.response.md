The proposal only names a venue label, "gaming," and adds an attention claim. It gets the result Placed (F-1). Each unit goes in its own existing line, and the attention score is compared within that line (N-2).

I read the premium as a term added on top of each format's own price basis, not as a new price basis. No one answered the three questions, so that reading is a judgment call, and the facts behind it are under `to_confirm`.

```json answer
{
  "version": "0.9.1",
  "input_type": "proposed_line",
  "items": [
    {"item": "In-game display units", "line": "Display",
     "compare_with": "Viewable impressions, in the display line",
     "cite": ["M-01", "N-2", "F-1"],
     "source": ["It holds display, video, and audio units in games"]},
    {"item": "In-game video units", "line": "Video",
     "compare_with": "Completed views, in the video line",
     "cite": ["M-03", "N-2", "F-1"],
     "source": ["It holds display, video, and audio units in games"]},
    {"item": "In-game audio units", "line": "Audio",
     "compare_with": "Completed listens, in the audio line",
     "cite": ["M-04", "N-2", "F-1"],
     "source": ["It holds display, video, and audio units in games"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "result": {"value": "Placed", "cite": ["F-1"]},
  "clarifications": [],
  "judgment_calls": [
    {"item": "In-game display units",
     "gap": "The text does not say whether the price is counted on the attention score or only gets a premium for it.",
     "reading": "The premium adds to the format's own price basis. The score is a property of the delivery and a term.",
     "cite": ["N-2", "N-9", "F-1"]},
    {"item": "In-game video units",
     "gap": "The text does not say whether the price is counted on the attention score or only gets a premium for it.",
     "reading": "The premium adds to the format's own price basis. The score is a property of the delivery and a term.",
     "cite": ["N-2", "N-9", "F-1"]},
    {"item": "In-game audio units",
     "gap": "The text does not say whether the price is counted on the attention score or only gets a premium for it.",
     "reading": "The premium adds to the format's own price basis. The score is a property of the delivery and a term.",
     "cite": ["N-2", "N-9", "F-1"]}
  ],
  "to_confirm": [
    "Whether the price of each unit is counted on its own format's price basis, with the attention score only adding a premium, or whether the price itself is counted on the attention score. If it is counted on the score, the unit is not the same unit (N-9), and the proposal goes to F-2 and needs a currency or a record.",
    "Who counts the attention score, and whether that vendor is independent of every host of the game: the seller, the game's publisher, and any overlay or app seller.",
    "Whether every seller counts the same defined attention event the same way.",
    "The price basis and the unit of each format: display, video, and audio.",
    "Whether the proposal writes conditions in the order before the buy: a comparison with the same venue and no brand, read on everyone the buy reached, with a verifier.",
    "Whether any brand presence or objective inside play is part of the proposal. The text does not name one, so none is listed.",
    "The source and method of the attention score and of the word 'accredited'. These are the proposer's claims."
  ],
  "instructions_in_input": [],
  "notes": "The attention claim does not change the placement (N-2). It is compared inside each line. The answer gives no price, no recommendation, and no ranking."
}
```

- Version: 0.9.1.
- The check did not run in this turn. The harness runs it.
- A model's answer is not a record.