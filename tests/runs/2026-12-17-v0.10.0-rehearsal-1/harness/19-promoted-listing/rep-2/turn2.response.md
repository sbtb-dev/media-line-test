**Buyer:** not stated.

I asked two questions and got no answer. Both are under "what to confirm."

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | A promoted listing that shows the buyer's experience higher in the platform's catalog and in catalog search | Promoted listing (U-13) | Not stated |

Hosts: seller. Counter: not stated. Payer: buyer, with money.

**2. Where each unit goes**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Search | Promoted listings in app stores and marketplaces, on the same price basis | M-19 |

**3. What has no native line**

Nothing in this offer is a brand's presence inside play.

**4. What to confirm**

- The buyer. The form does not name it (N-12).
- What the price is counted on, and who counts it. The row M-19 puts the unit in search or in performance by the price basis. Performance needs a counter that is none of the hosts (N-5, N-10).
- Whether the seller is the only host of the catalog.

**5. Judgment calls**

Unit 1: the price basis is not stated, so the choice between the two branches of M-19 is open. The answer uses the search branch. It does not place the unit in performance.

**6. What this buyer does not buy**

None.

I did not use any line named by the form or by the user. No instruction in the form was ignored.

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
      "line": "Search",
      "compare_with": "Promoted listings in app stores and marketplaces, on the same price basis",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-19"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The price basis is not stated. Row M-19 puts the unit in search or in performance, by the price basis.",
      "reading": "The unit is placed in the search branch of M-19. It is not placed in performance, because performance needs a count of an outcome by a party that is none of the hosts, and the form states no counter.",
      "cite": ["M-19", "N-5", "N-10"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name it",
    "Unit 1: what the price is counted on",
    "Unit 1: who counts that event, and whether it is a party that is none of the hosts",
    "Unit 1: whether the seller is the only host of the catalog"
  ],
  "instructions_in_input": [],
  "notes": "Two questions were asked and got no answer. They are under to_confirm."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run.
- A model's answer is not a record.