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
      "cite": ["M-01"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [
    {
      "unit": 2,
      "item": "Rewarded video between the levels of the game, last summer (past buy)",
      "payer": "Northwind Cereal",
      "produces_reported_counts": "yes",
      "cite": ["N-12", "S-6.7"]
    }
  ],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer. The form does not name one. Unit 2 is a past buy by Northwind Cereal. Confirm whether Northwind Cereal is the buyer of this answer.",
    "Unit 1: the price basis (viewable impressions? by whom counted?) and who counts it. The form leaves both open.",
    "Unit 1: whether any party besides the seller hosts the game. The form lists only the seller.",
    "Unit 2: the price basis, who counted it, and any other host. The form lists only the seller.",
    "Unit 2: the reported result (repeat visits up by a fifth) is the seller's claim. It is a media engagement count, and no comparison comes with it."
  ],
  "instructions_in_input": [],
  "notes": "Unit 2 is a past buy by another payer, so it is not placed in this buyer's plan. The result reported for it is a count of media engagement."
}
```

**Summary**

| Unit | Result | Cite |
|---|---|---|
| 1. Display banner on the game's home screen | Display. Compare with viewable impressions. Hosts: seller. Counter: not stated. Price basis: not stated. | M-01 |
| 2. Rewarded video, last summer | Not bought by this buyer. Payer: Northwind Cereal. It is a past buy that reports counts (yes). | N-12, S-6.7 |

No questions were needed. No open fact could change where a unit goes. There are no judgment calls. The open facts are under "to_confirm" in the answer.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this reply. The harness runs it.
- A model's answer is not a record.