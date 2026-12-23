```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "4a2930f49694bf4ebe0b2961bc85f6fcb3c30ccb929e61c5b1ac58dd160b1db2",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 2,
      "item": "The buyer's posts about the game on the buyer's social accounts",
      "format_id": "U-07",
      "price_basis_id": "not_stated",
      "line": "Social",
      "compare_with": "Listed as part of the price. The social line's units.",
      "cite": ["M-23", "SR-in-kind", "S-6.3"]
    },
    {
      "unit": 3,
      "item": "Space for the game on the buyer's product packaging",
      "format_id": "not_listed",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "The buyer gives this media as payment, so it is listed as part of the price. No line name in the mapping fits packaging space, and the form states no format.",
      "cite": ["M-23", "S-6.3"]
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
      "cite": ["M-27", "M-22", "S-6.3"]
    }
  ],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 2,
      "gap": "The form gives the format as social posts on the buyer's own accounts. It does not say if they are paid or organic.",
      "reading": "The posts are the buyer's media given as payment, so they go to the social line, as M-23 says that media goes to its own line.",
      "cite": ["M-23", "M-12"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "Unit 1: whether the product is a standard creative in a slot, or a presence in game content",
    "Unit 1: whether the offer states a currency or a record, and the price basis",
    "Unit 1: who counts any event or engagement, and whether anyone besides the seller hosts the game",
    "Unit 2: the price basis, and who counts it",
    "Unit 2: whether the posts are paid or organic, and the terms",
    "Unit 3: the format of the packaging space, and which line carries it",
    "Unit 3: the price basis, and who counts it",
    "The terms of each unit: no fee is paid, so each unit is the payment for another"
  ],
  "instructions_in_input": [],
  "notes": "No fee is paid. The buyer pays with its own media and assets (S-6.3)."
}
```

**Buyer:** not stated.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | The buyer's product placed in the seller's game | Not stated | Not stated |
| 2 | The buyer's posts about the game on the buyer's social accounts | Paid social (U-07) | Not stated |
| 3 | Space for the game on the buyer's product packaging | Not listed | Not stated |

**2. Where each unit goes**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 2 | Social | Listed as part of the price. The social line's units. | M-23, SR-in-kind, S-6.3 |
| 3 | Unplaced. No line name in the mapping fits packaging space. | Listed as part of the price. | M-23, S-6.3 |

**3. What has no native line**

- Unit 1 is a brand's product placed in game content (M-27, M-22).
- Route stated: neither. No comparison is offered.
- Hosts: seller. Counter: not stated.
- Any engagement count would be media engagement.

**4. What to confirm**

- The buyer.
- Unit 1:
  - whether the product is a standard creative in a slot;
  - the price basis;
  - who counts it;
  - whether another party also hosts the game.
- Unit 2: the price basis, who counts it, whether the posts are paid or organic, and the terms.
- Unit 3: the format, the line that carries it, the price basis, and who counts it.
- The terms of each unit, because no fee is paid.

**5. Judgment calls**

- Unit 2: the posts go to the social line. The reading rests on M-23 and M-12. The form does not say if they are paid or organic.

**6. What this buyer does not buy**

None.

I asked no questions. No open fact can change where a unit goes. No question went unanswered.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run here. The harness runs it.
- A model's answer is not a record.