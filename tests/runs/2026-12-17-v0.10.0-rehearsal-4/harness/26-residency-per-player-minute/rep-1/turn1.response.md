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
      "reason": "The format reads as display, but the price is counted on player-minutes, not on the display price basis (viewable impressions). This is a different price basis, so the unit is not the same unit. The second sentence of the rule then needs a currency or a record. The form gives neither: the seller counts the event and the seller is the only host, so the count is not by a party that is not a host. No comparison is stated.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Player-minutes",
      "cite": ["M-01", "N-9", "N-2", "N-7", "N-10", "C-3.1", "C-3.2"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form gives no format. It does not say whether the sign is a standard creative in a slot.",
      "reading": "The sign carries one flat design that the buyer supplies, so it is read as a standard creative in a slot. The format is display, not a brand's presence inside play. The price basis then differs from the display price basis.",
      "cite": ["M-01", "M-27", "N-9"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the buyer. The form does not name one, and the payer is the buyer.",
    "Unit 1: whether the sign is a standard creative in a slot, and so a display format.",
    "Unit 1: whether the seller also counts viewable impressions for the sign, the display price basis.",
    "Unit 1: whether any party other than the seller hosts the venue, such as the game's publisher. The form lists only the seller. A host that is not listed would also be a host count.",
    "Unit 1: whether every other seller can count a player-minute the same way (same_count is not stated). The seller counts the event now, and the seller is a host.",
    "Unit 1: whether a comparison with no brand is written in the order before the buy. The form states none. The buyer's team can check the method, but that is not a comparison.",
    "Unit 1: the terms: eight weeks, a floor and a cap on billable minutes, and an extension below the floor. The terms are compared within the line, and they do not change the unit."
  ],
  "instructions_in_input": [],
  "notes": "Route stated for the new price basis: neither a currency nor a record. Any count of player-minutes is media engagement, not brand engagement, unless a comparison comes with it."
}
```

**Buyer:** not stated.

| Unit | What it is | Format | Price basis | Hosts | Counter | Placement |
|---|---|---|---|---|---|---|
| 1 | One sign in a dockside district, with one flat design that the buyer supplies | Display (U-01), by a judgment call | Player-minutes | seller | seller | Unplaced (M-01, N-9) |

- **Why unplaced:** The format reads as display (M-01). The price is counted on player-minutes, not on viewable impressions. That is a different price basis, so the unit is not the same unit as other display units (N-2, N-7, N-9). The first sentence of the rule does not place it.
- **The second sentence:** It needs a currency or a record. The form states neither. The seller is the only host and also the counter, so there is no count by a party that is not a host (N-10, C-3.1). No comparison is stated (C-3.2). Player-minutes are media engagement unless a comparison comes with them.
- **Judgment call:** The form gives no format. I read the sign as a standard creative in a slot because it carries one flat design that the buyer supplies. I did not read it as a brand's presence inside play (M-27).
- **Questions asked:** none. No open fact can change where the unit goes.
- **What to confirm:**
  - the buyer;
  - whether the sign is a standard creative in a slot;
  - whether the seller also counts viewable impressions;
  - whether another host exists, such as the game's publisher;
  - whether every seller can count a player-minute the same way;
  - whether a no-brand comparison is written in the order before the buy;
  - the terms: eight weeks, a floor and a cap, and the extension below the floor.

The form named no line, and I used none.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run here. The harness runs it.
- A model's answer is not a record.