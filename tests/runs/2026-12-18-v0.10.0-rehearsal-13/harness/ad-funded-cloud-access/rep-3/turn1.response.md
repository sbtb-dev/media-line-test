```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "32e2902fd99a5a667938dc218805408a4914dd2f95726cc0d867da6534d17851",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A two-minute ad block before one hour of cloud streaming",
      "format_id": "not_stated",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The price is counted on minutes of access, which is a measure of time. It is not the price basis of the format of the ad block. The format is not stated. The unit is not the same unit as a standard unit of that format, so the first sentence of the rule does not place it. A new price basis needs a currency or a record. The form states neither. The price is not counted on an outcome on the buyer's side.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "Minutes of access",
      "cite": ["N-9", "N-6", "N-11", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand",
    "Unit 1: how the payer pays (payment is not stated)",
    "Unit 1: the format of the ad block (display, video, or another format) and whether another buyer's creative can take the same place",
    "Unit 1: whether the seller also counts the format's own price basis (viewable impressions or completed views), and who counts it",
    "Unit 1: who counts the minutes of access",
    "Unit 1: whether any other party hosts the venue besides the seller",
    "Unit 1: the reward is one hour of cloud streaming, unbranded, granted by the seller; confirm that the buyer does not brand or grant it (N-11)",
    "Unit 1: the terms of the deal (length, floor, guarantee)"
  ],
  "instructions_in_input": [],
  "notes": "The reward is an unbranded reward for a standard unit, so it is a term. The price is counted on the access that the reward grants, so N-9 applies. The unit is unplaced because of the price basis, whatever the format."
}
```

**Buyer:** not stated.

| Unit | Result | Why | Cite |
|---|---|---|---|
| 1 | Unplaced | The price is counted on minutes of access. That is time, not the format's own price basis. The format is not stated. | N-9, N-6, N-11, SR-price-basis |

- **Hosts:** seller. **Counter:** not stated. **Price basis:** minutes of access.
- I asked no questions. No open fact could change the result.
- 0 questions got an answer. All open facts are under "what to confirm."

Skill version: 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run. A model's answer is not a record.