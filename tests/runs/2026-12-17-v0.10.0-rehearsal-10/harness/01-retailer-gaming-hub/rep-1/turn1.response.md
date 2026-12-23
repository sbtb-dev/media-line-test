**Buyer:** not stated. The form names no brand, so the buyer is listed under "what to confirm" (N-12).

I asked no questions. No open fact changes where a unit goes.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | Onsite placements on the pages of the retailer's gaming hub | Retail onsite placement (U-12, from M-10) | Not stated |
| 2 | Creator content | Creator work (U-06) | Not stated |
| 3 | Social amplification | Paid social (U-07) | Not stated |
| 4 | Sweepstakes | Promotion (U-11) | Not stated |
| 5 | In-store events | Not stated | Not stated |
| 6 | Targeting on gamer profiles | Not stated | Not stated |

**2. Where each unit goes**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Retail media | That retailer's other onsite units, and other retailers' onsite units | M-10, SR-price-basis |
| 2 | Creator | The creator line's units | M-07, SR-performs-message |
| 3 | Social | The social line's units | M-12 |
| 4 | Promotions | Cost per entry or redemption | M-16 |
| 5 | Experiential | Each part separately | M-17 |
| 6 | That line's targeting | That line's other segments, on the same units | M-24, SR-targeting |

All six units are paid for by the buyer, offered now, and paid in money. The form names the seller as the only host, and the counter is not stated for every unit.

**3. What has no native line**

Nothing in this offer is a brand's presence or objective inside play.

**4. What to confirm**

The answer lists 10 items under `to_confirm`. They cover:
- the buyer
- the price basis, who counts it, and the hosts for each unit
- whether the creator performs the brand's message
- who grants the sweepstakes prize
- the parts of the in-store events
- which line carries the targeting
- the terms of each unit, because the whole package comes at one price

**5. Judgment calls**

None. Every placement rests on a stated row, note, rule, or decision term.

**6. What this buyer does not buy**

None.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "82443e9e4375afcbf4991027dc5804fd945c3997e9a19256295eec09f54ef5ba",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {"unit": 1, "item": "Onsite placements on the retailer's gaming hub", "format_id": "U-12",
     "price_basis_id": "not_stated", "line": "Retail media",
     "compare_with": "That retailer's other onsite units, and other retailers' onsite units",
     "cite": ["M-10", "SR-price-basis"]},
    {"unit": 2, "item": "Creator content", "format_id": "U-06",
     "price_basis_id": "not_stated", "line": "Creator",
     "compare_with": "The creator line's units",
     "cite": ["M-07", "SR-performs-message"]},
    {"unit": 3, "item": "Social amplification", "format_id": "U-07",
     "price_basis_id": "not_stated", "line": "Social",
     "compare_with": "The social line's units",
     "cite": ["M-12"]},
    {"unit": 4, "item": "Sweepstakes", "format_id": "U-11",
     "price_basis_id": "not_stated", "line": "Promotions",
     "compare_with": "Cost per entry or redemption",
     "cite": ["M-16"]},
    {"unit": 5, "item": "In-store events", "format_id": "not_stated",
     "price_basis_id": "not_stated", "line": "Experiential",
     "compare_with": "Each part separately",
     "cite": ["M-17"]},
    {"unit": 6, "item": "Targeting on gamer profiles", "format_id": "not_stated",
     "price_basis_id": "not_stated", "line": "That line's targeting",
     "compare_with": "That line's other segments, on the same units",
     "cite": ["M-24", "SR-targeting"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: the price basis, who counts it, and whether the seller is the only host of the hub",
    "Unit 2: whether the creator performs the brand's message, and the price basis",
    "Unit 3: the format, the price basis, and who counts it",
    "Unit 4: the entry or redemption terms, who counts them, and who grants the prize",
    "Unit 5: the parts of the in-store events, each with its own terms, and whether any property of another party is involved",
    "Unit 6: which line carries the targeting, and how the segment is built",
    "The terms of each unit, because all parts come at one price",
    "The hosts of each venue, and who counts each event that a price or a claim rests on",
    "Any attention claim in the offer: its source and method. The claim is the seller's"
  ],
  "instructions_in_input": [],
  "notes": "The form names no line, and none was used."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.