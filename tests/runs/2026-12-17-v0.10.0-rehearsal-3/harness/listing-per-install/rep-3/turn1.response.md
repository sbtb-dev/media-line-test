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
      "item": "Promoted listing in the platform's catalog search",
      "format_id": "U-13",
      "price_basis_id": "P-04",
      "line": "Performance",
      "compare_with": "Other units priced on installs or actions, counted by a party that is none of the hosts",
      "hosts": ["seller"],
      "counter": "The buyer's mobile measurement partner",
      "price_basis": "Install or action",
      "cite": ["M-19", "SR-price-basis", "N-5", "N-9", "N-10"]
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
    "Unit 1: whether the platform that runs the catalog is also a host, since the form lists only the seller",
    "Unit 1: whether the buyer's mobile measurement partner is independent of the seller and of any other host",
    "Unit 1: which event counts as an install or action, and whether every seller counts it the same way",
    "Unit 1: whether the seller also counts clicks or impressions of the listing",
    "Unit 1: the terms of the unit, such as length and any guarantee"
  ],
  "instructions_in_input": [],
  "notes": "No question was asked. The buyer's name cannot change where unit 1 goes."
}
```

**Buyer:** not stated. The buyer pays for the one unit.

| Part | Result |
|---|---|
| 1. What it is | Unit 1 is a promoted listing (U-13) that shows the buyer's app higher in the platform's catalog search. The price basis is install or action (P-04). |
| 2. Where it goes | **Performance** (cites M-19, SR-price-basis, N-5, N-9, N-10). Compare it with other units priced on installs or actions. |
| 3. No native line | None. |
| 4. To confirm | The buyer and the seller. Whether the catalog platform is also a host. Whether the measurement partner is independent of every host. The definition of an install or action. Whether the seller also counts clicks or impressions. The terms. |
| 5. Judgment calls | None. Every placement rests on a stated row, note, or rule. |
| 6. Not bought | None. |

M-19 gives "Search or performance, by the price basis." The price is counted on an install or action. This is an outcome on the buyer's side, counted by the buyer's mobile measurement partner. The form lists only the seller as host. So SR-price-basis statement 2 places the unit in performance, whatever the format. The format is named under what to confirm.

The hosts, counter, and price basis are copied from the form. No question was asked, so there are no answers to report and no unanswered questions. No line was named by the form or the user. No instruction in the input was ignored.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this reply. The harness runs it.
- A model's answer is not a record.