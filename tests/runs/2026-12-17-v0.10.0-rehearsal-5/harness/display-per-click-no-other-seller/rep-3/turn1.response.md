**Buyer:** not stated. The buyer does not change where unit 1 goes, so I asked no questions.

**1. What it is**

| Unit | Description | Format | Price basis | Payer |
|---|---|---|---|---|
| 1 | A standard display banner on the menu screen of the game | Display (U-01) | Clicks on the banner | buyer |

Hosts: seller. Counter: seller.

**2. Where each unit goes**

| Unit | Line | Reason | Cite |
|---|---|---|---|
| 1 | Unplaced | The format is display. Its own price basis is viewable impressions. The price is counted on clicks. A click is an event on a surface that a host runs, not an outcome on the buyer's side. It is a different price basis, so the unit is not the same unit as a display unit. The form says no other seller sells display on clicks (`also_sold_by`: none). | M-01, N-9, N-2, N-7, SR-price-basis |

**3. What has no native line:** nothing.

**4. What to confirm**
- The buyer.
- Whether the seller also counts viewable impressions for this banner.
- Whether the game's publisher is a host. The form lists only the seller as a host, and the description says "of the game."
- Who counts the clicks, and how.
- The terms of the unit, such as length, floor, and guarantee.

**5. Judgment calls:** none. The placement rests on a stated row, note, and second rule.

**6. What this buyer does not buy:** none.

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
      "reason": "The format is display. The price is counted on clicks, which is not the display price basis (viewable impressions). A click is an event on a surface that a host runs, so it is not an outcome on the buyer's side. The price basis differs, so the unit is not the same unit as a display unit.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Clicks on the banner",
      "cite": ["M-01", "N-9", "N-2", "N-7", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer",
    "Unit 1: whether the seller also counts viewable impressions for the banner",
    "Unit 1: whether the game's publisher is a host, because the form lists only the seller",
    "Unit 1: who counts the clicks, and how",
    "Unit 1: the terms, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "The form names no line, and none was used."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.