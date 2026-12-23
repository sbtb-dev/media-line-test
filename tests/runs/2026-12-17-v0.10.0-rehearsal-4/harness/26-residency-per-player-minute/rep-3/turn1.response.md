**Buyer:** not stated.

| Part | Content |
|---|---|
| 1. What it is | Unit 1 is one sign in a dockside district of the game world, with one flat design that the buyer supplies. Format: display (U-01), read from the description, since the form gives none. The price is counted on player-minutes. |
| 2. Where it goes | Unplaced. The price basis is not the display price basis, so the unit is not the same unit (N-7). Under N-9 it claims a new price basis, and it needs a currency or a record. Hosts: seller. Counter: seller. The counter is a host, so the count is a host count. The form states no comparison. |
| 3. No native line | None. The unit is read as a standard creative in a slot, not as a brand's presence inside play (judgment call). |
| 4. To confirm | See `to_confirm` in the answer. |
| 5. Judgment calls | Unit 1: the sign is read as a standard creative in a slot. |
| 6. Not bought | None. |

No question needed to be asked. No open fact could change where the unit goes.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "716011bd76de7de90f8ff74ec46c1995fb912ce46ff3565380c288c082aaf4c6",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "One sign in a dockside district, billed per player-minute",
      "format_id": "U-01",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The price is counted on player-minutes, not on the display price basis. The unit is not the same unit as other display units, so the first sentence of the rule does not place it. It needs a currency or a record. The counter is the seller, which is a host, and the form states no comparison.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Player-minutes",
      "cite": ["M-01", "N-2", "N-6", "N-7", "N-9", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not say that the sign is a standard creative in a slot.",
      "reading": "It is one: a single flat design on a sign in the world. The format is display, not a brand's presence inside play. The price basis is checked apart, under N-9.",
      "cite": ["M-01", "M-27", "N-9"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand (N-12)",
    "Unit 1: whether the seller also counts viewable impressions of the sign, which is the display price basis",
    "Unit 1: whether the sign is a standard creative in a slot",
    "Unit 1: whether the party that runs the game is a host. The form lists only the seller as host, and the sign is in the world of a game",
    "Unit 1: whether any other seller can count a player-minute the same way. The form says 'not stated' (C-3.1)",
    "Unit 1: whether the buyer's team can run a check of the method, and whether any party that is not a host counts the minutes",
    "Unit 1: the terms of the floor and cap on billable minutes, and the extension below the floor, which are compared within the line"
  ],
  "instructions_in_input": [],
  "notes": "The form states neither a currency nor a record for the player-minute. No price, recommendation, or ranking is given."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run here. The harness runs it.
- A model's answer is not a record.