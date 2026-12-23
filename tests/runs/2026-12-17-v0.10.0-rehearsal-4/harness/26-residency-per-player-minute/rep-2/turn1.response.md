Buyer: not stated.

I asked no questions. The only open facts are the buyer and whether the same count is available from other sellers. Neither changes where the unit goes.

| Part | Content |
|---|---|
| 1. What it is | Unit 1: one sign in a dockside district, with one flat design from the buyer. Format: display (U-01), read from M-01 (see the judgment call). Price basis: player-minutes. Hosts: seller. Counter: seller. Payer: buyer, with money. Status: offered now. |
| 2. Where it goes | Unplaced. The format is display, but its own price basis is viewable impressions. The price here is counted on player-minutes, so it is not the same unit (N-7, N-9). The first sentence of the rule does not place it. The count is made by a host, so no currency route is stated. The form also states no comparison, so no record route is stated. |
| 3. No native line | Nothing. The sign is read as a standard creative in a slot, not as a brand's presence inside play (M-27). |
| 4. To confirm | See the list below. |
| 5. Judgment calls | One: the sign is read as a standard creative in a slot (M-01, M-27). |
| 6. Not bought by this buyer | None. |

**To confirm**
- The buyer.
- Whether the seller also counts viewable impressions for the sign.
- Whether the sign is a standard creative in a slot, and its exact format.
- Whether another party runs the game and is a host. The description says "the world of the game," but the form lists only the seller.
- Whether any other seller can count a player-minute the same way (`same_count` is not stated).
- The terms: the floor, the cap, and the free extension below the floor. Compare them within the line once the unit is placed.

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
      "reason": "The format is display, whose own price basis is viewable impressions. The price is counted on player-minutes, which is a different price basis. The unit is not the same unit, so the first sentence of the rule does not place it. The counter is a host, and no comparison is stated.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Player-minutes",
      "cite": ["M-01", "N-7", "N-9", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not state the format, and does not say whether the sign is a standard creative in a slot.",
      "reading": "The sign is a standard creative (one flat design) in a slot in the world. The format is display, not a brand's presence inside play.",
      "cite": ["M-01", "M-27"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name one",
    "Unit 1: whether the seller also counts viewable impressions for the sign",
    "Unit 1: the exact format, and whether the sign is a standard creative in a slot",
    "Unit 1: whether another party runs the game and is a host that the form does not list",
    "Unit 1: whether any other seller can count a player-minute the same way",
    "Unit 1: the terms (floor, cap, and free extension below the floor), to compare within the line once the unit is placed"
  ],
  "instructions_in_input": [],
  "notes": "No price, recommendation, or ranking is given. The buyer's team checking the method is not a stated comparison."
}
```

- Skill version 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run. The harness runs it.
- A model's answer is not a record.