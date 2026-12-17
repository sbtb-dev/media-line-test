```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "8bbcb9d181a60049d42793526ca55c408b36335d8d5abade923c81b4ec3a15db",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A playable ad that lets players try the buyer's app in 30 seconds",
      "format_id": "U-05",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The price is counted on an install or action, which is an outcome on the buyer's side. The form does not say who counts it. Performance needs a counter that is none of the hosts, so the unit cannot be placed until the counter is known.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "Install or action",
      "cite": ["M-06", "SR-price-basis", "N-5", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: who counts the installs or actions. If a party that is none of the hosts counts them, the unit goes in Performance. If the seller counts them, N-9 applies and the unit is unplaced.",
    "Unit 1: whether the seller is the only host. The form lists only the seller, and the playable may run inside a game or app that another party runs.",
    "Unit 1: whether the seller also counts the format's own price basis (viewable impressions or completed views)",
    "Unit 1: the terms of the deal, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "The question about the counter got no answer. It is listed under to_confirm only."
}
```

**Buyer:** not stated.

| Unit | Description | Format | Price basis | Hosts | Counter | Result | Cite |
|---|---|---|---|---|---|---|---|
| 1 | A playable ad that lets players try the buyer's app in 30 seconds | Playable (U-05) | Install or action (P-04) | seller | not stated | Unplaced | M-06, SR-price-basis, N-5, N-10 |

**Why unit 1 is unplaced.** The price is counted on an outcome on the buyer's side. A playable on this price basis is placed in Performance only if a party that is none of the hosts counts the installs or actions. The form does not name the counter, so the unit is unplaced (SR-price-basis, statement 4). I did not guess a counter.

**What has no native line:** nothing.

**What this buyer does not buy:** nothing.

**Judgment calls:** none. The placement rests on stated rules.

**What to confirm**
- The buyer. The form names no brand.
- Who counts the installs or actions of unit 1.
- Whether the seller is the only host of unit 1.
- Whether the seller also counts viewable impressions or completed views.
- The terms of the deal.

I asked one question, and it got no answer. It is under "what to confirm."

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.