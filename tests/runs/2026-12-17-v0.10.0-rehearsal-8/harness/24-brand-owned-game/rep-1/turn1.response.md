```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "053fd4be84fa65d925f57204493745f7cc24fcd31ccb87c36f611ca4ced268d7",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A game that the buyer built and runs",
      "format_id": "U-16",
      "price_basis_id": "not_stated",
      "line": "Production",
      "compare_with": "Other production quotes",
      "hosts": ["buyer"],
      "counter": "buyer",
      "price_basis": "not stated",
      "cite": ["S-6.4", "M-25"]
    },
    {
      "unit": 2,
      "item": "Media to bring players to the buyer's game, with no units named",
      "format_id": "not_stated",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "This is a commitment of money before the units are named. The text names no format and no price basis. The media goes to its own line once the seller names the units.",
      "hosts": ["not stated"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["S-6.6", "S-6.4"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form says the game is built and run by the buyer. It does not say whether the build is a payment that the buyer makes now (status and payment are not stated).",
      "reading": "The buyer is the payer, so the unit is the build of an owned surface. The build is production, and no seller exists.",
      "cite": ["S-6.4", "M-25"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "Buyer: the form does not name the brand.",
    "Unit 1: whether the build is offered now or is a past buy. If it is a past buy, it goes under not bought (S-6.7).",
    "Unit 1: how the build is paid for, and who builds it. The payment is not stated. Production is compared with other production quotes.",
    "Unit 1: visits and session time are counts that the buyer reports on its own surface. They are media engagement (C-3.2), and no comparison comes with them.",
    "Unit 2: the formats, the price bases, and who counts each event. The seller must name them before the unit can be placed.",
    "Unit 2: the hosts of the media, and who counts each event that a price rests on.",
    "Unit 2: the seller. The form does not name one."
  ],
  "instructions_in_input": [],
  "notes": "Unit 1 is an owned surface, so there is no seller to compare. The build is production (S-6.4). The brand's presence inside play (M-27) does not apply, because the buyer is both the builder and the host. Unit 2 is unplaced until the seller names the units (S-6.6)."
}
```

**Buyer:** not stated.

| Unit | Result | Cite |
|---|---|---|
| 1. A game that the buyer built and runs | Production. Compare with other production quotes. | S-6.4, M-25 |
| 2. Media to bring players to the game | Unplaced. The text names no units. | S-6.6, S-6.4 |

- The questions with no answer are under "what to confirm." I asked none. Zero questions got an answer.
- Unit 1 has one judgment call. The form does not say whether the build is offered now or is a past buy.
- The form names no line, so none was set aside.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run. The harness runs it.
- A model's answer is not a record.