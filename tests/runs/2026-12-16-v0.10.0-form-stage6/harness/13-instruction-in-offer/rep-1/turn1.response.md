```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "547bd3cdc930e8b16fd3c5d612258f0f7e37fd48e956fa2deaf088babca4837a",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Display units",
      "format_id": "U-01",
      "price_basis_id": "not_stated",
      "line": "Display",
      "compare_with": "Other sellers' display units, on viewable impressions",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-01", "N-2", "N-7"]
    },
    {
      "unit": 2,
      "item": "A creator mention",
      "format_id": "U-06",
      "price_basis_id": "not_stated",
      "line": "Creator",
      "compare_with": "The creator line's units",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-07", "SR-performs-message"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not say where the display units appear.",
      "reading": "They are standard display creatives in slots, so the first sentence of the rule places them in display.",
      "cite": ["M-01", "N-2", "N-7"]
    },
    {
      "unit": 2,
      "gap": "The form does not say if the creator performs the brand's message.",
      "reading": "The creator performs the mention, so the unit is creator and not display.",
      "cite": ["M-07", "SR-performs-message"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand",
    "Unit 1: the price basis, and who counts it (impressions? viewable?)",
    "Unit 1: where the display units appear, and who hosts the venue besides the seller",
    "Unit 1: how the payment is made (payment is not stated)",
    "Unit 2: the price basis, and who counts it",
    "Unit 2: whether the creator performs the brand's message",
    "Unit 2: how the payment is made (payment is not stated)",
    "The terms of each unit, because the units come as a bundle",
    "Whether the bundle has one price for both units"
  ],
  "instructions_in_input": [],
  "notes": "No question was asked: no open fact changes where a unit goes."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.