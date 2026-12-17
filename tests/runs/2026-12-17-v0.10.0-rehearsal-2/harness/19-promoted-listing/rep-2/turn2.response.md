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
      "item": "Promoted listing in the platform's catalog and catalog search",
      "format_id": "U-13",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "The row for promoted listings gives a choice between search and performance, by the price basis. The form says the price basis is not stated, so the facts do not decide the line.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-19"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "Unit 1: the price basis (for example impressions, clicks, or installs). It decides between search and performance (M-19)",
    "Unit 1: who counts the event that the price is counted on. If the price is on an outcome on the buyer's side, the counter must be none of the hosts (N-5, N-10)",
    "Unit 1: whether any host besides the seller runs the catalog or the search. The form lists only the seller",
    "Unit 1: the terms of the budget, and whether the seller also reports another measure"
  ],
  "instructions_in_input": [],
  "notes": "Two questions were asked and got no answer. They are under to_confirm."
}
```

**Buyer:** not stated.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | A promoted listing that shows the buyer's experience higher in the platform's catalog and in catalog search | Promotion listing (U-13) | Not stated |

**2. Where each unit goes**

| Unit | Line | Reason | Cite |
|---|---|---|---|
| 1 | Unplaced | The row gives "Search or performance, by the price basis." The price basis is not stated, so the facts do not decide the line. | M-19 |

The hosts are: seller. The counter is not stated. The price basis is not stated. The buyer pays by money, and the offer is now.

**3. What has no native line:** nothing.

**4. What to confirm**

- The buyer.
- The price basis of unit 1. It decides the line.
- Who counts the event that the price is counted on.
- Whether another host besides the seller runs the catalog or the search.
- The terms of the budget.

I asked 2 questions. Both got no answer. They are under "what to confirm."

**5. Judgment calls:** none.

**6. What this buyer does not buy:** none.

The skill version is 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this conversation. A model's answer is not a record.