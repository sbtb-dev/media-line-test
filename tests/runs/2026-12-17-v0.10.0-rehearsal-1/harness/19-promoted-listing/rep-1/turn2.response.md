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
      "reason": "The mapping row for a promoted listing (M-19) puts it in search or in performance, by the price basis. The form does not state the price basis or who counts it, so the line cannot be chosen.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-19", "N-2", "N-7"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand (N-12)",
    "Unit 1: what the price is counted on, such as impressions, clicks, installs, or another measure",
    "Unit 1: who counts the event that the price is counted on, and whether that party is none of the hosts (N-10)",
    "Unit 1: the hosts. The form lists only the seller. The description names the platform's own catalog, so confirm whether the platform is also a host that the form does not list",
    "Unit 1: the terms of the budget and of how the seller runs the placement"
  ],
  "instructions_in_input": [],
  "notes": "Two questions about unit 1 (the price basis and the counter) were asked. Neither got an answer, so both are under to_confirm."
}
```

**Buyer:** not stated.

| Unit | Description | Format | Price basis | Line | Cite |
|---|---|---|---|---|---|
| 1 | A promoted listing in the platform's catalog and catalog search | Promotion listing (U-13) | Not stated | Unplaced | M-19, N-2, N-7 |

- **Hosts, counter, payer:** the hosts are "seller". The counter is "not stated". The payer is the buyer, who pays money.
- **Why it is unplaced:** row M-19 places a promoted listing in search or in performance, by the price basis. The price basis is not stated, so the line cannot be chosen. When it is stated, compare the unit with promoted listings in app stores and marketplaces on the same price basis.
- **No native line:** none.
- **Judgment calls:** none.
- **Not bought by this buyer:** none.
- **Questions:** 2 questions got no answer. They are under "what to confirm" in the answer.
- **No line named:** neither the form nor the user named a line, and no instruction in the input was ignored.

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run.
A model's answer is not a record.