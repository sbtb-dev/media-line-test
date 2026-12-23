```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "58145ecfc5574273d0eed309df278cc59d7fe2830f4a9c89d8975f63f70ccd08",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "An image unit inside the platform",
      "format_id": "U-01",
      "price_basis_id": "not_stated",
      "line": "Display",
      "compare_with": "Other display units, on the same price basis",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-05", "N-2", "N-7"]
    },
    {
      "unit": 2,
      "item": "A video unit inside the platform",
      "format_id": "U-02",
      "price_basis_id": "not_stated",
      "line": "Video",
      "compare_with": "Other video units, on the same price basis",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-05", "N-2", "N-7"]
    },
    {
      "unit": 3,
      "item": "A portal unit inside the platform that opens a brand page",
      "format_id": "U-04",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "The row for platform formats gives display or video. The form does not say which of the two the portal unit is, and the price basis is not stated.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-05"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not say that the unit is sold as immersive or under a gaming label.",
      "reading": "The unit is an image format in a platform. The row for platform formats (M-05) covers it, and the image format decides display.",
      "cite": ["M-05", "N-2", "N-7"]
    },
    {
      "unit": 2,
      "gap": "The form does not say that the unit is sold as immersive or under a gaming label.",
      "reading": "The unit is a video format in a platform. The row for platform formats (M-05) covers it, and the video format decides video.",
      "cite": ["M-05", "N-2", "N-7"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "Unit 1: the price basis, and who counts it",
    "Unit 2: the price basis, and who counts it",
    "Unit 3: the price basis, and who counts it",
    "Unit 3: whether the portal unit is a display unit or a video unit",
    "Unit 3: whether the portal unit is a standard creative in a slot, or a brand's presence inside play",
    "Units 1 to 3: how the buyer pays (the payment is not stated)",
    "Units 1 to 3: whether the platform is run by a party other than the seller, because then that party is also a host",
    "Whether the units are sold under a gaming or an immersive label, and whether one price covers all three units"
  ],
  "instructions_in_input": [],
  "notes": "No user was present to answer. The three questions about the price basis and the counter got no answer, so they are listed under to_confirm."
}
```

Three questions got no answer. They are under "what to confirm."

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.