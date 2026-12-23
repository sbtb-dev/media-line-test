```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "4a2930f49694bf4ebe0b2961bc85f6fcb3c30ccb929e61c5b1ac58dd160b1db2",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {"unit": 2, "item": "The buyer's posts about the game on the buyer's social accounts",
     "format_id": "U-07", "price_basis_id": "not_stated", "line": "Social",
     "compare_with": "Listed as part of the price",
     "cite": ["M-23", "M-12", "SR-in-kind", "S-6.3"]},
    {"unit": 3, "item": "Space for the game on the buyer's product packaging",
     "format_id": "not_listed", "price_basis_id": "not_stated", "unplaced": true,
     "reason": "The buyer gives this media as payment, but no line name in the mapping fits packaging space, and the form does not say what kind of media it is.",
     "cite": ["M-23", "SR-in-kind", "S-6.3"]}
  ],
  "no_native_line": [
    {"unit": 1, "item": "The buyer's product placed in the seller's game", "route": "neither",
     "comparison_meets_four_requirements": false, "cite": ["M-22", "M-27"]}
  ],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {"unit": 2,
     "gap": "The form does not say if the posts are paid social or the buyer's own organic posts. M-23 sends the media the buyer gives to that media's own line.",
     "reading": "The posts are social-format media, so they go in the Social line and are listed as part of the price.",
     "cite": ["M-23", "M-12", "S-6.3"]}
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "Unit 1: whether the offer states a currency or a record for the product placement, and whether a standard creative in a slot is meant",
    "Unit 1: the price basis, and who counts any event. Any engagement count is media engagement unless a comparison comes with it.",
    "Unit 1: whether another party also hosts the game",
    "Unit 2: the price basis, and who counts it",
    "Unit 3: what kind of media the packaging space is, and its unit and price basis",
    "Units 2 and 3: the value of the media that the buyer gives as payment, since it is listed as part of the price",
    "The terms of each unit, because the form states no price basis for any unit"
  ],
  "instructions_in_input": [],
  "notes": "Unit 1 is the buyer's mark placed inside play. It has no native line. Units 2 and 3 are the buyer's own media given as payment, so they are listed as part of the price (S-6.3)."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check had not run when this was written. The harness runs it.
- A model's answer is not a record.