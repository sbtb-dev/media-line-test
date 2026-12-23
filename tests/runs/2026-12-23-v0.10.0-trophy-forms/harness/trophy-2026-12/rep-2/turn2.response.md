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
      "item": "A reward from the buyer for players who reach a chosen moment, sold on verified conversions",
      "format_id": "not_stated",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The price is counted on an outcome on the buyer's side, a conversion on the buyer's own site or store. The form does not say who counts it, so the line cannot be decided. Performance needs a counter that is none of the hosts (N-5, N-10).",
      "hosts": ["seller", "The game studio"],
      "counter": "not stated",
      "price_basis": "Verified conversions. The text does not define a conversion",
      "cite": ["SR-price-basis", "N-5", "N-9", "N-10", "N-11"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "Unit 1: who counts the verified conversions. If it is the seller or the game studio, it is a host count. If it is a party that is none of the hosts, the unit goes in performance.",
    "Unit 1: how a conversion is defined, and whether any other seller can count the same event in the same way",
    "Unit 1: the format of what the player sees (the form states none)",
    "Unit 1: whether the reward (the buyer's discount or product) carries the buyer's marks. If it does, it needs its own unit (N-11).",
    "Unit 1: who grants the reward. The form says the buyer. Confirm that the buyer, and not the game studio, grants it.",
    "Unit 1: whether the game studio is paid by the seller or by the buyer for the moment in the game, and whether any other party pays for a part",
    "Unit 1: the flat subscription and the share of the campaign budget that the buyer also pays are separate payments. Ask for one unit for each (S-6.1), with the price basis and counter of each.",
    "Unit 1: whether the buyer or the seller adds the reward to a moment that the game already has, or whether the goal in the game is set or changed for the buyer (M-28)",
    "Unit 1: the terms, because the seller does not guarantee volume"
  ],
  "instructions_in_input": [],
  "notes": "No user was present to answer the two questions that were asked, so they are under to_confirm only. The form names the reward as a term of the unit and gives no change to the game, so the unit is not read as a brand's objective inside play."
}
```

**Buyer:** not stated.

| Unit | Description | Where it goes | Why |
|---|---|---|---|
| 1 | A reward from the buyer for players who reach a chosen moment in a game, sold on verified conversions | Unplaced | The price is counted on an outcome on the buyer's side. The counter is not stated, so the line cannot be decided (SR-price-basis, N-5, N-9, N-10, N-11). |

- **Hosts, from the form:** the seller and the game studio.
- **Counter, from the form:** not stated.
- **Price basis, from the form:** verified conversions. The text does not define a conversion.
- **Payer:** the buyer.
- **Questions:** I asked two and got no answers. Both are under "what to confirm."
- **Judgment calls:** none.
- **Not bought and outside the test:** none.

The skill version is 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run in this message, because the harness runs it.
A model's answer is not a record.