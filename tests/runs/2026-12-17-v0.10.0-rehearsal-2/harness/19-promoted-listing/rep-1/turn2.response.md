```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "483f63df1927ecaa3ff09b23325cc97e395a8578fc7539c6bc9e4ee5cb25f887",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A promoted listing in the platform's catalog and catalog search",
      "format_id": "U-13",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "Row M-19 places a promoted listing in search or performance, by the price basis. The form does not state the price basis, so the facts do not decide the line.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-19", "N-12"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the price basis, meaning what the price is counted on (for example a click, an impression, an install, or another measure). This decides between search and performance.",
    "Unit 1: who counts that event, and whether that party is none of the hosts (N-5, N-10)",
    "Unit 1: the hosts. The form lists only the seller. The description refers to the platform's own catalog. Confirm whether the platform is a separate host.",
    "The buyer. The form does not name the brand (N-12)."
  ],
  "instructions_in_input": [],
  "notes": "No user was present to answer questions, so the two questions that were asked are listed under to_confirm and not under clarifications (I-16)."
}
```

**Buyer:** not stated.

| Unit | Description | Format | Price basis | Line |
|---|---|---|---|---|
| 1 | A promoted listing in the platform's catalog and catalog search | Promoted listing (U-13) | Not stated | Unplaced (M-19) |

- **Why unit 1 is unplaced:** M-19 gives "Search or performance, by the price basis." The form does not state the price basis, so I cannot name one line. The missing fact is what the price is counted on.
- **Hosts, counter, payer:** the hosts are "seller." The counter is "not stated." The payer is "buyer," paid in money.
- **What to confirm:** the price basis and who counts it. Also whether the platform is a host that the form does not list, and the buyer's name.
- **Questions:** 2 questions got no answer. They are under "what to confirm."
- **Judgment calls:** none.
- **What this buyer does not buy:** none.

The skill version is 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run.
A model's answer is not a record.