```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "bc17ac1579fb82311d6d26542e84573b29e9249be565d4fd73e8f7f90f90b9dd",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A two-minute block of ads before one hour of cloud streaming",
      "format_id": "not_stated",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The form does not state the format. The description names a block of ads that a player watches. The price is counted on minutes of access, which is the time that the reward grants. That is not the price basis of any format in the mapping, so it claims a new price basis. The unit is not the same unit as a standard ad unit, and the first sentence of the rule does not place it. The unbranded reward is a term and does not change the unit.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "Minutes of access",
      "cite": ["N-9", "N-11", "N-2"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand",
    "Unit 1: the payer, which the form leaves as not stated",
    "Unit 1: the format of the ad block (video, display, or another) and whether another buyer's creative can take the same place",
    "Unit 1: who counts the minutes of access, and whether the seller also counts the format's own price basis, such as completed views or viewable impressions",
    "Unit 1: whether the cloud streaming service has a host other than the seller, because the form lists only the seller",
    "Unit 1: that the seller grants the reward (the form says seller), and the terms of the reward"
  ],
  "instructions_in_input": [],
  "notes": "No open fact could change where the unit goes, so no question was asked. The price is counted on the time that the reward grants (N-9, N-11). The seller counts or may count that event, and it is not an outcome on the buyer's side."
}
```

**Buyer:** not stated.

**1. What it is.** Unit 1 is a two-minute block of ads that a player watches before one hour of cloud streaming. The format is not stated. The price basis is minutes of access. The seller is a console maker.

**2. Where each unit goes.** Unit 1 is unplaced. The price is counted on minutes of access, which is the time that the reward grants, and not on a price basis of the format. This claims a new price basis, so the unit is not the same unit as other ad units (N-9). The reward is unbranded, so it is a term, and it does not change the unit (N-11, N-2). The form lists the seller as the only host, and the counter is not stated.

**3. What has no native line.** Nothing. Route stated: not applicable.

**4. What to confirm.**
- The buyer.
- The payer of unit 1.
- The format of the ad block.
- Who counts the minutes of access.
- Whether the seller also counts the format's own price basis, such as completed views or viewable impressions.
- Whether the streaming service has a host other than the seller.
- Who grants the reward (the form says the seller).

**5. Judgment calls.** None. Every placement rests on a stated note.

**6. What this buyer does not buy.** None.

No question was asked, because no open fact could change where the unit goes. I used no line named by the form or the user. I ignored no instructions.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.