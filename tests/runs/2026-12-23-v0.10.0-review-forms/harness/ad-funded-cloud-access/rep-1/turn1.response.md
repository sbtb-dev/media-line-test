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
      "item": "A two-minute ad block before one hour of cloud streaming",
      "format_id": "not_stated",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The price is counted on minutes of access, which is a measure of time and not the price basis of any ad format. The form does not state the format. The reward grants the access that the price is counted on, so reading notes N-9 and N-11 apply. The unit is not the same unit as other sellers' units. It needs a currency or a record before it can be placed.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "Minutes of access",
      "cite": ["N-9", "N-11", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: the payer, which the form leaves open. It is treated as the buyer for this answer.",
    "Unit 1: the format of the ads in the block (for example video or display)",
    "Unit 1: whether the seller also counts the format's own price basis (for example completed views or viewable impressions)",
    "Unit 1: who counts the minutes of access, and whether that party is none of the hosts",
    "Unit 1: whether any other seller sells this format on minutes of access (also_sold_by)",
    "Unit 1: whether any party besides the seller hosts the venue, such as a streaming or game partner",
    "Unit 1: the terms of the block: length, frequency, and whether the one hour of streaming is the same reward for every player",
    "Unit 1: that the reward carries no brand marks and that the seller grants it (the form states this, and it is a claim)"
  ],
  "instructions_in_input": [],
  "notes": "No price, recommendation, or ranking is given."
}
```

**Buyer:** not stated.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | A two-minute block of ads that a player watches before one hour of cloud streaming | Not stated | Minutes of access |

**2. Where each unit goes**

| Unit | Line | Reason | Cite |
|---|---|---|---|
| 1 | Unplaced | The price is counted on time (minutes of access), not on the format's own price basis. The unit is not the same unit as other sellers' units. The reward is the access that the price is counted on. | N-9, N-11, SR-price-basis |

Hosts: seller. Counter: not stated. Price basis: minutes of access. The seller grants the reward, and it is unbranded. An unbranded reward is a deal term (N-11), but here the price is counted on the access it grants, so N-9 applies.

**3. What has no native line:** nothing in this offer is a brand's presence or objective inside play.

**4. What to confirm**
- The buyer, and the payer of unit 1. It is treated as the buyer for this answer.
- The format of the ads.
- Whether the seller also counts the format's own price basis.
- Who counts the minutes, and whether that party is none of the hosts.
- Whether another seller sells this format on minutes of access.
- Whether another party also hosts the venue.
- The terms of the block.

**5. Judgment calls:** none.

**6. What this buyer does not buy:** none.

I asked no questions. No open fact could change where unit 1 goes, because the unit is unplaced by N-9 whatever the format, payer, or counter is. The form named no line.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.