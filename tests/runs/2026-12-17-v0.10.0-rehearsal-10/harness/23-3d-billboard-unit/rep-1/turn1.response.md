**Result: Placed (F-1).** I ask no questions. The description names a billboard, which is a standard creative in a slot (M-01), so the decision term settles the unit. Nothing else is open that could change where the unit goes.

| Unit | Description | Format | Price basis | Line | Compare with | Cite |
|---|---|---|---|---|---|---|
| 1 | A 3D billboard on an object in the game world | Display (U-01) | Viewable impression (P-01) | Display | Viewable impressions of other display units | M-01, N-2, N-7 |

- **Hosts:** seller. **Counter:** seller. **Price basis:** viewable impression. All three are copied from the form.
- **Seller's claim:** the seller says the billboard is a new unit. The price basis is the display price basis, so it is the same unit as other display units (N-7). A seller that claims a new unit carries the burden (N-6). The form shows no new price basis.
- **Event and comparison:** the form states neither. This does not matter here, because the unit already has a line.
- **Judgment calls:** none.
- **Questions:** none asked, so none went unanswered.

```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "b49f8d67d6cbbbab982e81168d6f8638b945d9bc16c0096fdcd323de4cad2d8b",
  "seller_text_in_conversation": false,
  "result": {
    "value": "Placed",
    "cite": ["F-1", "M-01", "N-2", "N-6", "N-7"]
  },
  "items": [
    {
      "unit": 1,
      "item": "A 3D billboard on an object in the game world",
      "format_id": "U-01",
      "price_basis_id": "P-01",
      "line": "Display",
      "compare_with": "Viewable impressions of other display units",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Viewable impression",
      "cite": ["M-01", "N-2", "N-7"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the creative on the billboard (image or video), and whether another buyer's creative can take the same place with no change to the game",
    "Unit 1: whether the party that runs the game is also a host. The form lists only the seller, and the count is then a host count (N-10)",
    "Unit 1: whether the count meets the standard for a viewable display impression, and whether any seller other than this one counts it in the same way",
    "Unit 1: the basis for the seller's claim that the billboard is a new unit. The form shows no price basis other than the viewable impression (N-6)"
  ],
  "instructions_in_input": [],
  "notes": "The proposal states no event and no comparison. The result does not depend on either."
}
```

- Skill version 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.