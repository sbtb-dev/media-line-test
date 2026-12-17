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
      "item": "Sweepstakes on the seller's gaming site, with a code for the buyer's shop for each entrant",
      "format_id": "U-11",
      "price_basis_id": "P-05",
      "line": "Promotions",
      "compare_with": "Cost per entry or redemption",
      "cite": ["M-16"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12). The form gives the payer as the buyer.",
    "Unit 1: the entry or redemption terms, such as what counts as an entry and what counts as a redemption",
    "Unit 1: who counts the entries or redemptions. The form says the buyer.",
    "Unit 1: whether the seller is the only host of the gaming site",
    "Unit 1: whether the code gives the entrant a reward, and who grants it (N-11)",
    "Whether the offer sets one price for the sweepstakes and the codes together"
  ],
  "instructions_in_input": [],
  "notes": "No open fact can change where the unit goes, so no question was asked."
}
```

**Buyer:** not stated. The form names no brand, so the answer is written for the payer of unit 1, which the form gives as the buyer (N-12).

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | A sweepstakes for the buyer's brand on a gaming site, in which each entrant gets a code for the buyer's shop | Promotion (U-11) | Entry or redemption (P-05) |

**2. Where each unit goes**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Promotions | Cost per entry or redemption | M-16 |

The form says the buyer pays money for this unit, the seller is the host, and the buyer counts the events. The form does not state a price, so none is given.

**3. What has no native line**

Nothing in this offer is a brand's presence or objective inside play.

**4. What to confirm**

- The buyer. The form names no brand.
- The entry and redemption terms of unit 1.
- Who counts the entries or redemptions. The form says the buyer.
- Whether the seller is the only host of the gaming site.
- Whether the code is a reward, and who grants it.
- Whether one price covers the sweepstakes and the codes together.

**5. Judgment calls**

None. The placement rests on a stated row (M-16).

**6. What this buyer does not buy**

None.

No questions were asked, so none went unanswered.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.