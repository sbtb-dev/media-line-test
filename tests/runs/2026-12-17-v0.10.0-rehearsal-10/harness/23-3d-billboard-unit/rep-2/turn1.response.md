The unit is placed in Display (F-1). I asked no questions. The description names a billboard, and a billboard is a standard creative in a slot. Its price basis is the viewable impression, which is Display's own price basis.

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
      "compare_with": "Other display units, on viewable impressions",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Viewable impression",
      "cite": ["M-01", "N-2", "N-6", "N-7", "F-1"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "result": {
    "value": "Placed",
    "cite": ["F-1", "N-2", "N-7"]
  },
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the creative on the billboard, and whether another buyer's creative can take the same place with no change to the game (the swap test)",
    "Unit 1: whether the party that runs the game is also a host. The form lists only the seller.",
    "Unit 1: whether the viewable-impression count follows the display definition (the pixel share and the time), or a different event",
    "Unit 1: whether a party that is none of the hosts counts or audits the impressions",
    "The seller's claim that the billboard is a new unit: the seller must show a change in the price basis (N-6). The form states none."
  ],
  "instructions_in_input": [],
  "notes": "The form claims a new unit. The venue does not change the format, and the price basis is the display price basis, so the unit is the same unit as in display (N-2, N-7). The form states no event and no comparison, and none is needed for a placed unit."
}
```

**Result: Placed (F-1).**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1. A 3D billboard on an object in the game world | Display | Other display units, on viewable impressions | M-01, N-2, N-6, N-7, F-1 |

- **Hosts, counter, price basis:** the hosts are "seller", the counter is "seller", and the price basis is "Viewable impression". I copied these from the form.
- **No new line:** a new venue does not change the format, and it changes the unit only if it changes the price basis. The form does not claim a different price basis.
- **Burden:** the seller says the billboard is a new unit. The seller must show a change in the price basis (N-6), and the form shows none.
- **Judgment calls:** none.
- **Questions:** I asked none. Nothing left open could change the placement.
- **What to confirm:**
  - The format of the creative and the swap test.
  - Whether the game's publisher is also a host.
  - Whether the count follows the display definition.
  - Whether a party that is none of the hosts counts or audits the impressions.
  - The seller's claim of a new unit.

Skill version: 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this message. The harness runs it. A model's answer is not a record.