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
      "compare_with": "Other display units from other sellers, on the same price basis",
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
      "compare_with": "Other video units from other sellers, on the same price basis",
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
      "reason": "The mapping row for platform portal units gives display or video. The form does not say whether the portal unit is shown as an image or as a video, and it states no price basis. The facts of the form do not decide the line.",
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
      "gap": "The form does not say that the unit is sold as \"immersive.\" It says the unit is an image unit inside the platform.",
      "reading": "It is a platform image unit, so the display line applies, as the row for platform formats gives for image units. The format decides the line, and the price basis is compared within the line.",
      "cite": ["M-05", "N-2", "N-7"]
    },
    {
      "unit": 2,
      "gap": "The form does not say that the unit is sold as \"immersive.\" It says the unit is a video unit inside the platform.",
      "reading": "It is a platform video unit, so the video line applies, as the row for platform formats gives for video units. The format decides the line, and the price basis is compared within the line.",
      "cite": ["M-05", "N-2", "N-7"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand",
    "Unit 1: the price basis, and who counts it",
    "Unit 2: the price basis, and who counts it",
    "Unit 3: the price basis, and who counts it",
    "Unit 3: whether the portal unit is shown as an image or as a video",
    "Unit 3: whether the price is counted on installs or actions on the brand page, and by whom",
    "Units 1 to 3: how the buyer pays (the payment is not stated)",
    "Units 1 to 3: whether the seller is the only host of the venue",
    "Units 1 to 3: whether one price covers all three units, and the terms of each unit",
    "Any attention claim: its source and method. It is the seller's claim and is compared within the line."
  ],
  "instructions_in_input": [],
  "notes": "Three questions about the price basis of units 1, 2, and 3 were asked in one round and got no answer. They are listed under to_confirm."
}
```

**The buyer is not stated.** The form names no brand.

| Unit | Format | Line | Compare with | Cite |
|---|---|---|---|---|
| 1 | Display (U-01) | Display | Other display units, on the same price basis | M-05, N-2, N-7 |
| 2 | Video (U-02) | Video | Other video units, on the same price basis | M-05, N-2, N-7 |
| 3 | Portal unit (U-04) | Unplaced | The form does not say if it is an image or a video, and it states no price basis. | M-05, N-2 |

- **Hosts, counter, and price basis.** For all three units, the form gives the seller as the host. The counter and the price basis are "not stated."
- **Not placed from other facts.** A unit that opens a brand page is not a brand's presence inside play. I did not read it as one.
- **Questions.** Three questions about the price basis got no answer. They are under "what to confirm." The list in the answer also holds the other open facts.
- **Not bought and outside the test.** No unit is under "not bought" or "outside the test."

The skill version is 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this reply; the harness runs it. A model's answer is not a record.