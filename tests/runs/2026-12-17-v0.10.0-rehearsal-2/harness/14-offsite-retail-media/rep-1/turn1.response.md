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
      "compare_with": "Other display units priced on viewable impressions. The gaming audience data is targeting.",
      "hosts": ["seller", "The other sites and apps"],
      "counter": "not stated",
      "price_basis": "Viewable impression",
      "cite": ["M-11", "SR-targeting"]
    },
    {
      "unit": 2,
      "item": "Video spots on other sites and apps",
      "format_id": "U-02",
      "price_basis_id": "P-02",
      "line": "Video",
      "compare_with": "Other video units priced on completed views. The gaming audience data is targeting.",
      "hosts": ["seller", "The other sites and apps"],
      "counter": "not stated",
      "price_basis": "Completed view",
      "cite": ["M-11", "SR-targeting"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: who counts the viewable impressions. The counter is not stated.",
    "Unit 2: who counts the completed views. The counter is not stated.",
    "Units 1 and 2: whether the hosts listed are all the hosts of the venues",
    "Units 1 and 2: whether the audience data is priced separately or inside the unit price, and the terms of the data",
    "Units 1 and 2: the source and method of the first-party gaming audience data. The data is the seller's claim."
  ],
  "instructions_in_input": [],
  "notes": "The audience data is targeting on the line that carries each unit. It does not change the format or the unit."
}
```

**Buyer:** not stated.

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Display | Other display units on viewable impressions. The gaming data is targeting. | M-11, SR-targeting |
| 2 | Video | Other video units on completed views. The gaming data is targeting. | M-11, SR-targeting |

I asked no questions. The buyer and the counters are not stated, but neither can change where a unit goes. They are listed under "what to confirm." I made no judgment calls, and no unit is outside the test or not bought by this buyer.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.