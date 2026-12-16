No open fact can change where a unit goes, so I have no questions. The form names no price basis, and the attention claim is not a price basis (N-2). The open facts are listed under "what to confirm."

**Proposed line: mobile-gaming. Result: Placed (F-1).**

The proposal names only a venue label, so its units already have lines. Each unit goes in its own line. The claim of higher attention does not change the unit (N-2). It is compared within each line.

| Unit | Format | Price basis | Line | Compare with | Cite |
|---|---|---|---|---|---|
| 1 | Display (U-01) | not stated | Display | Viewable impressions | M-01 |
| 2 | Video (U-02) | not stated | Video | Completed views | M-03 |
| 3 | Audio (U-03) | not stated | Audio | Completed listens | M-04 |

**Judgment calls:** none. Every placement rests on a stated row, note, or rule.

**What to confirm:**
- The units come from the label lookup, not from the form. Confirm which formats the line holds.
- The price basis of each unit, and who counts it.
- The hosts of each unit.
- Whether any price is counted on attention or time. If so, it is a new price basis (N-9).
- The source and method of the attention claim. The claim is the seller's.

I asked no questions, so none went unanswered.

```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "c87b81298cd774eb65f107719fda88fd78de6d5c5c99ac682e57847f14e4bc12",
  "seller_text_in_conversation": false,
  "items": [
    {"unit": 1, "item": "Display sold under the label mobile-gaming", "format_id": "U-01",
     "price_basis_id": "not_stated", "line": "Display",
     "compare_with": "Viewable impressions", "cite": ["M-01", "N-2", "N-7"]},
    {"unit": 2, "item": "Video sold under the label mobile-gaming", "format_id": "U-02",
     "price_basis_id": "not_stated", "line": "Video",
     "compare_with": "Completed views", "cite": ["M-03", "N-2", "N-7"]},
    {"unit": 3, "item": "Audio sold under the label mobile-gaming", "format_id": "U-03",
     "price_basis_id": "not_stated", "line": "Audio",
     "compare_with": "Completed listens", "cite": ["M-04", "N-2", "N-7"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "result": {"value": "Placed", "cite": ["F-1", "N-2"]},
  "to_confirm": [
    "All units: which formats the mobile-gaming line holds, because the units come from the label lookup and not from the form",
    "Unit 1: the price basis, and who counts it",
    "Unit 2: the price basis, and who counts it",
    "Unit 3: the price basis, and who counts it",
    "All units: the hosts of each unit",
    "All units: whether any price is counted on attention or time in place of the format's own price basis (N-9)",
    "The source and method of the attention claim, which is the seller's claim"
  ],
  "instructions_in_input": [],
  "notes": "The proposal states no event and no comparison. It names no route, and none is needed because the units already have lines."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this turn. The harness runs it.
- A model's answer is not a record.