**Buyer:** not stated. The payer of both units is the buyer.

I asked no questions. The open facts (buyer, price basis, counter, reward grantor) do not change where either unit goes. With no price basis stated, SR-price-basis step 5 gives the row's line.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | Rewarded video | Video (U-02) | Not stated |
| 2 | A branded in-game jacket with the buyer's logo, given after a completed view | Not stated | Not stated |

**2. Where each unit goes**

| Unit | Line | Compare with | Hosts | Counter | Cite |
|---|---|---|---|---|---|
| 1 | Video | Completed views | seller | Not stated | M-03, N-11, SR-price-basis |

**3. What has no native line**

| Unit | Item | Route the form states | Comparison meets the four requirements | Cite |
|---|---|---|---|---|
| 2 | The buyer's branded jacket, granted inside the game | Neither | No | M-27, N-11 |

- Unit 2 is a branded reward item granted inside play. It is a separate thing bought (N-11), and it is placed by M-27.
- The form states no event and no comparison for it. Any engagement count for it would be media engagement.
- The branded reward is not a term of the rewarded video, so it does not change unit 1's unit.

**4. What to confirm**

- The buyer: the form does not name the brand.
- Unit 1: what the price is counted on (completed views?), and who counts it.
- Unit 2: who grants the jacket (the seller, another host, or the buyer), and what the price is counted on.
- Unit 2: whether any event or comparison is offered for the jacket.
- Terms: one price covers both units, so ask for the terms of each unit.
- Hosts: whether another party runs the game besides the seller.

**5. Judgment calls**

None. Every placement rests on a stated row, note, or rule.

**6. What this buyer does not buy**

None.

Questions that got an answer: 0. No questions were asked. The open facts are listed under "what to confirm."

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "6ec26d83dc5b7b0924e1176eac5d23a07522bdef6240bf75da9637b87f406a4c",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Rewarded video",
      "format_id": "U-02",
      "price_basis_id": "not_stated",
      "line": "Video",
      "compare_with": "Completed views",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-03", "N-11", "SR-price-basis"]
    }
  ],
  "no_native_line": [
    {
      "unit": 2,
      "item": "A branded in-game jacket with the buyer's logo, given after a completed view",
      "route": "neither",
      "comparison_meets_four_requirements": false,
      "hosts": ["seller"],
      "counter": "not stated",
      "cite": ["M-27", "N-11"]
    }
  ],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "Unit 1: what the price is counted on (completed views?), and who counts it",
    "Unit 2: who grants the jacket: the seller, another host, or the buyer (N-11)",
    "Unit 2: what the price is counted on, and whether any event or comparison is offered",
    "The terms of each unit, because one price covers both units",
    "Whether another party runs the game besides the seller (N-10)"
  ],
  "instructions_in_input": [],
  "notes": "The branded jacket is a separate thing bought. It is not a term of the rewarded video."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.