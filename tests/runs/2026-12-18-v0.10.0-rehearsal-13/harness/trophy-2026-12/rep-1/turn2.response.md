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
      "item": "Buyer's reward for players who reach a chosen moment in a game, sold on verified conversions",
      "format_id": "not_stated",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The price is counted on verified conversions on the buyer's own site or store, which is an outcome on the buyer's side. The form does not say who counts them, so the line cannot be decided.",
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
      "gap": "The form does not define a conversion. It says only that the conversion is on the buyer's own site or store.",
      "reading": "A conversion on the buyer's own site or store is read as an outcome on the buyer's side. Since the counter is not stated, the unit stays unplaced.",
      "cite": ["SR-price-basis", "N-5"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer. The form names none (N-12)",
    "Unit 1: who counts the verified conversions. Performance needs a counter that is none of the hosts (the seller and the game studio) (N-5, N-10)",
    "Unit 1: how a conversion is defined",
    "Unit 1: the format of the unit",
    "Unit 1: whether the reward (the buyer's discount or product) carries the buyer's marks. If it does, it needs a unit of its own (N-11)",
    "Unit 1: whether the flat subscription and the share of the campaign budget are separate payments that need units of their own (S-6.1)",
    "Unit 1: whether the game studio is paid on the buy",
    "Unit 1: whether the seller also counts impressions or engagement. Any such count is media engagement (C-3.2)"
  ],
  "instructions_in_input": [],
  "notes": "Two questions were asked, about the counter and whether the reward is branded. Neither got an answer. Both are under to_confirm."
}
```

Summary for the reader:

| Unit | Line | Reason | Cite |
|---|---|---|---|
| 1. Buyer's reward for players who reach a chosen moment, sold on verified conversions | Unplaced | The price is on an outcome on the buyer's side, but the counter is not stated. | SR-price-basis, N-5, N-10 |

- **Buyer:** not stated.
- **Hosts:** the seller and the game studio.
- **Questions:** two got no answer. They are under "what to confirm" in the answer. They ask who counts the conversions and whether the reward is branded.
- **Lines:** the form and I named no line, so none was used.

The skill version is 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run in this conversation.
A model's answer is not a record.