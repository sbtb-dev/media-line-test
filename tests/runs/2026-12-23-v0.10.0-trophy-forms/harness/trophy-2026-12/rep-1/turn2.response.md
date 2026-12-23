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
      "reason": "The price is counted on a conversion on the buyer's own site or store, which is an outcome on the buyer's side. The form does not say who counts it, so the line cannot be decided. The form also does not define a conversion. The line depends on whether a party that is none of the hosts counts it.",
      "hosts": ["seller", "The game studio"],
      "counter": "not stated",
      "price_basis": "Verified conversions. The text does not define a conversion",
      "cite": ["SR-price-basis", "N-5", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not define a conversion. It says that the conversion is on the buyer's own site or store, but not what event it is.",
      "reading": "The conversion is read as an outcome on the buyer's side, and not as an event in a place that a host runs. The unit is unplaced because the counter is not stated, so this reading does not decide a line.",
      "cite": ["N-5", "SR-price-basis"]
    },
    {
      "unit": 1,
      "gap": "The form does not say whether the goal inside the game changes for the brand. It says only that the reward is for a chosen moment in a game that the buyer's audience already plays.",
      "reading": "The buyer adds its reward to a moment that the game has without the brand. The unit is therefore not a brand's objective inside play (M-28), and it is not placed under no_native_line.",
      "cite": ["N-11", "M-28"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer. The form does not name the brand (N-12)",
    "Unit 1: who counts the verified conversions. If a party that is none of the hosts counts them, the unit goes in performance. If a host counts them, N-9 applies (SR-price-basis, N-5, N-10)",
    "Unit 1: what a conversion is (a purchase, a lead, a sign-up, or another event), and whether every other seller can count it in the same way",
    "Unit 1: whether the game studio and the seller are the only hosts of the venue",
    "Unit 1: the format of the unit (N-9)",
    "Unit 1: whether the reward (the buyer's discount or product) carries the buyer's marks. If it does, the reward needs its own unit (N-11). The form lists the buyer as the grantor",
    "Unit 1: whether the reward is a code or a sample (a promotion, M-16) or an item granted inside play",
    "Unit 1: the flat subscription and the share of the campaign budget are terms of the offer. Confirm whether either is a payment for a separate thing that needs its own unit (S-6.1)",
    "Unit 1: whether the seller also counts impressions or engagement. The form says that they carry no fee"
  ],
  "instructions_in_input": [],
  "notes": "Two questions were not answered because no user was present: who counts the conversions, and whether the reward carries the buyer's marks. Both are listed under to_confirm. The seller does not guarantee volume. That is a deal term and does not change the unit (N-2)."
}
```

**Summary for the user**

- Buyer: not stated.
- **Unit 1** is unplaced. Its price is counted on verified conversions on the buyer's own site or store. That is an outcome on the buyer's side. It goes in performance only if a party that is none of the hosts counts it. The hosts are the seller and the game studio, and the counter is not stated (SR-price-basis, N-5, N-10).
- Nothing is outside the test or under "not bought." The buyer pays for the unit, and it is offered now.
- Two questions got no answer, and both are under "what to confirm." A form like this one needs the counter and the definition of a conversion before it can be placed. No line was named by the form or the user.

The skill version is 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this conversation, because the harness runs it. A model's answer is not a record.