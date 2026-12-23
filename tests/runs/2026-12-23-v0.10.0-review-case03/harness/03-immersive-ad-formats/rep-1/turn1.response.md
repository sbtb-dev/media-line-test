```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "58145ecfc5574273d0eed309df278cc59d7fe2830f4a9c89d8975f63f70ccd08",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "An image unit inside the platform",
      "format_id": "U-01",
      "price_basis_id": "not_stated",
      "line": "Display",
      "compare_with": "Viewable impressions, on other display units",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-01"]
    },
    {
      "unit": 2,
      "item": "A video unit inside the platform",
      "format_id": "U-02",
      "price_basis_id": "not_stated",
      "line": "Video",
      "compare_with": "Completed views, on other video units",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-03"]
    },
    {
      "unit": 3,
      "item": "A portal unit inside the platform that opens a brand page",
      "format_id": "U-04",
      "price_basis_id": "not_stated",
      "line": "Display",
      "compare_with": "Viewable impressions, on other display units",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-01"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: the price basis, and who counts it",
    "Unit 2: the price basis, and who counts it",
    "Unit 3: the price basis, and who counts it",
    "All units: whether the platform has a host other than the seller, because the form lists only the seller as host",
    "All units: how the payer pays, because the payment is not stated",
    "All units: the terms of each unit, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "No open fact can change where a unit goes, so no question was asked. With no price basis stated, each unit goes to the line of its mapping row (SR-price-basis)."
}
```

**Buyer:** not stated. The units are placed anyway, because the buyer does not change any line.

| Unit | Format | Line | Compare with | Cite |
|---|---|---|---|---|
| 1 | Image (U-01) | Display | Viewable impressions | M-01 |
| 2 | Video (U-02) | Video | Completed views | M-03 |
| 3 | Portal (U-04) | Display | Viewable impressions | M-01 |

- **Hosts, counter, price basis:** the form lists the seller as the only host. The counter and the price basis are not stated for every unit.
- **No native line:** none.
- **Not bought by this buyer:** none.
- **Judgment calls:** none.
- **Questions:** none were asked. No open fact could change where a unit goes.
- **What to confirm:**
  - The buyer.
  - The price basis and the counter of each unit.
  - Whether the platform has a host other than the seller.
  - How the payer pays.
  - The terms of each unit.

Skill version: 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this conversation. A model's answer is not a record.