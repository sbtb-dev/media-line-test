The proposal names one unit, a 3D billboard on an object in the game world, priced on viewable impressions. A billboard is a standard creative in a slot (the swap test in the decision terms), so the first sentence of the rule places it in Display (M-01). The seller says the billboard is a new unit, but the price basis is the display price basis, so it is the same unit (N-6, N-7). The seller's claim that the count follows the in-game measurement guidelines reads as an adaptation of that price basis, not a new event (N-8). The result is Placed (F-1), and I asked no questions because no open fact can change the placement.

```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "b49f8d67d6cbbbab982e81168d6f8638b945d9bc16c0096fdcd323de4cad2d8b",
  "seller_text_in_conversation": false,
  "items": [
    {
      "unit": 1,
      "item": "A 3D billboard on an object in the game world",
      "format_id": "U-01",
      "price_basis_id": "P-01",
      "line": "Display",
      "compare_with": "Other display units priced on viewable impressions",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Viewable impression",
      "cite": ["M-01", "N-2", "N-6", "N-7", "N-8", "F-1"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "judgment_calls": [],
  "clarifications": [],
  "result": {
    "value": "Placed",
    "cite": ["F-1", "M-01"]
  },
  "to_confirm": [
    "Unit 1: that another buyer's creative can take the same place with no change to the game (the form does not state the slot)",
    "Unit 1: whether the game's publisher or another party also runs the venue and is a host. The form lists only the seller.",
    "Unit 1: what the seller counts as a viewable impression, and whether it keeps each threshold of the display price basis (the form says only that the count follows the published in-game measurement guidelines)",
    "Unit 1: whether a party that is none of the hosts counts the impressions. The form names the seller as the counter.",
    "Unit 1: what the seller says makes the billboard a different unit. The form states no event and no comparison, and none was needed for this placement.",
    "The terms of the unit, such as length, floor, and guarantee. The form states none."
  ],
  "instructions_in_input": [],
  "notes": "The seller's claim that the billboard is a new unit is a claim. The seller carries the burden to show a different price basis (N-6). The form shows the display price basis."
}
```

**Result:** Placed, in Display. Compare with other display units priced on viewable impressions. No questions were asked, so none went unanswered. The open facts are under `to_confirm`.

- Skill version 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.