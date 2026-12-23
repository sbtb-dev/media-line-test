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
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand (N-12)",
    "Unit 1: whether the buyer sets or changes a goal inside play, such as a challenge or quest built for the brand. The description does not say so, so the unit is read as a reward on a moment the game already has. If the brand does set a goal, the unit is a brand's objective inside play (M-28).",
    "Unit 1: whether the discount code carries the buyer's marks (reward_branded is not stated). If it is a branded reward item granted inside play, it is a separate thing bought (N-11).",
    "Unit 1: who grants the code. The form says the buyer. Confirm this with the seller and the game studio.",
    "Unit 1: the terms of the code, such as length, floor, and guarantee, and who the seller is (the form does not name the seller)"
  ],
  "instructions_in_input": [],
  "notes": "The code is a promotion (N-11, M-16). The buyer counts redemptions in its own store, so the counter is not a host. Any count of players who reach the moment is media engagement, because no comparison comes with it."
}
```

**Summary.** Buyer: not stated. Unit 1 goes in Promotions (M-16, N-11), compared on cost per entry or redemption. The hosts are the seller and the game studio. The buyer counts the redemptions. There are no judgment calls. No questions were asked, because no open fact changes the placement. Open facts are listed under "to_confirm".

Version 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run. A model's answer is not a record.