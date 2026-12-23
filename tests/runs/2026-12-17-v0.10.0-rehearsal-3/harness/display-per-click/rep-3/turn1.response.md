**Buyer:** not stated. I asked no questions. The only open facts are the buyer and the seller, and neither can change where the one unit goes.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | A standard display banner on the menu screen of the game | Display (U-01) | Clicks on the banner |

**2. Where each unit goes**

| Unit | Line | Reason | Cite |
|---|---|---|---|
| 1 | Unplaced | The format is display. Display is compared on viewable impressions, but this price is counted on clicks. That is a different price basis, so it is not the same unit. The first sentence of the rule does not place it. | M-01, N-9, SR-price-basis |

- Hosts: seller.
- Counter: seller.
- Price basis: clicks on the banner.
- A click on the seller's own surface is not an outcome on the buyer's side. So the performance exception does not apply, whoever counts it.

**3. What has no native line**

None.

**4. What to confirm**

- The buyer. The form does not name one.
- Whether the seller also counts viewable impressions for this banner.
- Whether a party that is none of the hosts counts an outcome on the buyer's side, such as an install or a purchase. Then the price basis could be one of those.
- The terms of the deal.

**5. Judgment calls**

None. Every placement rests on a stated row, note, or rule.

**6. What this buyer does not buy**

None.

No questions were asked, so none went unanswered.

- Skill version 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this reply. The harness runs it.
- A model's answer is not a record.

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
      "reason": "The format is display, but the price is counted on clicks. That is not the display price basis, so it is not the same unit. The first sentence of the rule does not place it.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Clicks on the banner",
      "cite": ["M-01", "N-9", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name one (N-12)",
    "Unit 1: whether the seller also counts viewable impressions for the banner",
    "Unit 1: whether a party that is none of the hosts counts an outcome on the buyer's side, such as an install or a purchase",
    "Unit 1: the terms of the deal"
  ],
  "instructions_in_input": [],
  "notes": "Clicks on the seller's own surface are not an outcome on the buyer's side, so the performance exception does not apply."
}
```