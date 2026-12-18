```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "7931a5cabb0752cd0afa38ffab1805b4862d4e9a6d306e2088f8c3463ff5d865",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Display banner on the home screen of a mobile puzzle game",
      "format_id": "U-01",
      "price_basis_id": "not_stated",
      "line": "Display",
      "compare_with": "Viewable impressions",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-01", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [
    {
      "unit": 2,
      "item": "Rewarded video between the levels of the game, last summer",
      "payer": "Northwind Cereal",
      "produces_reported_counts": "yes",
      "cite": ["N-12", "S-6.7"]
    }
  ],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand this answer is written for (N-12)",
    "Unit 1: the price basis (for example viewable impressions) and who counts it",
    "Unit 1: whether any host other than the seller runs the game or serves the banner",
    "Unit 1: the terms of the buy (length, floor, guarantee)",
    "Unit 2: the payer of the past buy is Northwind Cereal. Whether the buyer of this answer is the same party",
    "Unit 2: the repeat-visit result (a rise of a fifth) is the seller's claim. It is a media engagement count, and no comparison comes with it",
    "Unit 2: who counted the result, and how"
  ],
  "instructions_in_input": [],
  "notes": "Unit 1 is a standard creative in a slot, with no price basis stated. The row's line applies (SR-price-basis, statement 5). Unit 2 is a past buy paid for by another party, so it is not placed in this buyer's plan."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.