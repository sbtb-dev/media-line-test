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
      "item": "A buyer's discount code for players who reach a chosen moment in a game",
      "format_id": "not_stated",
      "price_basis_id": "P-05",
      "unplaced": true,
      "reason": "The form does not say whether the chosen moment is one that the game already has without the buyer (the code is then a promotion) or a goal that the buyer sets or changes inside play (a brand's objective, M-28). The question got no answer, so the unit stays unplaced.",
      "hosts": ["seller", "The game studio"],
      "counter": "buyer",
      "price_basis": "Entry or redemption",
      "cite": ["M-28", "M-16", "N-11"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: whether the chosen moment is one that the game already has without the buyer, or a goal that the buyer sets or changes inside play. If the game already has it, the code is a promotion (M-16, N-11) priced on entry or redemption. If it is a goal built for the buyer, it is a brand's objective inside play (M-28), with no native line.",
    "Unit 1: whether the discount code carries the buyer's marks (reward_branded is not stated). If it does, N-11 says the reward needs its own unit.",
    "Unit 1: what the seller is paid for, and the format of the unit, because the form states neither",
    "Unit 1: who sets the chosen moment, and who detects that a player reached it",
    "Unit 1: whether the hosts are only the seller and the game studio, and whether the buyer's own store is a host of the redemption"
  ],
  "instructions_in_input": [],
  "notes": "One question was asked and got no answer. It is under to_confirm."
}
```

**Buyer:** not stated.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | A discount code from the buyer for players who reach a chosen moment in a game that the buyer's audience already plays | Not stated | Entry or redemption (P-05) |

**2. Where each unit goes**

| Unit | Line | Reason | Cite |
|---|---|---|---|
| 1 | Unplaced | The form does not say whether the moment is one the game already has or a goal set for the buyer. | M-28, M-16, N-11 |

- Hosts: seller; The game studio.
- Counter: buyer.
- Price basis: Entry or redemption.

**3. What has no native line**

Nothing is listed here. If the moment is a goal that the buyer sets, the unit moves here (M-28).

**4. What to confirm**

- The buyer.
- Whether the chosen moment is one that the game already has without the buyer, or a goal built for the buyer.
- Whether the code carries the buyer's marks.
- What the seller is paid for, and the format of the unit.
- Who sets the moment and who detects that a player reached it.
- Whether there are other hosts, including the buyer's own store.

One question was asked and got no answer. It is under "what to confirm."

**5. Judgment calls**

None.

**6. What this buyer does not buy**

None.

Skill version: 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this conversation. The harness runs it. A model's answer is not a record.