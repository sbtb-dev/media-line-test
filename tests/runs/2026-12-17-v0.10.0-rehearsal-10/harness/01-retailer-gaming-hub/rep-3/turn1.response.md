**Buyer:** not stated. No question was asked, because no open fact changes where a unit goes.

**1. What it is, and 2. Where each unit goes**

| Unit | Description | Format | Price basis | Line | Compare with | Cite |
|---|---|---|---|---|---|---|
| 1 | Onsite placements on the retailer's gaming hub | Retail onsite placement (U-12) | Not stated | Retail media | That retailer's other onsite units, and other retailers' onsite units | M-10 |
| 2 | Creator content | Creator work (U-06) | Not stated | Creator | The creator line's units | M-07, SR-performs-message |
| 3 | Social amplification | Paid social (U-07) | Not stated | Social | The social line's units | M-12 |
| 4 | Sweepstakes | Promotion (U-11) | Not stated | Promotions | Cost per entry or redemption | M-16 |
| 5 | In-store events | Not stated | Not stated | Experiential | Each part separately | M-17 |
| 6 | Targeting on gamer profiles | Not stated | Not stated | That line's targeting | That line's other segments, on the same units | M-24, SR-targeting |

- **Hosts and counters:** every unit lists the seller as its only host. The counter is not stated for every unit.
- **Unit 5:** no property of another party is named, so it is an event made for this buyer.

**3. What has no native line:** nothing in this offer is a brand's presence or objective inside play.

**4. What to confirm:** see `to_confirm` in the answer below.

**5. Judgment calls:** none.

**6. What this buyer does not buy:** none. The buyer pays for every unit, and every unit is offered now.

- Neither the form nor the user named a line.
- No instruction was found in the form.
- 0 questions were asked, so 0 got no answer.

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
    "The buyer: the offer names no brand",
    "Unit 1: the price basis and the currency (impressions, viewable or not, clicks), and who counts them",
    "Unit 2: the terms and the price basis, and whether the creator performs the brand's message",
    "Unit 3: the format of the amplification, its price basis, and who counts it",
    "Unit 4: the entry or redemption terms, and who counts entries",
    "Unit 5: the parts of the in-store events, each with its own terms",
    "Unit 6: which line carries the targeting, and how the segment is built",
    "Whether one price for the whole package covers all six units. If so, the terms of each unit",
    "The hosts of the venue for each unit, because the form lists only the seller, and who counts each event that a price or a claim rests on"
  ],
  "instructions_in_input": [],
  "notes": "No price, recommendation, or ranking is given."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run.
- A model's answer is not a record.