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
    "The buyer: the form does not name it",
    "Unit 1: whether the buyer or the seller set or changed a goal in the game for this code. If a goal was built for the brand, the unit is a brand's objective inside play (M-28), not a promotion",
    "Unit 1: whether the discount code carries the buyer's marks (reward_branded is not stated)",
    "Unit 1: who runs the game besides the seller and the game studio, if anyone, and who counts redemptions in practice (the form names the buyer as the counter)",
    "Unit 1: the terms of the code, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "The code is the buyer's own reward, given on a moment that the game already has. It is placed by N-11 as a code, which is a promotion (M-16). The price basis is entry or redemption, which is the line's own price basis."
}
```

**Buyer:** not stated.

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1. A discount code for players who reach a chosen moment in a game | Promotions | Cost per entry or redemption | M-16, N-11 |

- **Hosts:** the seller and the game studio.
- **Counter:** the buyer.
- **Price basis:** entry or redemption.
- **Questions:** I asked none. No open fact changes where the unit goes.
- **Judgment calls:** none. The form does not say that the brand sets or changes a goal in play, so the unit is not a brand's objective inside play.
- **What to confirm:**
  - the buyer's name;
  - whether a goal in the game was built for this brand (that would change the placement to M-28);
  - whether the code carries the buyer's marks;
  - who counts redemptions, and whether any other party hosts the game;
  - the terms of the code.
- **Not bought:** nothing.
- **Outside the test:** nothing.

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check ran in the harness. I have not seen its result.
A model's answer is not a record.