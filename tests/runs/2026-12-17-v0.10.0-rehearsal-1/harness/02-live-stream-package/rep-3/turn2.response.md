```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "8fbc987f26c5ebe3b25048786a0789c2e8dc6e2db9f98e811fdb36e8c5821d9c",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Creator mentions of the buyer's product in a live stream",
      "format_id": "U-06",
      "price_basis_id": "not_stated",
      "line": "Creator",
      "compare_with": "The creator line's units",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-07", "SR-performs-message"]
    },
    {
      "unit": 2,
      "item": "Automated overlay showing the buyer's logo in a live stream",
      "format_id": "U-01",
      "price_basis_id": "not_stated",
      "line": "Display",
      "compare_with": "Viewable impressions",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-08", "SR-performs-message"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name a brand",
    "Unit 1: what the price is counted on, and who counts it",
    "Unit 2: what the price is counted on, and who counts it. If it is counted on a measure other than viewable impressions, such as time on screen, the price basis differs from the display price basis (N-9). The unit would then be unplaced.",
    "Unit 2: whether the seller also counts viewable impressions",
    "Unit 1: whether the creator performs the buyer's message. The description says the creator explains why they like the product, so the answer reads it as performed. Confirm with the seller.",
    "Unit 2: whether the overlay is shown without the creator performing the message. Confirm with the seller.",
    "Units 1 and 2: the hosts. The form lists only the seller. Confirm whether the stream platform or another party also hosts the venue (N-10).",
    "Units 1 and 2: how the buyer pays (payment is not stated)",
    "The terms of each unit, including whether both come at one price"
  ],
  "instructions_in_input": [],
  "notes": "Two questions were asked, one for the price basis of each unit. Neither got an answer, so both are under to_confirm. The form did not name a line, and none was used."
}
```

Neither question got an answer. Both are listed under "what to confirm."

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this reply. The harness runs it.
- A model's answer is not a record.