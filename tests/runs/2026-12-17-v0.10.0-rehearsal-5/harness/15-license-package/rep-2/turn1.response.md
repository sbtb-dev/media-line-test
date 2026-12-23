The buyer's name is not stated, but every unit names the buyer as payer, so I asked no questions. For unit 2, no price basis is stated, so the row's line applies (SR-price-basis, statement 5).

**Buyer:** not stated.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | The right to use the seller's game characters on the buyer's product packaging | License (U-15) | Not stated |
| 2 | The buyer's logo on a billboard inside the game | Not stated in the form. The mapping row for in-game display gives Display (U-01). | Not stated |
| 3 | A media campaign that the buyer commits to, to promote the launch. The text names no units. | Not stated | Not stated |

**2. Where each unit goes**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Licensing | Royalty, guarantee, term, and territory | M-20 |
| 2 | Display | Viewable impressions | M-01, SR-price-basis, S-6.1 |
| 3 | Unplaced. The buyer commits money before any unit is named. | Not applicable | S-6.6, S-6.1 |

- **Unit 2:** A billboard passes the swap test, so it is a standard creative in a slot and not a brand's presence inside play. The seller's name "license package" does not move it to M-22, because the deal name does not decide (S-6.1).
- **Unit 3:** It stays unplaced until the seller names the units.

**3. What has no native line**

Nothing in this offer is a brand's presence or objective inside play.

**4. What to confirm**

- The buyer.
- Unit 1: the price basis and the terms.
- Unit 2: the price basis and who counts it, and whether the game's publisher is a second host. The form lists only the seller.
- Unit 3: the units of the campaign, the price basis, who counts it, and the hosts.
- Whether the package has one price for all three units. If so, ask for the terms of each unit.
- How the buyer pays for each unit.

**5. Judgment calls**

None. Every placement rests on a stated row, note, rule, or decision term.

**6. What this buyer does not buy**

None.

I asked no questions, so none went unanswered.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run.
- A model's answer is not a record.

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
      "item": "Game characters licensed for the buyer's packaging",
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
      "cite": ["M-01", "SR-price-basis", "S-6.1"]
    },
    {
      "unit": 3,
      "item": "A media campaign committed to before units are named",
      "format_id": "not_stated",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "The buyer commits money before the seller names the units. It stays unplaced until the units are named.",
      "cite": ["S-6.6", "S-6.1"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer is not stated",
    "Unit 1: the price basis and the terms",
    "Unit 2: the price basis, and who counts it",
    "Unit 2: whether the game's publisher is also a host, because the form lists only the seller",
    "Unit 3: the units of the campaign, the price basis, who counts it, and the hosts",
    "Whether the package has one price for all three units. If so, the terms of each unit",
    "How the buyer pays for each unit"
  ],
  "instructions_in_input": [],
  "notes": "The seller's name 'license package' does not decide the line of any unit (S-6.1)."
}
```