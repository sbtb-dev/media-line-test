```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "648bb667f38175eb3bdb9d9cb39483fa4dc0b2d911dbba08fdcf8f138744b5a2",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Display ads in the overlay of an app that runs on top of another company's game",
      "format_id": "U-01",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The format is display (M-02), but the price is counted on an install or action, and the counter is the seller, which is a host. The unit is not on the display price basis (N-9). It is not the performance price basis either, because a host counts the outcome, not a party that is none of the hosts (N-5, N-10, SR-price-basis statement 3). The unit is not the same unit as other display units (N-7), so the first sentence of the rule does not place it. It needs a currency or a record.",
      "hosts": ["seller", "The company that runs the game"],
      "counter": "seller",
      "price_basis": "Install or action",
      "cite": ["M-02", "N-9", "N-10", "N-5", "N-7", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "Unit 1: whether a party that is none of the hosts (for example a mobile measurement partner) counts the installs or actions. The form names none, and the counter is the seller, a host. If one does, the unit goes in performance (N-5, N-9, N-10).",
    "Unit 1: whether the seller also counts viewable impressions, the display price basis",
    "Unit 1: which event counts as an 'install or action', and whether any other seller can count the same event the same way (C-3.1)",
    "Unit 1: whether the two hosts listed are all the hosts of the venue",
    "Unit 1: the terms of the deal, because the form gives only that no measurement partner is named"
  ],
  "instructions_in_input": [],
  "notes": "No question was asked. The open fact (the buyer) cannot change where unit 1 goes, because the form states the payer as the buyer. Placement rests on the counter, the hosts, and the price basis, which the form states."
}
```

**Buyer:** not stated. The payer of unit 1 is the buyer.

| Unit | Format | Price basis | Hosts | Counter | Result |
|---|---|---|---|---|---|
| 1 | Display (U-01) | Install or action (P-04) | seller; the company that runs the game | seller | Unplaced (N-9, N-10, SR-price-basis) |

The price is not counted on the display price basis. The outcome is counted by a host, so it is not the performance price basis. Open questions are listed under `to_confirm`. No question got an answer, and none was asked.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.