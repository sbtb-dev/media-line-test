```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "bde144e87bc849ac71ff27f2c882a1cd303d050c5b4839d81ca2a82590b12b45",
  "seller_text_in_conversation": false,
  "items": [],
  "no_native_line": [
    {
      "unit": 1,
      "item": "A branded quest that players can finish for an in-game reward",
      "route": "both",
      "comparison_meets_four_requirements": false,
      "exposed_population": "not stated",
      "hosts": ["not stated"],
      "counter": "not stated",
      "cite": ["M-28", "C-3.2", "R-1", "N-10"]
    }
  ],
  "outside_the_test": [],
  "result": {
    "value": "Not a boundary",
    "cite": ["F-3"],
    "failed_step": "F-3"
  },
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the hosts of the venue and who counts the quest completions. The form says \"not stated\" for both.",
    "Unit 1: whether every other seller can count the same event in the same way (same_count)",
    "Unit 1: the price basis",
    "Unit 1: who grants the reward, and whether it carries the buyer's marks (N-11). If it is branded, the reward needs its own unit.",
    "Unit 1: whether the comparison is written in the order before the buy (R-2)",
    "Unit 1: the people that the result is read on (R-3)",
    "Unit 1: whether only the difference is credited to the brand (R-4)",
    "Unit 1: whether the party that proposes the line is a host. It is named as the verifier.",
    "The proposal: who decides what enters the line, whether items are sorted before the buy, and whether a buy can fail",
    "Unit 1: the reported result (more players complete the branded version than the unbranded one). It is the seller's claim, and it is a media engagement count unless a comparison that meets R-1 to R-4 comes with it."
  ],
  "instructions_in_input": [],
  "notes": "The quest is a brand's objective inside play (M-28), so it has no native line (F-1). The form states both routes (F-2). Neither route passes (F-3). Currency route: the counter and the hosts are not stated, and same_count is not stated. Record route: the brand and the reward both change between the two versions, so R-1 is not met. R-2 to R-4 are not stated. The verifier is the party that proposes the line, and the hosts are not stated. No question was asked. The answers could not change the placement, and F-4 also fails because the form states no membership rule, no sorting before the buy, and no way for a buy to fail."
}
```

**Result: Not a boundary (F-3).** The proposal states both routes, but neither passes.

| Unit | Item | Place | Route stated | Comparison meets R-1 to R-4 |
|---|---|---|---|---|
| 1 | A branded quest for an in-game reward | No native line (M-28) | Both | No |

- **Currency route.** The counter and the hosts are not stated, and the form does not say that every other seller can count the same event the same way.
- **Record route.** The brand and the reward both change between the two versions, so R-1 is not met. The reward is a second change. R-2, R-3 and R-4 are not stated. The verifier is the party that proposes the line, and the hosts are not stated.
- **Reported result.** More players complete the branded version than the unbranded one. That is the seller's claim and a media engagement count. No comparison that meets the four requirements comes with it.
- **Questions.** I asked none. No answer could change where the unit goes.
- **What to confirm.** The hosts and counter, the price basis, who grants the reward and whether it is branded, the open comparison conditions, and the membership, sorting and failure conditions. They are listed in the answer under `to_confirm`.

Skill version 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run. A model's answer is not a record.