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
      "item": "A sweepstakes on the seller's gaming site, with a code for the buyer's shop for each entrant",
      "format_id": "U-11",
      "price_basis_id": "P-05",
      "line": "Promotions",
      "compare_with": "Cost per entry or redemption",
      "hosts": ["seller"],
      "counter": "buyer",
      "price_basis": "Entry or redemption",
      "cite": ["M-16", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand (N-12)",
    "Unit 1: the terms of an entry and of a redemption, and what is counted as each",
    "Unit 1: whether the seller also reports other counts, such as impressions or visits. Those would be media engagement (C-3.2)",
    "Unit 1: whether the seller's gaming site has a host besides the seller, because the form lists only the seller",
    "Unit 1: who grants the code, and whether the code carries a reward (N-11)"
  ],
  "instructions_in_input": [],
  "notes": "Buyer: not stated. The buyer pays for unit 1 with money. Unit 1 is placed in promotions because the form names a sweepstakes with codes (M-16). Its price basis is the one that row names, so SR-price-basis statement 1 applies. The form gives no price. This answer gives none, makes no recommendation, and ranks no seller."
}
```

I asked no questions. The buyer is "not stated", but the payer is the buyer, so the buyer's name cannot change where unit 1 goes. The question is listed under "what to confirm."

**Buyer:** not stated.

| Part | Content |
|---|---|
| 1. What it is | Unit 1 is a sweepstakes on the seller's gaming site. Each entrant gets a code for the buyer's shop. Its format is Promotion (U-11) and its price basis is Entry or redemption (P-05). The hosts are the seller. The counter is the buyer. The payer is the buyer, with money. |
| 2. Where it goes | Promotions, compared with cost per entry or redemption (M-16, SR-price-basis). Any attention claim is compared inside this line. |
| 3. No native line | None. |
| 4. What to confirm | The buyer's name. The terms of an entry and of a redemption. Any other counts the seller reports. Whether the seller is the only host. Who grants the code, and whether it carries a reward. |
| 5. Judgment calls | None. The placement rests on M-16. |
| 6. Not bought by this buyer | None. |

No questions were asked, so none went unanswered.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run.
- A model's answer is not a record.