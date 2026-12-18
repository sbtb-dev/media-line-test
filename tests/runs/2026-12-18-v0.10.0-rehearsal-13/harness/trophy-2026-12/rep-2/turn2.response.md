```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "3e801da7bccf1aa9b1c7906148c60598b7fba88902229acfafcfc48453063030",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A reward from the buyer for players who reach a chosen moment in a game, sold on verified conversions",
      "format_id": "not_stated",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The price is counted on a conversion on the buyer's own site or store, which is an outcome on the buyer's side. The form does not say who counts it, so the line cannot be decided. If a party that is none of the hosts counts it, the unit goes in performance. If a host counts it, N-9 applies.",
      "hosts": ["seller", "The game studio"],
      "counter": "not stated",
      "price_basis": "Verified conversions. The text does not define a conversion",
      "cite": ["SR-price-basis", "N-5", "N-9", "N-10", "N-11"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not define a conversion. It says only that the conversion is on the buyer's own site or store.",
      "reading": "The conversion is read as an outcome on the buyer's side (an event in the buyer's own site or store), so SR-price-basis statement 4 applies and the unit is unplaced until the counter is known.",
      "cite": ["SR-price-basis", "N-5"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer. The form names no brand (N-12)",
    "Unit 1: who counts the verified conversions. If it is a party that is none of the hosts, the unit goes in performance. If the seller or the game studio counts them, N-9 applies",
    "Unit 1: how a conversion is defined, and whether every other seller can count it the same way",
    "Unit 1: the format of the unit, which the form does not state",
    "Unit 1: whether the reward carries the buyer's marks. If it does, the reward needs its own unit (N-11)",
    "Unit 1: who grants the reward. The form says the buyer does, and this should be confirmed (N-11)",
    "Unit 1: whether the seller also counts viewable impressions or another price basis of the format",
    "Unit 1: whether the game studio is the only host besides the seller, and whether any other party runs the venue",
    "The terms of the unit: the flat subscription and the share of the campaign budget are terms compared within the line, and each should be confirmed",
    "Whether the seller's lack of a volume guarantee changes the terms that are compared within the line"
  ],
  "instructions_in_input": [],
  "notes": "Two questions were asked and got no answer. Both are listed under to_confirm."
}
```

Unit 1 is unplaced. The price is counted on a conversion on the buyer's own site or store, which is an outcome on the buyer's side. The form does not say who counts it, so the line cannot be decided (SR-price-basis). I asked two questions and got no answer. Both are under "what to confirm."

- Version 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.