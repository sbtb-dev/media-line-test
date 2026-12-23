```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "4a2930f49694bf4ebe0b2961bc85f6fcb3c30ccb929e61c5b1ac58dd160b1db2",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 2,
      "item": "The buyer's posts about the game on the buyer's social accounts",
      "format_id": "U-07",
      "price_basis_id": "not_stated",
      "line": "Social",
      "compare_with": "The social line's units. The posts are media the buyer gives as payment, so they are listed as part of the price.",
      "hosts": ["buyer"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-23", "M-12", "SR-in-kind", "S-6.3"]
    },
    {
      "unit": 3,
      "item": "Space for the game on the buyer's product packaging",
      "format_id": "not_listed",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "The buyer gives this space as payment, so it is listed as part of the price. The form does not state its format or price basis, and no line name in the mapping fits packaging space.",
      "hosts": ["buyer"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-23", "SR-in-kind", "S-6.3"]
    }
  ],
  "no_native_line": [
    {
      "unit": 1,
      "item": "The buyer's product placed in the seller's game",
      "route": "neither",
      "comparison_meets_four_requirements": false,
      "hosts": ["seller"],
      "counter": "not stated",
      "cite": ["M-27", "M-22", "SR-payments"]
    }
  ],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 2,
      "gap": "The form calls the posts 'social posts' on the buyer's own accounts. M-12 names paid social inside a package, not posts on the buyer's accounts that the buyer gives as payment.",
      "reading": "M-23 sends media given as payment to that media's line. The posts are read as the social line's unit (U-07).",
      "cite": ["M-23", "M-12", "S-6.3"]
    },
    {
      "unit": 3,
      "gap": "Packaging space is not a format in the unit list. No mapping row names a line for it.",
      "reading": "M-23 sends it to 'that media's line', but no line name fits, so the unit is unplaced and not forced into a line.",
      "cite": ["M-23", "S-6.3"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand",
    "The seller: the form names none",
    "Unit 1: whether the seller states a currency (a defined event counted the same way by a party that is none of the hosts) or a record (a comparison that meets the four requirements). The form states neither.",
    "Unit 1: whether the product appears as a standard creative in a slot, which would be display or video (M-01), or as a brand's presence in game content, as the form now reads it",
    "Unit 1: the price basis, and who counts it. Any engagement count the seller reports is media engagement, unless a comparison comes with it.",
    "Unit 2: the price basis, and who counts it",
    "Unit 2: whether the buyer's posts are a performance of the game's message or only a graphic or link",
    "Unit 3: the format of the packaging space, what the buyer prints or places there, and the price basis, so that the unit can be placed",
    "The terms of the exchange: the media given as payment (units 2 and 3) is listed as part of the price (S-6.3). Confirm its length, amount, and timing, with no fee paid, as the form states.",
    "Whether the seller or another party also hosts the game, if the form omits a host"
  ],
  "instructions_in_input": [],
  "notes": "No question was asked, because no open fact changes where a unit goes. Unit 1 is the buyer's mark inside play, so it has no native line and the route stated is neither."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.