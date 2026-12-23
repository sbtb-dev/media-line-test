```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "25cbb6daf4211e106524a35488d55bc098030b5254f2b6248ae0d93e209a8fe0",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A promoted listing in the platform's catalog search, priced on installs or actions",
      "format_id": "U-13",
      "price_basis_id": "P-04",
      "line": "Performance",
      "compare_with": "Other units priced on cost per install or action",
      "hosts": ["seller"],
      "counter": "The buyer's mobile measurement partner",
      "price_basis": "Install or action",
      "cite": ["M-19", "SR-price-basis", "N-5", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "The seller: the form does not name the seller",
    "Unit 1: that the buyer's mobile measurement partner is none of the hosts, and that the platform does not also count the installs or actions",
    "Unit 1: how an install or action is defined, and whether other sellers can count the same event the same way",
    "Unit 1: whether the seller also counts clicks or impressions of the listing",
    "Unit 1: the terms of the unit, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "Row M-19 gives a choice between search and performance, by the price basis. The form says the price is counted on an install or action. A party that is none of the hosts counts it. That is an outcome on the buyer's side, so the unit is placed in performance, whatever its format (SR-price-basis, N-5)."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run on my side. The harness runs it.
- A model's answer is not a record.