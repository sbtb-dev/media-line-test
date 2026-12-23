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
      "item": "A discount code from the buyer for players who reach a chosen moment in a game",
      "format_id": "U-11",
      "price_basis_id": "P-05",
      "line": "Promotions",
      "compare_with": "Cost per entry or redemption",
      "hosts": ["seller", "The game studio"],
      "counter": "buyer",
      "price_basis": "Entry or redemption",
      "cite": ["M-16", "N-11", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name one",
    "Unit 1: whether the buyer sets or changes any goal in the game, or only adds its code to a moment that the game already has. If it sets a goal, the unit is a brand's objective inside play (M-28)",
    "Unit 1: whether the code carries the buyer's marks as a branded reward (reward_branded is not stated). The buyer grants the code",
    "Unit 1: the entry or redemption terms, and that the buyer counts the redemptions in its own store",
    "Unit 1: whether the game studio and the seller are the only hosts of the venue",
    "Unit 1: the terms of the deal, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "The code is a promotion (N-11, M-16). The buyer adds its reward to a moment in play. The description does not say that the buyer sets a goal."
}
```

**Summary:** The buyer is not stated. Unit 1 (the discount code) goes in **Promotions**, compared with cost per entry or redemption (M-16, N-11, SR-price-basis). I asked no questions, because no open fact changes this placement. The open facts are under "to_confirm".

- The skill version is 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in my turn. The harness runs it, and I have not seen its result.
- A model's answer is not a record.