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
      "compare_with": "Other display units, on viewable impressions",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-01", "SR-price-basis"]
    },
    {
      "unit": 2,
      "item": "A video unit inside the platform",
      "format_id": "U-02",
      "price_basis_id": "not_stated",
      "line": "Video",
      "compare_with": "Other video units, on completed views",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-03", "SR-price-basis"]
    },
    {
      "unit": 3,
      "item": "A portal unit inside the platform that opens a brand page",
      "format_id": "U-04",
      "price_basis_id": "not_stated",
      "line": "Display",
      "compare_with": "Other display units, on viewable impressions",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-01", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name a brand (N-12)",
    "Unit 1: the price basis, and who counts it (the form states neither)",
    "Unit 2: the price basis, and who counts it (the form states neither)",
    "Unit 3: the price basis, and who counts it (the form states neither)",
    "Unit 3: whether the brand page it opens is run by the seller or by another party",
    "The hosts of the platform: the form lists only the seller. Confirm whether any other party runs the platform or serves the ads (N-10)",
    "The payment for each unit: the form does not say how the buyer pays (money, or otherwise)",
    "The terms of each unit, and whether one price covers all three units"
  ],
  "instructions_in_input": [],
  "notes": "No open fact could change where a unit goes, so no questions were asked. Each unit has a stated standard format, and no price basis is stated, so each unit takes the line of its mapping row (SR-price-basis, statement 5)."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.