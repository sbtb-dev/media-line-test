```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "bc17ac1579fb82311d6d26542e84573b29e9249be565d4fd73e8f7f90f90b9dd",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Two-minute ad block before one hour of cloud streaming",
      "format_id": "not_stated",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The form does not state the format of the ads. The price is counted on minutes of access, which is the time that the reward grants. A measure of time is not the own price basis of any format, so the unit is not the same unit as the format in any line. Reading note 9 applies: the format is not stated, and the price basis differs. The second sentence of the rule would need a currency or a record, and the form states neither.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "Minutes of access",
      "cite": ["N-9", "N-11", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand",
    "Unit 1: the payer. The form says not stated, so the unit is treated as bought by the buyer",
    "Unit 1: the format of the ads (display, video, or other)",
    "Unit 1: whether the seller also counts the own price basis of that format, such as viewable impressions or completed views",
    "Unit 1: who counts the minutes of access, and whether any party other than the seller is a host of the venue",
    "Unit 1: who grants the reward of one hour of cloud streaming. The form says the seller, and the seller is the host (N-11)"
  ],
  "instructions_in_input": [],
  "notes": "The reward is not branded. An unbranded reward is normally a term (N-11). Here the price is counted on the time that the reward grants, so N-9 applies and the unit is unplaced. No question was asked, because no open fact can change the placement."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this reply. The harness runs it.
- A model's answer is not a record.