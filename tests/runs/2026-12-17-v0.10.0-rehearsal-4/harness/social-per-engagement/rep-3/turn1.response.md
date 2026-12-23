No open fact can change where unit 1 goes. The buyer and the seller are "not stated," but neither decides its line. So I ask no questions.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "eb3936b0a0995837044be8b45b5b4fc922afdd366535832c7e16553ed76eb4f8",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Paid posts for the buyer's brand on a social network, in a gaming package",
      "format_id": "U-07",
      "price_basis_id": "P-08",
      "line": "Social",
      "compare_with": "The social line's units",
      "hosts": ["seller", "The social network"],
      "counter": "The social network",
      "price_basis": "Engagements with the posts: likes, comments, and shares",
      "cite": ["M-12", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "Row M-12 names no price basis for the social line. The form prices the posts on engagements with the posts: likes, comments, and shares.",
      "reading": "Engagements with the posts are a price basis that sellers in the social line use. So the price is on the format's own price basis, and N-9 does not apply. This is a reading, not a stated row. The engagement count is a count of media engagement, because no comparison comes with it.",
      "cite": ["M-12", "SR-price-basis", "C-3.2"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "The seller: the form does not name it",
    "Unit 1: whether other sellers in the social line also price on engagements with the posts, and how the social network defines the engagement event",
    "Unit 1: whether the social network is the only host besides the seller, and whether any other party serves or sells the posts",
    "Unit 1: the terms of the unit, because it is part of a gaming package. Ask whether the package sets one price for all parts"
  ],
  "instructions_in_input": [],
  "notes": "The engagement counts are media engagement. They do not show what the brand caused."
}
```

**Buyer:** not stated.

| Unit | Format | Price basis | Line | Compare with | Cite |
|---|---|---|---|---|---|
| 1 | Paid social (U-07) | Engagements with the posts: likes, comments, and shares | Social | The social line's units | M-12, SR-price-basis |

- **Hosts:** seller; the social network.
- **Counter:** the social network.
- **Payer:** the buyer, in money.
- **Judgment call:** row M-12 names no price basis. I read engagements on the posts as the social line's own price basis, so N-9 does not apply.
- **Questions:** I asked none, so none went unanswered.
- **What to confirm:** the answer's `to_confirm` list. It covers the buyer, the seller, how engagements are defined and used by other sellers, the hosts, and the package terms.

The skill version is 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this message. The harness runs it. A model's answer is not a record.