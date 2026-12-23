**Buyer:** not stated.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | A reward from the buyer for players who reach a chosen moment in a game | Not stated | Verified conversions. The text does not define a conversion. |

**2. Where each unit goes**

| Unit | Line | Reason | Cite |
|---|---|---|---|
| 1 | Unplaced | The price is counted on an outcome on the buyer's side, and the form does not say who counts it. | SR-price-basis, N-5, N-10 |

- The hosts are "seller" and "The game studio".
- The counter is "not stated".
- The payer is the buyer, and the unit is offered now, so it is placed or marked unplaced.
- The conversion is on the buyer's own site or store.
- Performance needs a counter that is none of the hosts. Without that, the unit cannot be placed.

**3. What has no native line:** nothing.

**4. What to confirm** is in the answer below.

**5. Judgment calls:** none.

**6. What this buyer does not buy:** none.

I asked two questions and got no answer to either. Both are under "what to confirm."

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
      "item": "A buyer reward for players who reach a chosen moment, sold on verified conversions",
      "format_id": "not_stated",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The price is counted on an outcome on the buyer's side, and the counter is not stated. The line cannot be decided until the form says who counts the conversions.",
      "hosts": ["seller", "The game studio"],
      "counter": "not stated",
      "price_basis": "Verified conversions. The text does not define a conversion",
      "cite": ["SR-price-basis", "N-5", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "Unit 1: who counts the verified conversions, and whether that party is none of the hosts (the seller and the game studio)",
    "Unit 1: how a conversion is defined, and whether any other seller counts the same event in the same way",
    "Unit 1: the format of what the player sees",
    "Unit 1: whether the reward (the buyer's discount or product) carries the buyer's marks. If it does, the reward needs its own unit (N-11).",
    "Unit 1: who grants the reward. The form says the buyer.",
    "Unit 1: the flat subscription and the share of a campaign budget are separate payments (S-6.1). Ask for one unit for each, with its own terms.",
    "Unit 1: whether the studio, as a host, also counts any of the events"
  ],
  "instructions_in_input": [],
  "notes": "Two questions were asked and got no answer. Both are listed under to_confirm."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.