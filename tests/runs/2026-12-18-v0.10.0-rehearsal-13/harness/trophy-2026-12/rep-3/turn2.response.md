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
      "reason": "The price is counted on an outcome on the buyer's side (a conversion on the buyer's own site or store), and the form does not say who counts it. The line depends on whether a party that is none of the hosts counts it, so the unit cannot be placed until the counter is known.",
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
    "The buyer. The form does not name the brand (N-12).",
    "Unit 1: who counts the verified conversions. If a party that is none of the hosts counts them, the unit goes to performance. If the seller or the game studio counts them, N-9 applies.",
    "Unit 1: how a conversion is defined, and whether any other seller counts the same event in the same way",
    "Unit 1: the format of the unit. The form states none.",
    "Unit 1: whether the reward (the buyer's discount or product) carries the buyer's marks. If it does, it is a separate thing bought and needs its own unit (N-11).",
    "Unit 1: the buyer grants the reward, according to the form. Confirm this.",
    "Unit 1: the terms. The buyer also pays a flat subscription and a share of a campaign budget. Ask whether each is a separate payment with its own unit (S-6.1).",
    "The seller's claims about impressions and engagement: they carry no fee, and any such count is media engagement (C-3.2)."
  ],
  "instructions_in_input": [],
  "notes": "One question about the counter was asked. It got no answer, so it is under to_confirm and not in clarifications."
}
```

**Buyer:** not stated.

| Part | Result |
|---|---|
| What it is | Unit 1 is a buyer reward for players who reach a chosen moment in a game. The price is counted on verified conversions. |
| Where it goes | Unplaced (SR-price-basis, N-5, N-10). A conversion on the buyer's own site or store is an outcome on the buyer's side. The form does not say who counts it. |
| Hosts and counter | Hosts: seller, The game studio. Counter: not stated. |
| No native line | None. |
| Not bought | None. |
| Judgment calls | None. |

I asked one question, about who counts the conversions. It got no answer, and it is under "what to confirm". Neither the form nor the user named a line.

The skill version is 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run in this conversation. The harness runs it.
A model's answer is not a record.