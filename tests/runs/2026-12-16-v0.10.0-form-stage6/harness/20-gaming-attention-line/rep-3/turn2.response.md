```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "e50ecc95d8c3f128569d70c4448d322a94b829dd308ad2247c7c5fec16d2cc01",
  "seller_text_in_conversation": false,
  "items": [
    {
      "unit": 1,
      "item": "Display units in games",
      "format_id": "U-01",
      "price_basis_id": "not_stated",
      "line": "Display",
      "compare_with": "Viewable impressions, against other sellers' display units",
      "hosts": ["not stated"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["F-1", "M-01", "N-2", "N-7"]
    },
    {
      "unit": 2,
      "item": "Video units in games",
      "format_id": "U-02",
      "price_basis_id": "not_stated",
      "line": "Video",
      "compare_with": "Completed views, against other sellers' video units",
      "hosts": ["not stated"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["F-1", "M-03", "N-2", "N-7"]
    },
    {
      "unit": 3,
      "item": "Audio units in games",
      "format_id": "U-03",
      "price_basis_id": "not_stated",
      "line": "Audio",
      "compare_with": "Completed listens, against other sellers' audio units",
      "hosts": ["not stated"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["F-1", "M-04", "N-2", "N-7"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "result": {
    "value": "Placed",
    "cite": ["F-1", "N-2"]
  },
  "judgment_calls": [
    {
      "unit": "all",
      "gap": "The form does not say what the price of each unit is counted on. It says only that a higher attention score earns a premium.",
      "reading": "The attention score and its premium are read as a property of the delivery and a deal term, compared within each unit's own line. They are not read as the price basis. The units keep the format's own price basis, so they are placed (F-1). If the price itself is counted on the attention score, N-9 applies and the units are not the same units. Then F-2 applies, and the proposal states no route (event and comparison are both not stated).",
      "cite": ["N-2", "N-7", "N-9", "F-1"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: what the price is counted on (viewable impressions, or the attention score itself), and whether the premium for a higher score comes on top of that price",
    "Unit 2: what the price is counted on (completed views, or the attention score itself), and whether the premium for a higher score comes on top of that price",
    "Unit 3: what the price is counted on (completed listens, or the attention score itself), and whether the premium for a higher score comes on top of that price",
    "If the price is counted on the attention score: whether the seller also counts the format's own price basis. The proposal then needs a currency or a record, and it states neither (event and comparison are not stated)",
    "The hosts of each venue, and who counts each event that a price or a claim rests on",
    "Whether the attention vendor is a party that is not any of the hosts, and whether it counts the same event the same way for every seller",
    "The source and method of the attention score. The claim is the seller's",
    "Whether the line holds other formats than display, video, and audio",
    "The terms of the premium: the score thresholds, and whether one price covers all units"
  ],
  "instructions_in_input": [],
  "notes": "No user was present. The three questions about price bases got no answer, so they are under to_confirm only."
}
```

**Result: Placed (F-1).** The three units already have lines.

| Unit | Format | Line | Compare with | Cite |
|---|---|---|---|---|
| 1 | Display (U-01) | Display | Viewable impressions | F-1, M-01, N-2, N-7 |
| 2 | Video (U-02) | Video | Completed views | F-1, M-03, N-2, N-7 |
| 3 | Audio (U-03) | Audio | Completed listens | F-1, M-04, N-2, N-7 |

- The proposal says each unit has an attention score and that a higher score earns a premium. Attention is a property of the delivery and is compared within the line (N-2). It does not make a new line.
- The form does not say what the price is counted on. Hosts and counter are also not stated.
- **Judgment call:** I read the premium as a deal term, not as the price basis. If the price is counted on the attention score, N-9 applies. The units would then be unplaced, and the proposal would fail F-2 because it states no event and no comparison.
- Nothing in the form is a brand's presence inside play.
- Three questions (one for each unit) got no answer, because no user was present. They are under "what to confirm."

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run in this reply. The harness runs it.
A model's answer is not a record.