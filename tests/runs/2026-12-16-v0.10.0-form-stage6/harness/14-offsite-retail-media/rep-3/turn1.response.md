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
      "compare_with": "That line's units, on viewable impressions. The gaming audience data is targeting.",
      "hosts": ["seller", "The other sites and apps"],
      "counter": "not stated",
      "price_basis": "Viewable impression",
      "cite": ["M-11", "M-01", "SR-targeting", "N-2"]
    },
    {
      "unit": 2,
      "item": "Video spots on other sites and apps",
      "format_id": "U-02",
      "price_basis_id": "P-02",
      "line": "Video",
      "compare_with": "That line's units, on completed views. The gaming audience data is targeting.",
      "hosts": ["seller", "The other sites and apps"],
      "counter": "not stated",
      "price_basis": "Completed view",
      "cite": ["M-11", "M-03", "SR-targeting", "N-2"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand (N-12)",
    "Unit 1: who counts the viewable impressions, and whether that party is none of the hosts",
    "Unit 2: who counts the completed views, and whether that party is none of the hosts",
    "Units 1 and 2: whether the hosts are all listed, in addition to the seller and the other sites and apps",
    "Whether the gaming audience data is sold only as targeting, or is also priced as a unit of its own",
    "Whether the offer sets one price for both units. If so, the terms of each unit."
  ],
  "instructions_in_input": [],
  "notes": "Both units are offsite media sold with the retailer's gaming audience data. The data is targeting and does not change the format or the unit."
}
```

**Buyer:** not stated.

| Unit | Format | Price basis | Line | Compare with | Cite |
|---|---|---|---|---|---|
| 1. Display banners on other sites and apps | Display (U-01) | Viewable impression | Display | That line's units. The data is targeting. | M-11, M-01, SR-targeting, N-2 |
| 2. Video spots on other sites and apps | Video (U-02) | Completed view | Video | That line's units. The data is targeting. | M-11, M-03, SR-targeting, N-2 |

- **Hosts:** for both units, the seller and the other sites and apps.
- **Counter:** not stated for both units.
- **Questions asked:** none. No open fact could change where a unit goes.
- **No native line:** nothing here is a brand's presence or objectives inside play.
- **Judgment calls:** none. Every placement rests on a stated row, note, or rule.
- **Not bought by this buyer:** none. Nothing is outside the test.

**What to confirm:**
- The buyer.
- Who counts each event, and whether that party is none of the hosts.
- Whether all hosts are listed.
- Whether the audience data is also priced as a unit of its own.
- Whether one price covers both units.

This is version 0.10.0 of the skill. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run here; the harness runs it. A model's answer is not a record.