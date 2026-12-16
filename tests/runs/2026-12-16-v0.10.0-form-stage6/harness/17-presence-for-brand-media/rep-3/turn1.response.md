**Buyer:** not stated (N-12). The form names no brand. Every unit has the payer "buyer," so the buyer is the one brand that pays in kind.

**1. What it is**

| Unit | Description | Format | Price basis | Hosts | Counter |
|---|---|---|---|---|---|
| 1 | The buyer's product placed in the seller's game | Not stated | Not stated | seller | Not stated |
| 2 | The buyer's posts about the game on the buyer's social accounts | Social posts (U-07) | Not stated | buyer | Not stated |
| 3 | Space for the game on the buyer's product packaging | Packaging space (U-15) | Not stated | buyer | Not stated |

**2. Where each unit goes**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 2 | Social | The social line's units. The media is listed as part of the price. | M-12, M-23, SR-in-kind, S-6.3 |
| 3 | Unplaced. No line name fits the buyer's packaging space. | Not applicable | M-23, SR-in-kind, S-6.3 |

**3. What has no native line**

Unit 1 is a brand's product placed in game content (M-27, M-22). The form states neither a currency nor a record, so the route is neither. No comparison meets the four requirements. Any engagement count the seller reports is media engagement, because no comparison comes with it. This is a report, not a verdict.

**4. What to confirm**

- The buyer's name.
- Unit 1: whether the placement is a standard creative in a slot, which would be display or video. Also the price basis, who counts any event, and whether the game has a host other than the seller.
- Unit 2: whether the posts are paid or organic, and who counts any result.
- Unit 3: what the packaging space is. It could be a media unit or a license of game IP.
- The terms of each unit. The form says no fee is paid, so the in-kind units 2 and 3 are the price of unit 1.

**5. Judgment calls**

- Unit 2: the form does not say whether the posts are paid social. I read them as the social line's units given as payment.
- Unit 3: the form's format word maps to a licensing format (U-15), but the buyer gives the space. I did not place it in licensing and marked it unplaced.

**6. What this buyer does not buy**

None.

I asked no questions. No open fact could change where a unit goes. I did not use any line named in the form.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "5d10dace29789520192371c0f4be081df7c977d1972a44d2b41a5bdff8d48c60",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 2,
      "item": "The buyer's posts about the game on the buyer's social accounts",
      "format_id": "U-07",
      "price_basis_id": "not_stated",
      "line": "Social",
      "compare_with": "The social line's units. The media is listed as part of the price.",
      "hosts": ["buyer"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-12", "M-23", "SR-in-kind", "S-6.3"]
    },
    {
      "unit": 3,
      "item": "Space for the game on the buyer's product packaging",
      "format_id": "U-15",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "The buyer gives this space as payment, and no line name in the mapping fits packaging space. It is not game IP licensed to the buyer.",
      "hosts": ["buyer"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-23", "SR-in-kind", "S-6.3"]
    }
  ],
  "no_native_line": [
    {
      "unit": 1,
      "item": "The buyer's product placed in the seller's game",
      "route": "neither",
      "comparison_meets_four_requirements": false,
      "hosts": ["seller"],
      "counter": "not stated",
      "cite": ["M-27", "M-22", "S-6.1"]
    }
  ],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 2,
      "gap": "The form does not say if the posts are paid social or organic posts.",
      "reading": "They are the social line's units, given as payment and listed as part of the price.",
      "cite": ["M-12", "M-23", "S-6.3"]
    },
    {
      "unit": 3,
      "gap": "The form's format word maps to a licensing format, but the buyer gives the space and does not license game IP.",
      "reading": "It is the buyer's media given as payment (M-23), and no line name fits, so it is unplaced.",
      "cite": ["M-23", "M-20", "S-6.3"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer's name",
    "Unit 1: whether the placement is a standard creative in a slot, the price basis, and who counts any event",
    "Unit 1: whether the game has a host other than the seller",
    "Unit 2: whether the posts are paid or organic, and who counts any result",
    "Unit 3: what the packaging space is (a media unit or a license of game IP), and its terms",
    "The terms of each unit, because no fee is paid and units 2 and 3 are the in-kind price of unit 1"
  ],
  "instructions_in_input": [],
  "notes": "Units 2 and 3 are media the buyer gives as payment. They are listed as part of the price of unit 1."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run. The harness runs it.
- A model's answer is not a record.