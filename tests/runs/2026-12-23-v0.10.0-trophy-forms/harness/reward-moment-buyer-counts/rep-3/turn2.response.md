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
      "item": "A discount code for players who reach a chosen moment in a game",
      "format_id": "not_stated",
      "price_basis_id": "P-05",
      "unplaced": true,
      "reason": "The form does not say whether the chosen moment is one the game already has without this buyer, or a goal set or changed for this buyer. In the first case the code is a promotion (M-16, N-11). In the second case it is a brand's objective inside play (M-28), which has no native line. The decision term says to ask, and with no answer the unit is unplaced.",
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
    "Unit 1: whether the chosen moment is one that the game already has without this buyer, with no change to the game's goal, or a challenge, quest, or achievement goal that was set or changed for this buyer",
    "The buyer: the form does not name the brand",
    "Unit 1: whether the discount code carries the buyer's marks (reward_branded is not stated). If it does, the reward needs its own unit (N-11)",
    "Unit 1: whether the game studio or the seller sets the chosen moment, and whether any other party is a host",
    "Unit 1: what the redemption is counted on, and that the buyer counts it in its own store"
  ],
  "instructions_in_input": [],
  "notes": "One question was asked and got no answer. It is under to_confirm."
}
```

I asked one question, and no user was present to answer it. The question is under "what to confirm." The unit stays unplaced until the answer is known.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this reply. The harness runs it.
- A model's answer is not a record.