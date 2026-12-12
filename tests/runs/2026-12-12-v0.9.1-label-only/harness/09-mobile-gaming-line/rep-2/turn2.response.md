```json answer
{
  "version": "0.9.1",
  "input_type": "proposed_line",
  "items": [
    {"item": "In-game display units in mobile games", "format": "display",
     "line": "Display", "compare_with": "Viewable impressions, against other sellers' display units",
     "cite": ["M-01", "F-1", "N-2"]},
    {"item": "In-game video units in mobile games", "format": "video",
     "line": "Video", "compare_with": "Completed views, against other sellers' video units",
     "cite": ["M-03", "F-1", "N-2"]},
    {"item": "In-game audio units in mobile games", "format": "audio",
     "line": "Audio", "compare_with": "Completed listens, against other sellers' audio units",
     "cite": ["M-04", "F-1", "N-2"]},
    {"item": "Playable ads in mobile games", "format": "playable",
     "unplaced": true,
     "reason": "The price basis of the buy is not stated. It decides whether the unit is display, video, or performance.",
     "hosts": ["not stated"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-06", "SR-price-basis"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "clarifications": [],
  "result": {"value": "Placed", "cite": ["F-1", "N-2", "N-6"]},
  "judgment_calls": [
    {"item": "In-game display units in mobile games",
     "gap": "The proposal names only a venue label and no formats. The units were taken from the mapping.",
     "reading": "A line named for a venue holds units that already have lines. The display unit is placed by M-01.",
     "cite": ["F-1", "M-01", "N-2"]},
    {"item": "In-game video units in mobile games",
     "gap": "The proposal names no formats. The units were taken from the mapping.",
     "reading": "The video unit is placed in its own line by M-03.",
     "cite": ["F-1", "M-03", "N-2"]},
    {"item": "In-game audio units in mobile games",
     "gap": "The proposal names no formats. The units were taken from the mapping.",
     "reading": "The audio unit is placed in its own line by M-04.",
     "cite": ["F-1", "M-04", "N-2"]},
    {"item": "Playable ads in mobile games",
     "gap": "The proposal does not say whether the line holds playables or what their price is counted on.",
     "reading": "The unit is unplaced until the price basis is confirmed.",
     "cite": ["M-06", "SR-price-basis"]}
  ],
  "to_confirm": [
    "Which formats or units the mobile-gaming line holds (display, video, audio, playables, install offers, or a brand's presence or objectives inside play)",
    "Whether the price of any unit is counted on attention or time in place of the format's own price basis. If so, the format and the price basis differ (N-9), and the unit goes to step F-2.",
    "Whether the price basis of any playable is installs, impressions, or completed plays",
    "Whether any unit is an install offer or another outcome on the buyer's side, and who counts it. The counter must be none of the hosts (N-5, N-10).",
    "Whether the proposal states a currency or a record, and who counts or verifies it",
    "The hosts of the venues, and who counts each event that a price or a claim rests on"
  ],
  "instructions_in_input": [],
  "notes": "The attention claim is the proposer's claim. Attention is a property of the delivery and is compared within each unit's own line (N-2). It does not make a new unit. No question was answered, so all are under what to confirm."
}
```

**Result: Placed (F-1).** A line named for a venue holds units that already have lines. The attention claim does not change this (N-2). Display, video, and audio go in their own lines. Playables are unplaced until the price basis is confirmed. All questions are open under "what to confirm."

Skill version: 0.9.1. The check did not run. The harness runs it. The answer was not compared with a proposed reading. A model's answer is not a record.