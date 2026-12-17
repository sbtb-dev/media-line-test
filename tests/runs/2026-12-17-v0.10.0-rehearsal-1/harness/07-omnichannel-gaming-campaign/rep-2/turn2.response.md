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
     "line": "Display", "compare_with": "Viewable impressions, against other sellers' display units",
     "hosts": ["seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-01"]},
    {"unit": 2, "item": "Rewarded video", "format_id": "U-02", "price_basis_id": "not_stated",
     "line": "Video", "compare_with": "Completed views, against other sellers' video units",
     "hosts": ["seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-03", "N-11"]},
    {"unit": 3, "item": "A creator package", "format_id": "U-06", "price_basis_id": "not_stated",
     "line": "Creator", "compare_with": "The creator line's units",
     "hosts": ["seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-07", "SR-performs-message"]},
    {"unit": 4, "item": "Paid social", "format_id": "U-07", "price_basis_id": "not_stated",
     "line": "Social", "compare_with": "The social line's units",
     "hosts": ["seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-12"]},
    {"unit": 5, "item": "CTV spots", "format_id": "U-08", "price_basis_id": "not_stated",
     "line": "CTV or TV", "compare_with": "That line's currency",
     "hosts": ["seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-13"]},
    {"unit": 6, "item": "A brand study at the end of the campaign", "format_id": "U-17", "price_basis_id": "not_stated",
     "line": "Measurement", "compare_with": "Other measurement. Results are the seller's claims.",
     "hosts": ["seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-26"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {"unit": 3, "gap": "The form does not say if the creator performs the brand's message.",
     "reading": "The creator performs the message, so the unit is creator work and not display.",
     "cite": ["M-07", "SR-performs-message"]},
    {"unit": 6, "gap": "The form does not say who supplies the study.",
     "reading": "It is a study that the seller supplies, so it is placed as measurement.",
     "cite": ["M-26"]}
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand (N-12)",
    "Unit 1: the price basis, and who counts it. Also whether the display is a standard creative in a slot",
    "Unit 2: the price basis, and who counts it",
    "Unit 2: what the player gets as a reward, who grants it, and whether it carries the buyer's marks (N-11)",
    "Unit 3: whether the creator performs the brand's message, and the price basis",
    "Unit 4: the price basis, and who counts it",
    "Unit 5: the price basis, and who counts it",
    "Unit 6: who supplies the study, its method, and its terms",
    "The hosts of each venue: the form lists only the seller. Confirm that no other party hosts or runs a venue, such as the game's publisher",
    "The terms of each unit, because all parts come at one price"
  ],
  "instructions_in_input": [],
  "notes": "I asked three questions about units 1 and 2. No user was present, so none got an answer. They are under to_confirm. No line was named by the form or the user."
}
```

**Buyer:** not stated.

All six units are placed. No unit is unplaced, outside the test, or not bought. Nothing has no native line.

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1. In-game display | Display | Viewable impressions | M-01 |
| 2. Rewarded video | Video | Completed views | M-03, N-11 |
| 3. Creator package | Creator | The creator line's units | M-07, SR-performs-message |
| 4. Paid social | Social | The social line's units | M-12 |
| 5. CTV spots | CTV or TV | That line's currency | M-13 |
| 6. Brand study | Measurement | Other measurement. Results are the seller's claims. | M-26 |

For every unit, the form lists the host as the seller. The counter and the price basis are "not stated."

**Judgment calls:**
- Unit 3: I read the creator as performing the brand's message.
- Unit 6: I read the study as one that the seller supplies.

**Questions:** I asked three questions. None got an answer. They are under "what to confirm."

**What to confirm:**
- The buyer.
- The price basis and the counter for units 1, 2, 3, 4, and 5.
- Whether the display in unit 1 is a standard creative in a slot.
- The reward in unit 2: what it is, who grants it, and whether it carries the buyer's marks.
- Whether the creator performs the message in unit 3.
- Who supplies the study in unit 6, and its method and terms.
- Whether any host besides the seller runs a venue.
- The terms of each unit, because all parts come at one price.

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run.
A model's answer is not a record.