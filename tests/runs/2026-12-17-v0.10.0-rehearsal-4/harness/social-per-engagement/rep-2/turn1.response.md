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
      "cite": ["M-12", "SR-price-basis", "C-3.2"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "Row M-12 names no price basis for the social line. The form prices the posts on engagements counted by the social network, which is a host.",
      "reading": "Engagements on the posts are the price basis that other sellers in the social line use. The unit is placed in Social, not unplaced under N-9. If other social sellers do not price on engagements, N-9 applies and the unit is unplaced.",
      "cite": ["M-12", "SR-price-basis", "N-9"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand (N-12)",
    "Unit 1: whether other sellers in the social line price on engagements (likes, comments, shares), and whether the seller also counts the format's own price basis",
    "Unit 1: how the social network defines and counts each engagement, because engagements are counted by a host and are media engagement (C-3.2)",
    "Unit 1: whether the package sets one price for all parts, and the terms of the paid posts",
    "The hosts: whether any host besides the seller and the social network runs the venue"
  ],
  "instructions_in_input": [],
  "notes": "No question was asked. No open fact (the buyer, the seller) changes where the unit goes."
}
```

**Buyer:** not stated. The payer of unit 1 is the buyer, so the unit is placed.

| Unit | Description | Format | Price basis | Hosts | Counter | Line | Compare with | Cite |
|---|---|---|---|---|---|---|---|---|
| 1 | Paid posts for the buyer's brand on a social network, in a gaming package | Paid social (U-07) | Engagements with the posts: likes, comments, and shares | seller; The social network | The social network | Social | The social line's units | M-12, SR-price-basis, C-3.2 |

**Judgment call (unit 1).** Row M-12 names no price basis for social. I read engagements as the price basis that other sellers in the social line use. If they do not, N-9 applies and the unit is unplaced.

**What has no native line:** nothing. **Outside the test:** nothing. **Not bought by this buyer:** nothing.

**What to confirm**
- The buyer.
- Whether other social sellers price on engagements.
- How the social network counts each engagement. The social network is a host, so this is a host count, and it is media engagement (C-3.2).
- The terms of the paid posts, and whether the package has one price for all parts.
- Whether any other host runs the venue.

No questions were asked, so none went unanswered.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run.
- A model's answer is not a record.