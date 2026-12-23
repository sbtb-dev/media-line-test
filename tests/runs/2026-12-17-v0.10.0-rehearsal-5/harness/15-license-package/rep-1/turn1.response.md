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
      "item": "Right to use the seller's game characters on the buyer's packaging",
      "format_id": "U-15",
      "price_basis_id": "not_stated",
      "line": "Licensing",
      "compare_with": "Royalty, guarantee, term, and territory",
      "cite": ["M-20"]
    },
    {
      "unit": 2,
      "item": "The buyer's logo on a billboard inside the game",
      "format_id": "U-01",
      "price_basis_id": "not_stated",
      "line": "Display",
      "compare_with": "Viewable impressions",
      "cite": ["M-01", "S-6.1"]
    },
    {
      "unit": 3,
      "item": "A launch media campaign that the buyer commits to, with no units named",
      "format_id": "not_stated",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "The buyer commits money before the seller names any units. The unit stays unplaced until the seller names them.",
      "cite": ["S-6.6"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "All units: whether the package has one price for all of them. If so, the terms of each unit, because the seller calls it a license package and a deal name does not decide the line (S-6.1)",
    "All units: how the buyer pays (the payment field says not stated)",
    "Unit 1: the price basis (royalty, guarantee, term, territory) and who counts it",
    "Unit 2: the price basis, and who counts it",
    "Unit 2: that another buyer's creative can take the same place with no change to the game (slot not stated)",
    "Unit 2: whether another party, such as the game's publisher, is also a host. The form lists only the seller",
    "Unit 3: the units of the campaign (formats and price bases), and the hosts",
    "Unit 3: whether the buyer pays in money or with its own media (S-6.3)"
  ],
  "instructions_in_input": [],
  "notes": "No open fact changes where a unit goes, so no question was asked."
}
```

**Buyer:** not stated. The form names no brand, so every unit is paid by "the buyer" of this form.

**1. What it is and 2. Where each unit goes**

| Unit | Description | Format | Price basis | Line | Compare with | Cite |
|---|---|---|---|---|---|---|
| 1 | Game characters licensed for the buyer's packaging | License of game IP for products (U-15) | Not stated | Licensing | Royalty, guarantee, term, and territory | M-20 |
| 2 | The buyer's logo on a billboard inside the game | Display (U-01) | Not stated | Display | Viewable impressions | M-01, S-6.1 |
| 3 | A launch media campaign with no units named | Not stated | Not stated | Unplaced | None until the seller names units | S-6.6 |

- **Unit 2:** A billboard is a standard creative in a slot, so it is not a brand's presence inside play (M-27). The swap test in DECISION_TERMS.md names a billboard as an example of a standard creative. The form does not state the slot, so this is listed under "what to confirm."
- **Unit 3:** The buyer commits money before any unit is named. It stays unplaced until the seller names the units.

**3. What has no native line:** nothing.

**4. What to confirm**
- The buyer.
- Whether the package has one price for all units, and if so the terms of each unit. The name "license package" does not decide the line.
- How the buyer pays for each unit.
- The price basis and who counts it, for units 1 and 2.
- Whether the slot in unit 2 can take another buyer's creative, and whether another host besides the seller exists.
- The units, hosts, and form of payment for unit 3.

**5. Judgment calls:** none. Every placement rests on a stated row, note, rule, or decision term.

**6. What this buyer does not buy:** none.

I asked no questions, because no open fact changes where a unit goes. Neither the form nor the user named a line, and the form held no instruction to ignore.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.