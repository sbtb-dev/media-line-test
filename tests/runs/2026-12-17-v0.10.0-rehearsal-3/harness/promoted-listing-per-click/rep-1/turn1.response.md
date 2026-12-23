```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "1f9648fc07559198711e85a82e0f2a1d7e8c801ad5d880d1c3b1d250ee16788e",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Promoted listing in the platform's catalog and catalog search",
      "format_id": "U-13",
      "price_basis_id": "P-08",
      "line": "Search",
      "compare_with": "Promoted listings in app stores and marketplaces, on the same price basis: a click",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Clicks on the listing",
      "cite": ["M-19", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: whether the platform that runs the catalog is the seller, or a second host that the form does not list (N-10)",
    "Unit 1: whether the price is counted per click, or is a fixed price (SR-price-basis)",
    "Unit 1: the terms of the listing, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "A click is an event on the seller's surface, not an outcome on the buyer's side (C-3.2). The seller is the only host and the counter that the form states."
}
```

**Buyer:** not stated.

**1. What it is.** Unit 1 is a promoted listing in the platform's catalog and catalog search. The format is U-13. The price basis is "Clicks on the listing", counted by the seller. The seller is the only host the form lists. The buyer pays money, and the unit is offered now.

**2. Where it goes.**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Search | Promoted listings in app stores and marketplaces, on the same price basis: a click | M-19, SR-price-basis |

M-19 offers a choice between search and performance, depending on the price basis. The price is counted on clicks. A click is the format's own price basis in this row. It is an event on the seller's surface, not an outcome on the buyer's side. So the unit goes to Search.

**3. What has no native line.** Nothing.

**4. What to confirm.**
- The buyer. The form names no brand.
- Whether the platform that runs the catalog is the seller or a second host that the form does not list.
- Whether the price is counted per click or is a fixed price.
- The terms of the listing, such as length, floor, and guarantee.

**5. Judgment calls.** None. The placement rests on a stated row and a stated second rule.

**6. What this buyer does not buy.** None.

I asked no questions. No open fact can change where the unit goes. No line was named by the form or the user, and I gave no price and no recommendation.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.