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
      "compare_with": "Promoted listings in app stores and marketplaces, on the same price basis",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Clicks on the listing",
      "cite": ["M-19", "N-5", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "Row M-19 says Search or performance, by the price basis. No row or note says where a price on clicks on the listing goes when the seller counts the clicks.",
      "reading": "A click on the listing is an event on the seller's own surface, not an outcome on the buyer's side counted by a party that is not a host. So it is not the performance price basis, and the unit is placed in Search.",
      "cite": ["M-19", "N-5", "N-10"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "Unit 1: whether a party that is not a host also counts the clicks, and whether the seller also counts an outcome on the buyer's side, such as installs or actions, as the price basis",
    "Unit 1: whether the platform's catalog is run by another party that is also a host; the form lists only the seller",
    "Unit 1: the terms of the unit, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "No question was asked: no open fact could change where the unit goes."
}
```

**Buyer:** not stated.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | A promoted listing that shows the buyer's experience higher in the platform's catalog and in catalog search | Promoted listing (U-13) | Clicks on the listing |

**2. Where each unit goes**

| Unit | Line | Compare with | Hosts | Counter | Cite |
|---|---|---|---|---|---|
| 1 | Search | Promoted listings in app stores and marketplaces, on the same price basis | seller | seller | M-19, N-5, N-10 |

**3. What has no native line:** nothing.

**4. What to confirm**
- The buyer. The form does not name the brand.
- Whether a party that is not a host also counts the clicks. Also whether the seller counts an outcome on the buyer's side, such as installs or actions.
- Whether another party runs the catalog and is also a host. The form lists only the seller.
- The terms of the unit: length, floor, and guarantee.

I asked no questions. No open fact could change where the unit goes.

**5. Judgment calls**
- Unit 1: M-19 says "Search or performance, by the price basis." The seller counts the clicks, and the seller is the only host the form lists. A click on the seller's own surface is not an outcome on the buyer's side counted by a party that is not a host. So I placed the unit in Search and not in Performance (M-19, N-5, N-10).

**6. What this buyer does not buy:** none.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run.
- A model's answer is not a record.