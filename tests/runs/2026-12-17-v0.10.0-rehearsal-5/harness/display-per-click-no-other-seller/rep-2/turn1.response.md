```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "4646ae776d642374f2767a82fa386d035e60267af4f88b4252d064b019a052e2",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A standard display banner on the menu screen of the game",
      "format_id": "U-01",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The format is display. The price is counted on clicks on the banner, not on the display price basis (viewable impressions). A click is an event on the seller's surface, not an outcome on the buyer's side, so the unit is not performance. The price basis is a new one, so the unit is not the same unit as other display units. It needs a currency or a record under the second sentence of the rule, and the form states neither. The form says no other seller sells display on this price basis.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Clicks on the banner",
      "cite": ["N-9", "SR-price-basis", "M-01"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "Unit 1: whether the seller also counts viewable impressions of the banner, which is the display price basis",
    "Unit 1: whether a party that is none of the hosts counts the clicks",
    "Unit 1: the terms of the deal, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "The form names no instruction to ignore. The buyer is not stated, but no open fact changes where the unit goes, so no question was asked."
}
```

**Buyer:** not stated.

| Unit | Format | Price basis | Hosts | Counter | Result | Cite |
|---|---|---|---|---|---|---|
| 1 | Display (U-01) | Clicks on the banner | seller | seller | Unplaced: the price basis differs from the display price basis | N-9, SR-price-basis, M-01 |

The banner is a standard creative in a slot, so the format is display (M-01). The price is counted on clicks, not on viewable impressions. A click is an event on the seller's surface, and the seller counts it. It is not an outcome on the buyer's side, so the unit is not performance. The new price basis needs a currency or a record, and the form states neither.

I asked no questions, because no open fact could change where the unit goes. Four items are listed under "what to confirm": the buyer, whether the seller also counts viewable impressions, who counts the clicks, and the terms.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.