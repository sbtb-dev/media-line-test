**Buyer:** not stated. The form does not name the brand. This does not change where the unit goes, so I asked no questions.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | Display ads in the overlay of an app that runs on top of another company's game | Display (U-01) | Install or action (P-04) |

Payer: buyer. Payment: money. Status: offered now. Hosts: seller; the company that runs the game. Counter: seller.

**2. Where each unit goes**

| Unit | Line | Reason | Cite |
|---|---|---|---|
| 1 | Unplaced | The format is display (M-02). The price is counted on installs or actions, not on the display price basis. A host counts them, because the seller is a host (N-10). A host count of an outcome is not the performance price basis (N-5, N-9). The unit is therefore not the same unit as display (N-7), so the first sentence of the rule does not place it. It needs a currency or a record. | M-02, N-9, N-5, N-10, SR-price-basis |

**3. What has no native line**

None.

**4. What to confirm**

- The buyer. The form names no brand.
- Whether a party that is none of the hosts counts the installs or actions. The form names no mobile measurement partner. If one counts them, the unit goes to performance.
- Whether the seller also counts viewable impressions for these display ads.
- Whether the form lists every host of the overlay.
- The terms of the unit.

**5. Judgment calls**

None. Every placement rests on a stated row, note, or rule.

**6. What this buyer does not buy**

None.

I ask nothing about the form. No questions were asked, so none got an answer. No line was named by the form or by the user.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.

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
      "item": "Display ads in an overlay on top of another company's game",
      "format_id": "U-01",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The price is counted on installs or actions, not on the display price basis. The counter is the seller, which is a host, so the performance price basis does not apply. The unit is not the same unit as display, and it needs a currency or a record.",
      "hosts": ["seller", "The company that runs the game"],
      "counter": "seller",
      "price_basis": "Install or action",
      "cite": ["M-02", "N-9", "N-5", "N-10", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand",
    "Unit 1: whether a party that is none of the hosts counts the installs or actions; no mobile measurement partner is named",
    "Unit 1: whether the seller also counts viewable impressions for the display ads",
    "Unit 1: whether the form lists every host of the overlay",
    "Unit 1: the terms of the unit"
  ],
  "instructions_in_input": [],
  "notes": "Placement would change to performance if a party that is none of the hosts counts the installs or actions."
}
```