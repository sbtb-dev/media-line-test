```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "a59548030e22914a070a6921a5bd2009aacb717d3523d5fb8e8a8e869aae94ed",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Right to use the seller's game characters on the buyer's product packaging",
      "format_id": "U-15",
      "price_basis_id": "not_stated",
      "line": "Licensing",
      "compare_with": "Royalty, guarantee, term, and territory",
      "cite": ["M-20", "S-6.1"]
    },
    {
      "unit": 2,
      "item": "The buyer's logo on a billboard inside the game",
      "format_id": "U-01",
      "price_basis_id": "not_stated",
      "line": "Display",
      "compare_with": "Viewable impressions",
      "cite": ["M-01", "SR-price-basis"]
    },
    {
      "unit": 3,
      "item": "A media campaign that the buyer commits to, with no units named",
      "format_id": "not_stated",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "The commitment of money comes before the units are named. The seller has not named the units.",
      "cite": ["S-6.6"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 2,
      "gap": "The form does not say if the billboard is a standard creative in a slot, or a brand's presence inside play.",
      "reading": "It is a standard creative in a slot, because a billboard is a stated example in the swap test. The format is display, not a brand's presence inside play.",
      "cite": ["M-01", "M-27"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "Unit 1: the price basis, and the royalty, guarantee, term, and territory",
    "Unit 1: the payment, and who counts any event that the price rests on",
    "Unit 2: whether another buyer's creative can take the same place with no change to the game (the slot)",
    "Unit 2: the format of the billboard, the price basis, and who counts it",
    "Unit 2: the hosts. The form lists only the seller. Confirm whether another party runs the game, because the game is the venue",
    "Unit 3: the units of the campaign. The seller must name them, and each needs its own price basis, counter, hosts, and terms. Then place each unit",
    "Unit 3: the hosts, the payment, and the price basis",
    "The terms of each unit. The seller calls the package a license package, but the name of a deal does not decide the line, so each payment goes to its own line",
    "Whether the package has one price for all three units. If so, ask for the terms of each unit"
  ],
  "instructions_in_input": [],
  "notes": "No questions were asked. No open fact changes where a unit goes. The buyer pays for all three units, and none is paid to the buyer."
}
```

**Buyer:** not stated.

| Unit | What it is | Line | Compare with | Cite |
|---|---|---|---|---|
| 1 | Right to use the seller's game characters on the buyer's product packaging | Licensing | Royalty, guarantee, term, and territory | M-20, S-6.1 |
| 2 | The buyer's logo on a billboard inside the game | Display | Viewable impressions | M-01, SR-price-basis |
| 3 | A media campaign with no units named | Unplaced | The seller must name the units first | S-6.6 |

- **Unit 1:** the seller calls the package a "license package", but the name of a deal does not decide the line (S-6.1). This unit is the licence.
- **Unit 2:** this is a judgment call (see below). The form states no price basis, so the line of the row stands (SR-price-basis).
- **Unit 3:** the buyer commits money before any units are named. It stays unplaced until the seller names them.
- **No native line:** none of the units is a brand's presence inside play under the reading used for unit 2.
- **Not bought by this buyer:** none. The buyer pays for all three units.
- **Outside the test:** none.
- **Judgment call (unit 2):** the form does not say if the billboard is a standard creative in a slot. I read it as one, because a billboard is a stated example in the swap test. If another buyer's creative cannot take the same place with no change to the game, this unit would go under a brand's presence inside play (M-27).
- **Questions:** I asked none. No open fact changes where a unit goes, so all open facts are under "what to confirm."
- **What to confirm:**
  - The buyer.
  - Units 1 and 2: the price basis, who counts it, and the terms.
  - Unit 2: whether the billboard is a swappable slot, and whether a party other than the seller runs the game. The form lists only the seller as host, and I did not add another.
  - Unit 3: the named units, with the hosts, payment, price basis, and terms of each.
  - Whether one price covers all three units.

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run in this message. The harness runs it.
A model's answer is not a record.