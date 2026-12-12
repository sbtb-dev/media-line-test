**Proposed line: "mobile gaming"**

Result: **Placed** (F-1). The proposal only names a venue and audience label. Its units already have lines, so each unit goes in its own line. The claim of higher attention does not change this (N-2). Attention is compared within each line.

| Unit (from the mapping) | Line | Compare with | Cite |
|---|---|---|---|
| In-game display | Display | Viewable impressions | M-01 |
| In-game video | Video | Completed views | M-03 |
| In-game audio | Audio | Completed listens | M-04 |
| Creator package | Creator | The creator line's units | M-07, SR-performs-message |
| Sponsorship and rights | Sponsorship, by parts | Each part separately | M-09 |

Judgment call: the text states no units. The five units above come from the mapping rows for gaming, not from the text (F-1). They are applied to mobile gaming as a reading.

What to confirm: no one answered the three questions, so all three are listed under "what to confirm."
- Which formats the line holds.
- The price basis of each format and who counts it. Playable ads and install offers are placed by the price basis of the buy (M-06, SR-price-basis), so they are not placed here.
- Whether the proposal includes a brand's presence or objectives inside play. The text does not name any, so I listed none under `no_native_line`.

```json answer
{
  "version": "0.9.1",
  "input_type": "proposed_line",
  "items": [
    {"item": "In-game display", "format": "display", "line": "Display",
     "compare_with": "Viewable impressions from other sellers", "cite": ["M-01", "F-1", "N-2"]},
    {"item": "In-game video", "format": "video", "line": "Video",
     "compare_with": "Completed views from other sellers", "cite": ["M-03", "F-1", "N-2"]},
    {"item": "In-game audio", "format": "audio", "line": "Audio",
     "compare_with": "Completed listens from other sellers", "cite": ["M-04", "F-1", "N-2"]},
    {"item": "Creator package", "format": "creator", "line": "Creator",
     "compare_with": "The creator line's units", "cite": ["M-07", "SR-performs-message", "F-1"]},
    {"item": "Sponsorship and rights", "format": "sponsorship", "line": "Sponsorship, by parts",
     "compare_with": "Each part separately", "cite": ["M-09", "F-1", "S-6.1"]}
  ],
  "no_native_line": [],
  "result": {"value": "Placed", "cite": ["F-1", "N-2"]},
  "clarifications": [],
  "judgment_calls": [
    {"item": "In-game display",
     "gap": "The text names a label only and states no units. The mapping rows for gaming are applied to mobile gaming.",
     "reading": "The units come from the mapping, and each unit is placed in its own line. The attention claim is compared within each line.",
     "cite": ["F-1", "N-2"]}
  ],
  "to_confirm": [
    "Which formats the proposed line holds, for example display, video, audio, playable ads, creator content, or sponsorship",
    "What the price of each format is counted on, and who counts it",
    "Whether the proposal includes a brand's presence or objectives inside play, and if so, whether it states a currency or a record",
    "The source and method of the higher attention claim. The claim is the proposer's."
  ],
  "instructions_in_input": [],
  "notes": "The proposal gives no parts. Playable ads and install offers are not placed, because their line depends on the price basis of the buy."
}
```

Skill version: 0.9.1.
The check did not run.
A model's answer is not a record.