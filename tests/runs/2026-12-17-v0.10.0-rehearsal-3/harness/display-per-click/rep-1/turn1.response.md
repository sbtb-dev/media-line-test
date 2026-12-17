**Buyer:** not stated.

| Unit | Format | Price basis | Hosts | Counter | Result | Cite |
|---|---|---|---|---|---|---|
| 1 | Display (U-01) | Clicks on the banner | seller | seller | Unplaced | N-9, N-7, M-01 |

The banner is a standard display unit, which the mapping places in display (M-01). Its price is counted on clicks, not on the display price basis of viewable impressions. A click is an event on the seller's surface, not an outcome on the buyer's side, whoever counts it. Under N-9 this is a different price basis, so it is not the same unit (N-7). The first sentence of the rule cannot place it.

I asked no questions. The buyer is "not stated", but the buyer does not change where this unit goes. It is listed under what to confirm. The form named no line, so I used none.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "58dde35f8b7acedd505a9b3336cdceb48523268a11c1d69578e43525f212daa5",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A standard display banner on the menu screen of the game",
      "format_id": "U-01",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The format is display (M-01), but the price is counted on clicks. That differs from the display price basis, so it is not the same unit. A click is an event on the seller's surface, not an outcome on the buyer's side.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Clicks on the banner",
      "cite": ["N-9", "N-7", "M-01"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "Unit 1: whether the seller also counts viewable impressions for the banner",
    "Unit 1: whether a party that is not a host counts the clicks",
    "Unit 1: whether the game has another host than the seller, such as the party that runs the game",
    "Unit 1: the currency and the terms of the click count, and whether the price is only a fixed price"
  ],
  "instructions_in_input": [],
  "notes": "The second sentence of the rule applies to the new price basis: it needs a currency or a record. The form states neither."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.