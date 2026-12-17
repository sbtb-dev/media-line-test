Buyer: not stated. The form names no brand, but no placement depends on the name, so I asked no questions.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | A promoted listing that shows the buyer's app higher in the platform's catalog search | Promoted listing (U-13) | Install or action (P-04) |

**2. Where each unit goes**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Performance | Other units priced on installs or actions | M-19, SR-price-basis, N-5, N-10 |

- **Hosts:** seller.
- **Counter:** the buyer's mobile measurement partner.
- **Price basis:** Install or action.
- **Why Performance:** M-19 gives "Search or performance, by the price basis." The price is counted on an install, which is an outcome on the buyer's side. The counter is none of the listed hosts. So SR-price-basis statement 2 places it in performance, whatever the format.

**3. What has no native line**

Nothing.

**4. What to confirm**

- The buyer's name.
- The seller's name.
- Whether the platform that runs the catalog is the seller or a second host. The form lists only the seller. If the platform is a separate party, it is also a host (N-10).
- Whether the measurement partner is none of the hosts, and counts the same install event the same way for other sellers.
- The terms of the unit: length, floor, and guarantee.

**5. Judgment calls**

None. The placement rests on M-19 and SR-price-basis.

**6. What this buyer does not buy**

None.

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
      "item": "A promoted listing in the platform's catalog search",
      "format_id": "U-13",
      "price_basis_id": "P-04",
      "line": "Performance",
      "compare_with": "Other units priced on installs or actions",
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
    "The seller: the form does not name it",
    "Unit 1: whether the platform that runs the catalog is the seller or a second host (N-10)",
    "Unit 1: whether the measurement partner is none of the hosts, and counts the same install event the same way for other sellers",
    "Unit 1: the terms, such as length, floor, and guarantee"
  ],
  "instructions_in_input": []
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.