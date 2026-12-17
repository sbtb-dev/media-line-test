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
      "compare_with": "The display line's units, the same format on the same price basis",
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
      "compare_with": "The video line's units, the same format on the same price basis",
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
      "reason": "Row M-05 gives display or video for a portal unit. The form does not say if the portal unit is shown as an image or as a video, so its facts do not decide one line.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-05", "N-2"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not say that the unit is sold as \"immersive\". Row M-05 covers platform formats sold that way.",
      "reading": "The unit is a standard image creative inside the platform. The format decides the line, by the first sentence of the rule: display.",
      "cite": ["M-05", "N-2", "N-7"]
    },
    {
      "unit": 2,
      "gap": "The form does not say that the unit is sold as \"immersive\". Row M-05 covers platform formats sold that way.",
      "reading": "The unit is a standard video creative inside the platform. The format decides the line, by the first sentence of the rule: video.",
      "cite": ["M-05", "N-2", "N-7"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand",
    "Unit 1: the price basis, and who counts it",
    "Unit 2: the price basis, and who counts it",
    "Unit 3: the price basis, and who counts it",
    "Unit 3: whether the portal unit is shown as an image or as a video, because this decides display or video",
    "Unit 3: what the brand page is and who runs it",
    "Units 1 to 3: the payment of each unit: money, in kind, or other",
    "Units 1 to 3: whether the seller is the only host of the platform, because the form lists only the seller",
    "Units 1 to 3: whether the offer sets one price for all units, and the terms of each unit",
    "Units 1 to 3: whether the seller also counts viewable impressions or completed views"
  ],
  "instructions_in_input": [],
  "notes": "The three questions about the price basis and the counter got no answer. They are under to_confirm."
}
```

The three questions got no answer. They are under "what to confirm."

- Version 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this reply. The harness runs it.
- A model's answer is not a record.