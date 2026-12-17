```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "58dde35f8b7acedd505a9b3336cdceb48523268a11c1d69578e43525f212daa5",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A standard display banner on the menu screen of the game, priced on clicks",
      "format_id": "U-01",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The format is display. The price is counted on clicks on the banner, which is not the display price basis (viewable impressions). A click is an event on the seller's surface, not an outcome on the buyer's side, so this is not the performance price basis. The unit is not the same unit as other display units, so the first sentence of the rule does not place it. A new price basis needs a currency or a record, and the form states neither.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Clicks on the banner",
      "cite": ["M-01", "N-9", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: whether the seller also counts viewable impressions for the banner, which is the display price basis",
    "Unit 1: whether another party, such as the game's publisher, is also a host of the menu screen. The form lists only the seller (N-10)",
    "Unit 1: whether a party that is not a host counts the clicks, and whether any other seller counts clicks in the same way",
    "Unit 1: the terms of the deal, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "The format is display (U-01). The price basis differs from the format's own price basis, so the unit is unplaced under N-9. The form states no route, either a currency or a record, for the click count."
}
```

Skill version: 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this message; the harness runs it. A model's answer is not a record.