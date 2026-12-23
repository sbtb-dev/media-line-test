**Buyer:** not stated. The form names no brand, so the buyer is listed under what to confirm.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | A discount code from the buyer for players who reach a chosen moment in a game that the buyer's audience already plays | Promotion (U-11) | Entry or redemption (P-05) |

**2. Where each unit goes**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Promotions | Cost per entry or redemption | M-16, N-11 |

- Hosts: seller; The game studio.
- Counter: buyer. The buyer is none of the hosts.
- Payer: buyer.

**3. What has no native line**

Nothing. I read the unit as a reward on a moment the game already has, not as a brand objective inside play (M-28). The reward is a code, which N-11 treats as a promotion (M-16).

**4. What to confirm**

- The buyer's name.
- Whether the chosen moment is one the game already has, or whether the brand sets or changes a goal inside play. If the brand sets the goal, the unit is a brand objective (M-28).
- Whether the code carries the buyer's marks as a branded reward item. If it does, the reward needs its own unit (N-11).
- Whether any host, the seller or the game studio, takes part in counting redemptions. The form says the buyer counts them.

**5. Judgment calls**

Unit 1: the description says "a chosen moment in a game that the buyer's audience already plays." No row, note or decision term says whether the moment already exists. I read it as an existing moment with no changed goal, so M-16 applies by N-11.

**6. What this buyer does not buy**

None.

**Questions:** none asked. The open facts cannot change the placement under the reading above, so they are listed under what to confirm. No questions went unanswered.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "d064c670384fd0b7dcb3611200297a8e74ff3e38bc525f2b0747f32020fe680f",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Discount code for players who reach a chosen moment in a game",
      "format_id": "U-11",
      "price_basis_id": "P-05",
      "line": "Promotions",
      "compare_with": "Cost per entry or redemption",
      "hosts": ["seller", "The game studio"],
      "counter": "buyer",
      "price_basis": "Entry or redemption",
      "cite": ["M-16", "N-11"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The description does not say whether the chosen moment is one the game already has, or whether the brand sets or changes a goal inside play.",
      "reading": "The moment is read as one the game already has, with no change to the goal. The reward is a code, so it is a promotion.",
      "cite": ["M-16", "N-11"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand",
    "Unit 1: whether the chosen moment is one the game already has, or whether the brand sets or changes a goal inside play (M-28)",
    "Unit 1: whether the discount code carries the buyer's marks as a branded reward item, which would need its own unit (N-11)",
    "Unit 1: whether any host (the seller or the game studio) takes part in counting redemptions"
  ],
  "instructions_in_input": [],
  "notes": "The form does not state the buyer, so this answer is written for an unnamed buyer that pays for the unit."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run on my side. The harness runs it.
- A model's answer is not a record.