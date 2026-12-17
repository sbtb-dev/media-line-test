```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "bf726d41da39660b22fc4c1b79e94e660f29e5ea5969978d48a0374155d12a75",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Display banners on other sites and apps",
      "format_id": "U-01",
      "price_basis_id": "P-01",
      "line": "Display",
      "compare_with": "That line's units. The data is targeting.",
      "hosts": ["seller", "The other sites and apps"],
      "counter": "not stated",
      "price_basis": "Viewable impression",
      "cite": ["M-11", "SR-targeting", "N-2"]
    },
    {
      "unit": 2,
      "item": "Video spots on other sites and apps",
      "format_id": "U-02",
      "price_basis_id": "P-02",
      "line": "Video",
      "compare_with": "That line's units. The data is targeting.",
      "hosts": ["seller", "The other sites and apps"],
      "counter": "not stated",
      "price_basis": "Completed view",
      "cite": ["M-11", "SR-targeting", "N-2"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: who counts the viewable impressions. The form does not say. A count by the seller or by the other sites and apps is a host count",
    "Unit 2: who counts the completed views. The form does not say. A count by the seller or by the other sites and apps is a host count",
    "Whether the seller's first-party gaming audience data is applied to both units, and how the segment is built. The data is targeting, not a unit (SR-targeting)",
    "The terms of each unit, if all parts come at one price",
    "Whether the form lists every host of the other sites and apps"
  ],
  "instructions_in_input": [],
  "notes": "Both units are the retailer's offsite media sold with its gaming audience data (M-11). The format of each unit decides its line: display goes to Display, and video goes to Video."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.