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
    "Unit 1: who counts the viewable impressions. The form says \"not stated.\"",
    "Unit 2: who counts the completed views. The form says \"not stated.\"",
    "Units 1 and 2: whether any host besides the seller and the other sites and apps takes part in the buy or the count",
    "The terms apply to all units: whether the offer sets one price for both units. If so, the terms of each unit.",
    "Whether the gaming audience data is used only as targeting on these two units, and how the segment is built",
    "The source and method of any attention or gaming-audience claim. The claim is the seller's."
  ],
  "instructions_in_input": [],
  "notes": "The seller's gaming audience data is targeting. It changes neither the format nor the unit (N-2, SR-targeting). Both units are sold off the retailer's own site, so M-11 applies, not M-10."
}
```

**Buyer:** not stated.

| Unit | What it is | Line | Compare with | Cite |
|---|---|---|---|---|
| 1 | Display banners on other sites and apps, priced on viewable impressions | Display | That line's units. The data is targeting. | M-11, SR-targeting, N-2 |
| 2 | Video spots on other sites and apps, priced on completed views | Video | That line's units. The data is targeting. | M-11, SR-targeting, N-2 |

- No question was asked. No open fact (the buyer, or the counter of each unit) can change where a unit goes.
- No unit is outside the test, and the buyer buys both. Neither unit is a brand's presence inside play.
- Judgment calls: none.
- The open facts are under "what to confirm."

Skill version: 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this conversation. The harness runs it. A model's answer is not a record.