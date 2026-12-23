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
      "reason": "The price is counted on an outcome on the buyer's side (a conversion on the buyer's own site or store), and the form does not state who counts it. If a party that is none of the hosts counts it, the line is Performance. If a host counts it, N-9 applies. The format is also not stated. The reward is the buyer's own discount or product, added to a moment that the game already has, so it is not a brand objective inside play (M-28). Its line follows its price basis (N-11).",
      "hosts": ["seller", "The game studio"],
      "counter": "not stated",
      "price_basis": "Verified conversions. The text does not define a conversion",
      "cite": ["SR-price-basis", "N-5", "N-10", "N-11"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand this answer is written for",
    "Unit 1: who counts the verified conversions on the buyer's own site or store (the seller, the game studio, the buyer, or a named third party). A count by the seller or the game studio is a host count",
    "Unit 1: how a conversion is defined, and whether every other seller can count it the same way",
    "Unit 1: the format of the unit (what the player sees or does at the chosen moment)",
    "Unit 1: whether the buyer's reward carries the buyer's marks (reward_branded is not stated). If it does, the reward needs its own unit (N-11)",
    "Unit 1: the buyer also pays a flat subscription and a share of a campaign budget that the buyer sets. These are not separate units in the form. If they are separate payments, they need their own units (S-6.1)",
    "Unit 1: whether the seller or the game studio counts impressions or engagement. The form says they carry no fee"
  ],
  "instructions_in_input": [],
  "notes": "One question was asked (who counts the verified conversions). It got no answer, so it is listed under to_confirm. No price, recommendation, or ranking is given."
}
```

**Summary for the user**

- **Buyer:** not stated.
- **Unit 1:** unplaced. The price is counted on verified conversions, which are an outcome on the buyer's own site or store. The form does not say who counts them (SR-price-basis, N-5, N-10).
  - If a party that is none of the hosts counts them, the unit goes in Performance.
  - If the seller or the game studio counts them, N-9 applies, and the unit needs a currency or a record.
- **Hosts:** seller; The game studio.
- **Reward:** the buyer's discount or product. It is added to a moment that the game already has, so it is not a brand objective inside play. It is a term, or a promotion, and its line follows the price basis (N-11). The buyer grants it. Whether it carries the buyer's marks is not stated.
- **Questions:** 1 was asked, and 0 were answered. The question is under "what to confirm".
- **Judgment calls:** none.
- **Not bought or outside the test:** none.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run.
- A model's answer is not a record.