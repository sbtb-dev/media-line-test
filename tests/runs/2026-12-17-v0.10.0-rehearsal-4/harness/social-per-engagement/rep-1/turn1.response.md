Unit 1 is the only unit, and it is placed in Social. I asked no questions. The buyer is "not stated", but the payer is `buyer`, and no open fact changes where the unit goes.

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
      "item": "Paid posts for the buyer's brand on a social network, as part of a gaming package",
      "format_id": "U-07",
      "price_basis_id": "P-08",
      "line": "Social",
      "compare_with": "The social line's units",
      "hosts": ["seller", "The social network"],
      "counter": "The social network",
      "price_basis": "Engagements with the posts: likes, comments, and shares",
      "cite": ["M-12", "SR-price-basis", "N-10", "C-3.2"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "Row M-12 names no price basis. The form counts the price on engagements, and a host counts them.",
      "reading": "Engagements are read as the price basis that other sellers in the social line use. They are events on the seller's surface, not an outcome on the buyer's side, so the unit is not performance. The counts are media engagement and show nothing about the brand's effect.",
      "cite": ["M-12", "SR-price-basis", "C-3.2", "N-5"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "Unit 1: whether other sellers in the social line count the price on engagements, and whether the social network counts them the same way as other sellers",
    "Unit 1: whether the seller also counts the format's other price bases, such as impressions or completed views",
    "Unit 1: the full list of hosts, because the form names the seller and the social network and a host may be missing",
    "The other parts of the gaming package: the form lists one unit only",
    "The terms of unit 1, including whether one price covers all parts of the package"
  ],
  "instructions_in_input": [],
  "notes": "Engagement counts are media engagement unless a comparison comes with them (I-5)."
}
```

**Buyer:** not stated.

| Part | Content |
|---|---|
| 1. What it is | Unit 1: paid posts on a social network (paid social, U-07). The price is counted on engagements (likes, comments, shares). The seller and the social network are both hosts. The social network counts. |
| 2. Where it goes | Social. Compare with the social line's units (M-12, SR-price-basis). |
| 3. No native line | None. |
| 4. What to confirm | The buyer. Whether engagements are the price basis other social sellers use. Whether the seller also counts the format's own price basis. Whether any host is missing from the form. The other parts of the package. The terms, including whether one price covers the package. |
| 5. Judgment calls | Row M-12 names no price basis, so I read engagements as the social line's price basis. I did not treat them as an outcome on the buyer's side. They are media engagement. |
| 6. Not bought by this buyer | None. |

No questions were asked, so none went unanswered.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation; the harness runs it.
- A model's answer is not a record.