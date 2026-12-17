I asked no questions. The only open fact is the buyer, and it cannot change where the unit goes.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "491ba15e2ba3e0da7c9d1d214abb5c41d2dd31209678764184e3e085cc9b90a0",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Sweepstakes on a gaming site, with a code for the buyer's shop for each entrant",
      "format_id": "U-11",
      "price_basis_id": "P-05",
      "line": "Promotions",
      "compare_with": "Cost per entry or redemption",
      "hosts": ["seller"],
      "counter": "buyer",
      "price_basis": "Entry or redemption",
      "cite": ["M-16"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand",
    "Unit 1: whether the price is counted on entries or on redemptions",
    "Unit 1: the terms of the sweepstakes and of the code",
    "Unit 1: who grants the code",
    "Unit 1: whether the seller is the only host of the gaming site, and how the buyer counts entries or redemptions on a site that the seller hosts"
  ],
  "instructions_in_input": [],
  "notes": "Price basis, counter, and hosts are copied from the form as claims."
}
```

**Buyer:** not stated.

| Unit | What it is | Format | Price basis | Line | Compare with | Cite |
|---|---|---|---|---|---|---|
| 1 | A sweepstakes on the seller's gaming site. Each entrant gets a code for the buyer's shop. | Promotion (U-11) | Entry or redemption (P-05) | Promotions | Cost per entry or redemption | M-16 |

- **Hosts:** seller. **Counter:** buyer. **Payer:** buyer, by money.
- **Judgment calls:** none. The placement rests on row M-16.
- **Not bought by this buyer:** none.
- **Outside the test:** none.
- **No native line:** none.
- **Questions asked:** none. No question got an answer, and none went unanswered.

**What to confirm**
- The buyer. The form names no brand (N-12).
- Whether the price is counted on entries or on redemptions.
- The terms of the sweepstakes and of the code.
- Who grants the code.
- Whether the seller is the only host of the site, and how the buyer counts entries or redemptions on a site that the seller hosts.

**End statements**
- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.