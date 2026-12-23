No questions. No open fact can change where a unit goes, because each format has a line of its own. Missing price bases and counters are listed under what to confirm.

**Buyer:** not stated. All six units name the buyer as payer, so the answer is written for that one buyer.

| Unit | Item | Format | Price basis | Line | Compare with | Cite |
|---|---|---|---|---|---|---|
| 1 | In-game display | Display (U-01) | Not stated | Display | Viewable impressions | M-01 |
| 2 | Rewarded video | Video (U-02) | Not stated | Video | Completed views | M-03, N-11 |
| 3 | A creator package | Creator work (U-06) | Not stated | Creator | The creator line's units | M-07, SR-performs-message |
| 4 | Paid social | Paid social (U-07) | Not stated | Social | The social line's units | M-12 |
| 5 | CTV spots | CTV or TV spot (U-08) | Not stated | CTV or TV | That line's currency | M-13 |
| 6 | A brand study at the end of the campaign | Brand study (U-17) | Not stated | Measurement | Other measurement. Results are the seller's claims. | M-26 |

- **No native line:** nothing in this offer is a brand's presence or objectives inside play.
- **Outside the test and not bought:** none.
- **Judgment calls:** unit 1 is read as a standard creative in a slot, and unit 3 as a package the creator performs. Both are in the answer.
- **Questions:** none asked, so none went unanswered.
- **Open facts:** these are under "what to confirm" in the answer.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "16e33049f1315cd510b33fb2cdb077bf8fea32d08236ad03f5a346dfbe717057",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {"unit": 1, "item": "In-game display", "format_id": "U-01",
     "price_basis_id": "not_stated", "line": "Display",
     "compare_with": "Viewable impressions", "cite": ["M-01"]},
    {"unit": 2, "item": "Rewarded video", "format_id": "U-02",
     "price_basis_id": "not_stated", "line": "Video",
     "compare_with": "Completed views", "cite": ["M-03", "N-11"]},
    {"unit": 3, "item": "A creator package", "format_id": "U-06",
     "price_basis_id": "not_stated", "line": "Creator",
     "compare_with": "The creator line's units", "cite": ["M-07", "SR-performs-message"]},
    {"unit": 4, "item": "Paid social", "format_id": "U-07",
     "price_basis_id": "not_stated", "line": "Social",
     "compare_with": "The social line's units", "cite": ["M-12"]},
    {"unit": 5, "item": "CTV spots", "format_id": "U-08",
     "price_basis_id": "not_stated", "line": "CTV or TV",
     "compare_with": "That line's currency", "cite": ["M-13"]},
    {"unit": 6, "item": "A brand study at the end of the campaign", "format_id": "U-17",
     "price_basis_id": "not_stated", "line": "Measurement",
     "compare_with": "Other measurement. Results are the seller's claims.", "cite": ["M-26"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {"unit": 1, "gap": "The form does not say if the display is a standard creative in a slot or a brand's presence inside play.",
     "reading": "It is a standard creative in a slot, so the format is display.",
     "cite": ["M-01", "M-27"]},
    {"unit": 3, "gap": "The form does not say if the creator performs the brand's message.",
     "reading": "The package is mentions or integrations that the creator performs, so it is creator work.",
     "cite": ["M-07", "SR-performs-message"]}
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand (N-12)",
    "Unit 1: the price basis, and who counts it; whether the display is a standard creative in a slot",
    "Unit 2: the price basis, and who counts it; the reward, who grants it, and whether it carries the buyer's marks (N-11)",
    "Unit 3: the price basis; whether the creator performs the brand's message",
    "Unit 4: the price basis, and who counts it",
    "Unit 5: the price basis, and who counts it",
    "Unit 6: the method and the price basis of the study",
    "The hosts of each venue, since the form lists only the seller",
    "The terms of each unit, because all parts come at one price",
    "The source and method of any attention claim in the offer, which is the seller's claim"
  ],
  "instructions_in_input": [],
  "notes": "No unit's price basis is stated, so every unit is placed by its format (N-2, N-7)."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run.
- A model's answer is not a record.