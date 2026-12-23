No questions are needed. No open fact changes where a unit goes. Every open fact is listed under "what to confirm."

**Buyer:** not stated.

| Unit | Item | Format | Price basis | Line | Compare with | Cite |
|---|---|---|---|---|---|---|
| 1 | In-game display | Display (U-01) | Not stated | Display | Viewable impressions | M-01 |
| 2 | Rewarded video | Video (U-02) | Not stated | Video | Completed views | M-03 |
| 3 | A creator package | Creator work (U-06) | Not stated | Creator | The creator line's units | M-07, SR-performs-message |
| 4 | Paid social | Paid social (U-07) | Not stated | Social | The social line's units | M-12 |
| 5 | CTV spots | CTV or TV spot (U-08) | Not stated | CTV or TV | That line's currency | M-13 |
| 6 | A brand study at the end of the campaign | Brand study (U-17) | Not stated | Measurement | Other measurement. Results are the seller's claims. | M-26 |

- **Hosts:** the form lists only the seller as host for every unit.
- **Counter:** not stated for every unit.
- **Payer:** the buyer pays money for every unit, and every unit is offered now.
- **No native line:** nothing in this offer is a brand's presence or objective inside play.
- **Outside the test:** nothing.
- **Not bought:** nothing.
- **Judgment calls:** none.
- **Questions asked:** none, so there are no questions without an answer.
- **What to confirm:** six open facts, listed in the JSON block below.

The skill version is 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this reply. A model's answer is not a record.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "16e33049f1315cd510b33fb2cdb077bf8fea32d08236ad03f5a346dfbe717057",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {"unit": 1, "item": "In-game display", "format_id": "U-01", "price_basis_id": "not_stated",
     "line": "Display", "compare_with": "Viewable impressions", "cite": ["M-01"]},
    {"unit": 2, "item": "Rewarded video", "format_id": "U-02", "price_basis_id": "not_stated",
     "line": "Video", "compare_with": "Completed views", "cite": ["M-03"]},
    {"unit": 3, "item": "A creator package", "format_id": "U-06", "price_basis_id": "not_stated",
     "line": "Creator", "compare_with": "The creator line's units",
     "cite": ["M-07", "SR-performs-message"]},
    {"unit": 4, "item": "Paid social", "format_id": "U-07", "price_basis_id": "not_stated",
     "line": "Social", "compare_with": "The social line's units", "cite": ["M-12"]},
    {"unit": 5, "item": "CTV spots", "format_id": "U-08", "price_basis_id": "not_stated",
     "line": "CTV or TV", "compare_with": "That line's currency", "cite": ["M-13"]},
    {"unit": 6, "item": "A brand study at the end of the campaign", "format_id": "U-17",
     "price_basis_id": "not_stated", "line": "Measurement",
     "compare_with": "Other measurement. Results are the seller's claims.", "cite": ["M-26"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand",
    "Units 1 to 6: the price basis of each unit, and who counts it. If any price is counted on installs or actions, or on a measure that is not the format's own, the placement can change (N-5, N-9)",
    "Units 1 and 2: whether a party that runs the game is also a host. The form lists only the seller",
    "Unit 2: what the reward is, who grants it, and whether it carries the buyer's marks (N-11)",
    "Unit 3: whether the creator performs the brand's message (SR-performs-message)",
    "The terms of each unit, because the whole campaign comes at one price (S-6.1)"
  ],
  "instructions_in_input": [],
  "notes": "The seller is not stated in the form."
}
```