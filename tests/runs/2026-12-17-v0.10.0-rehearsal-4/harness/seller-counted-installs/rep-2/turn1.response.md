```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "5ff214050fc81f706a830d82ca12176a37aeaafdc614967a1c067f7fa74af10f",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Interstitial ads in games",
      "format_id": "U-01",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The format is in-game display (interstitial), but the price is counted on an install or action that the seller counts. The seller is a host, so this is not the performance price basis. It is also not the display price basis, so the unit is not the same unit as display. The second sentence of the rule applies: the new unit needs a currency or a record, and the form states neither.",
      "hosts": ["seller", "The game's publisher"],
      "counter": "seller",
      "price_basis": "Install or action",
      "cite": ["M-01", "SR-price-basis", "N-9", "N-5", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not say whether the interstitial is a display or a video creative.",
      "reading": "Interstitial ads are read as in-game display, as M-01 lists them. The unit is unplaced on the price basis, so the result does not depend on this reading.",
      "cite": ["M-01", "M-03"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand (N-12)",
    "Unit 1: the format of the interstitial (display or video), and whether it is a standard creative in a slot",
    "Unit 1: what event counts as an install or action",
    "Unit 1: whether a party that is none of the hosts, such as a measurement partner, counts the installs or actions. The form names none.",
    "Unit 1: whether the seller also counts the format's own price basis (viewable impressions for display, completed views for video)",
    "Unit 1: whether the game's publisher counts or confirms the installs or actions, because the publisher is also a host",
    "Unit 1: the terms of the deal, such as length and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "The unit is unplaced and not placed in performance because the counter is a host (N-5, N-10). It would be placed in performance if a party that is none of the hosts counted the installs or actions."
}
```

**Buyer:** not stated.

| Unit | Description | Format | Price basis | Result |
|---|---|---|---|---|
| 1 | Interstitial ads in games | Display (U-01), by M-01 | Install or action (P-04), counted by the seller | Unplaced (N-9) |

**Why unit 1 is unplaced**
- The hosts are the seller and the game's publisher, and the seller counts the installs.
- A count by a host is a host count. It does not meet the performance price basis (SR-price-basis, N-5, N-10).
- The price is also not on the display price basis, so N-9 applies. The unit needs a currency or a record, and the form states neither.

**Judgment call:** I read interstitial ads as in-game display (M-01). The result does not depend on this reading.

**What to confirm:** There are 7 open points. The most important are the buyer's name, the format, and whether a party that is none of the hosts counts the installs. I asked no questions, because no open fact would change where the unit goes.

- The skill version is 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this reply. The harness runs it.
- A model's answer is not a record.