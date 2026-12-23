```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "2ff59046a4ccdfca96298a74a261875c77ab138d709a8aa84e30fefc3ed3d302",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A reward from the buyer for players who reach a chosen moment in a game, sold on verified conversions",
      "format_id": "not_stated",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The price is counted on an outcome on the buyer's side (a conversion on the buyer's own site or store), but the form does not say who counts it. The format of the unit is not stated either. The buyer adds its reward to a moment that the game already has, so this is not a brand's objective inside play (M-28).",
      "hosts": ["seller", "The game studio"],
      "counter": "not stated",
      "price_basis": "Verified conversions. The text does not define a conversion",
      "cite": ["SR-price-basis", "N-5", "N-10", "N-11"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not define a conversion. It says only that the conversion is on the buyer's own site or store.",
      "reading": "A conversion on the buyer's own site or store is read as an outcome on the buyer's side, so statement 4 of the price basis rule applies: the counter is not stated, so the unit is unplaced.",
      "cite": ["SR-price-basis", "N-5"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer. The form names no buyer (N-12).",
    "Unit 1: who counts the verified conversions: the seller, the game studio, the buyer, or another named party. If a party that is none of the hosts counts them, the price basis is performance. If a host counts them, N-9 applies.",
    "Unit 1: how a conversion is defined, and the format of the unit",
    "Unit 1: whether the buyer's discount or product reward carries the buyer's marks. If it does, the reward needs its own unit (N-11). The form says the buyer grants the reward.",
    "Unit 1: whether the reward is a code or a sample, which would be a promotion (M-16, N-11)",
    "Unit 1: the flat subscription and the share of the campaign budget are payments that the form puts under terms. Each payment that is bought for a different thing needs its own unit (S-6.1). Ask for the terms of each.",
    "Unit 1: whether the seller also counts impressions or engagement. The form says they carry no fee.",
    "The hosts of the venue: the form lists the seller and the game studio. Confirm that no other host exists."
  ],
  "instructions_in_input": [],
  "notes": "Two questions about facts were asked. No user was present, so both got no answer. They are under to_confirm."
}
```

I asked two questions. Neither got an answer, so both are under "what to confirm."

Unit 1 is unplaced. The price is counted on a conversion on the buyer's own site or store, which is an outcome on the buyer's side. The form does not say who counts it, so I cannot place the unit in performance. I did not use any line named by the form or the user. No price, recommendation, or ranking is given.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this reply. The harness runs it.
- A model's answer is not a record.