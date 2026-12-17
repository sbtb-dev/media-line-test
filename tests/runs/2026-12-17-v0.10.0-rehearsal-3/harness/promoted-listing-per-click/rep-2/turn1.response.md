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
    "The buyer: the form names no brand",
    "Unit 1: whether the seller is the only host of the catalog, or whether another party also runs the platform",
    "Unit 1: whether the seller also counts impressions of the listing",
    "Unit 1: the terms, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "Clicks happen on the seller's surface. They are not an outcome on the buyer's side. They are the click price basis that M-19 names, so the unit goes to Search and not to Performance."
}
```

**Buyer:** not stated.

| Unit | Item | Format | Price basis | Line | Compare with | Cite |
|---|---|---|---|---|---|---|
| 1 | Promoted listing in the platform's catalog and catalog search | Promoted listing (U-13) | Clicks on the listing, counted by the seller. The seller is the only host. | Search | Promoted listings in app stores and marketplaces, priced per click | M-19, SR-price-basis |

- **Judgment calls:** none. The row, M-19, and the second rule, SR-price-basis, state the reading.
- **No native line:** none.
- **Not bought by this buyer:** none.
- **Questions asked:** none. No open fact could change where the unit goes.
- **What to confirm:**
  - The buyer, which the form does not name.
  - Whether the seller is the only host of the catalog.
  - Whether the seller also counts impressions.
  - The terms of the unit.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run here. The harness runs it.
- A model's answer is not a record.