No open fact can change where unit 1 goes. The buyer and seller are "not stated", but neither affects the placement, so I asked no questions.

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
      "reason": "The format is display. The price is counted on clicks, which is not the display price basis (viewable impressions). The price basis differs, so the unit is not the same unit as other display units. A click is an event on the seller's surface, not an outcome on the buyer's side. The second sentence of the rule then needs a currency or a record, and the form states neither.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Clicks on the banner",
      "cite": ["M-01", "N-9", "SR-price-basis", "N-2", "N-7"]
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
    "Unit 1: whether the game's publisher or another party also hosts the menu screen. The form lists only the seller as host.",
    "Unit 1: who counts the clicks, and whether any party that is none of the hosts counts them",
    "Unit 1: the terms of the deal: length, floor, guarantee"
  ],
  "instructions_in_input": [],
  "notes": "The form names no other seller of display on a click price basis (also_sold_by is none)."
}
```

**Buyer:** not stated.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | A standard display banner on the menu screen of the game | Display (U-01) | Clicks on the banner |

**2. Where each unit goes**

| Unit | Line | Reason | Cite |
|---|---|---|---|
| 1 | Unplaced | The format is display. The price is counted on clicks, not on viewable impressions. The seller counts the clicks, and the seller is the only host listed. A click is not an outcome on the buyer's side. | M-01, N-9, SR-price-basis |

- The hosts are: seller.
- The counter is: seller.
- The price basis is: clicks on the banner.
- The form names no other seller of display on this price basis (`also_sold_by` is `none`).

**3. What has no native line:** nothing.

**4. What to confirm**

- The buyer.
- Whether the seller also counts viewable impressions for the banner.
- Whether another party, such as the game's publisher, also hosts the menu screen.
- Who counts the clicks, and whether a party that is none of the hosts counts them.
- The terms of the deal.

**5. Judgment calls:** none.

**6. What this buyer does not buy:** none.

No question went unanswered, because I asked none.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.