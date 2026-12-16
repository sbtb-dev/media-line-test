```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "e50ecc95d8c3f128569d70c4448d322a94b829dd308ad2247c7c5fec16d2cc01",
  "seller_text_in_conversation": false,
  "result": {
    "value": "Placed",
    "cite": ["F-1", "N-2", "N-7"]
  },
  "items": [
    {"unit": 1, "item": "Display units in games", "format_id": "U-01",
     "price_basis_id": "not_stated", "line": "Display",
     "compare_with": "Viewable impressions, against other display units", "cite": ["M-01", "N-2", "N-7", "F-1"]},
    {"unit": 2, "item": "Video units in games", "format_id": "U-02",
     "price_basis_id": "not_stated", "line": "Video",
     "compare_with": "Completed views, against other video units", "cite": ["M-03", "N-2", "N-7", "F-1"]},
    {"unit": 3, "item": "Audio units in games", "format_id": "U-03",
     "price_basis_id": "not_stated", "line": "Audio",
     "compare_with": "Completed listens, against other audio units", "cite": ["M-04", "N-2", "N-7", "F-1"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "judgment_calls": [
    {"unit": "all",
     "gap": "The form does not say what the price of each unit is counted on. It says only that an attention score from an accredited vendor earns a premium.",
     "reading": "The attention score and its premium are a property of the delivery and a deal term. They are compared within each line and do not change the unit. The price basis stays 'not stated', so N-9 is not applied.",
     "cite": ["N-2", "N-7", "F-1"]}
  ],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: what the price is counted on (the display price basis, the attention score, or another measure), and who counts it",
    "Unit 2: what the price is counted on (the video price basis, the attention score, or another measure), and who counts it",
    "Unit 3: what the price is counted on (the audio price basis, the attention score, or another measure), and who counts it",
    "If the price itself is counted on the attention score and not on the format's own price basis, the unit has a new price basis (N-9). It then needs a currency or a record.",
    "The hosts of the venue for each unit, and who counts each event that a price or a claim rests on",
    "Whether the premium for a higher attention score is only a deal term on the format's own price basis",
    "The source and method of the attention score, and who counts it. The claim is the seller's.",
    "Which formats the 'gaming attention' line holds, beyond display, video, and audio"
  ],
  "instructions_in_input": [],
  "notes": "The proposal names a label and an attention claim. Its units already have lines, so each is placed in its own line. A claim of higher attention does not change this (N-2)."
}
```

**Summary.** The result is Placed (F-1). The three units go to Display, Video, and Audio, and each is compared with the same unit from other sellers. The attention score and its premium are compared inside each line. I asked three questions about the price basis. None got an answer, so they are under "what to confirm," and the price basis stays "not stated." I used no line name from the form as a fact.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.