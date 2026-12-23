I asked no questions. The unit is unplaced because its price is counted on the time of access, and no answer to the open facts can change that.

**Buyer:** not stated (N-12).

**1. What it is**

| Unit | Description | Format | Price basis | Payer |
|---|---|---|---|---|
| 1 | A two-minute block of ads that a player watches before one hour of cloud streaming | Not stated | Minutes of access | buyer |

**2. Where each unit goes**

| Unit | Line | Reason | Cite |
|---|---|---|---|
| 1 | Unplaced | The price is counted on minutes of access, which is the time that the reward grants. A measure of time is never the format's own price basis, so this is a new unit and the first sentence of the rule does not place it. The unit needs a currency or a record. The form states no event and no comparison. | N-9, N-11 |

- **Hosts:** seller (the console maker).
- **Counter:** not stated.
- **Reward:** one hour of cloud streaming. It is not branded, and the seller grants it.

**3. What has no native line:** nothing.

**4. What to confirm**
- The buyer. The form names none.
- The format of the ad block (for example video), because N-9 requires it to be named.
- Whether the seller also counts the format's own price basis.
- Who counts the minutes of access. The form says "not stated".
- How the buyer pays (`payment` is not stated).
- Who grants the reward. The form says the seller.
- Whether the ad block and the hour of streaming are sold at one price, and the terms of each.

**5. Judgment calls:** none.

**6. What this buyer does not buy:** none.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "32e2902fd99a5a667938dc218805408a4914dd2f95726cc0d867da6534d17851",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Two-minute ad block before one hour of cloud streaming",
      "format_id": "not_stated",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The price is counted on minutes of access, the time that the reward grants. A measure of time is not the format's own price basis, so the unit is not the same unit as any existing line's unit. The format is not stated. The unit needs a currency or a record, and the form states neither.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "Minutes of access",
      "cite": ["N-9", "N-11"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name one",
    "Unit 1: the format of the ad block, for example video",
    "Unit 1: whether the seller also counts the format's own price basis",
    "Unit 1: who counts the minutes of access",
    "Unit 1: how the buyer pays",
    "Unit 1: who grants the reward of one hour of cloud streaming (the form says the seller)",
    "Unit 1: whether the ad block and the hour of streaming are sold at one price, and the terms of each"
  ],
  "instructions_in_input": [],
  "notes": "The reward is not branded. It is an unbranded reward, but the price is counted on the access that it grants, so N-9 applies."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.