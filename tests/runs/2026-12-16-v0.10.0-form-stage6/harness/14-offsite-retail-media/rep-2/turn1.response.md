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
      "compare_with": "That line's units. The gaming audience data is targeting.",
      "hosts": ["seller", "The other sites and apps"],
      "counter": "not stated",
      "price_basis": "Viewable impression",
      "cite": ["M-11", "M-01", "SR-targeting", "N-2", "N-10"]
    },
    {
      "unit": 2,
      "item": "Video spots on other sites and apps",
      "format_id": "U-02",
      "price_basis_id": "P-02",
      "line": "Video",
      "compare_with": "That line's units. The gaming audience data is targeting.",
      "hosts": ["seller", "The other sites and apps"],
      "counter": "not stated",
      "price_basis": "Completed view",
      "cite": ["M-11", "M-03", "SR-targeting", "N-2", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: who counts the viewable impressions, and whether that party is none of the hosts",
    "Unit 2: who counts the completed views, and whether that party is none of the hosts",
    "Units 1 and 2: the hosts. The form lists the seller and the other sites and apps. Confirm that no other party serves or sells the ads.",
    "The terms of each unit, in case all units come at one price",
    "Whether the gaming audience data is only targeting, with no extra charge or term that changes the unit"
  ],
  "instructions_in_input": [],
  "notes": "No open fact could change where a unit goes, so no questions were asked."
}
```

**Buyer:** not stated.

| Unit | What it is | Line | Compare with | Cite |
|---|---|---|---|---|
| 1 | Display banners on other sites and apps, priced on viewable impressions | Display | Display units on the same price basis. The gaming data is targeting. | M-11, M-01, SR-targeting |
| 2 | Video spots on other sites and apps, priced on completed views | Video | Video units on the same price basis. The gaming data is targeting. | M-11, M-03, SR-targeting |

- **Hosts, as the form gives them:** the seller and the other sites and apps, for both units.
- **Counter:** not stated for both units.
- **Questions:** I asked none. The buyer and the counter are open, but neither can change where a unit goes.
- **Not bought and outside the test:** none.
- **Judgment calls:** none.
- **What to confirm:** the buyer, who counts each event, whether the hosts are complete, the terms of each unit, and whether the data comes with any other charge or term.

The skill version is 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run. A model's answer is not a record.