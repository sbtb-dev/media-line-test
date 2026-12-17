```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "717686d1b14809bc1d85fd6d06cd1b87ea12353eacb45326f80687b67901aa9c",
  "seller_text_in_conversation": false,
  "items": [],
  "no_native_line": [
    {
      "unit": 1,
      "item": "A branded quest that players can finish for an in-game reward",
      "route": "both",
      "comparison_meets_four_requirements": false,
      "hosts": ["not stated"],
      "counter": "not stated",
      "exposed_population": "not stated",
      "cite": ["M-28", "N-3", "N-10", "N-11", "C-3.1", "C-3.2", "R-1", "R-2", "R-3", "R-4"]
    }
  ],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "result": {
    "value": "Not a boundary",
    "cite": ["F-1", "F-2", "F-3"],
    "failed_step": "F-3"
  },
  "to_confirm": [
    "Unit 1: the hosts of the venue where the quest runs",
    "Unit 1: who counts quest completions, and whether that party is none of the hosts (N-10)",
    "Unit 1: whether every other seller can count a quest completion in the same way (same_count, C-3.1)",
    "Unit 1: whether the comparison is written in the order before the buy (R-2)",
    "Unit 1: the people the result is read on, and whether they are everyone the buy reached (R-3)",
    "Unit 1: whether only the difference is credited to the brand (R-4)",
    "Unit 1: who verifies the comparison, and whether that party is not the seller and none of the hosts",
    "Unit 1: the reward, who grants it (the host of the game, another host, or the brand), and whether it carries the buyer's marks (N-11). A branded reward needs a unit of its own. The comparison changes the brand and the reward together, so it does not hold the venue constant (R-1).",
    "Unit 1: the price basis. The form does not state it.",
    "The proposal: who decides what enters the line, whether items are sorted before the buy, and whether a buy can fail (F-4)"
  ],
  "instructions_in_input": [],
  "notes": "The unit is a brand's objective inside play (M-28), so it has no native line. The form states both routes. The currency route fails at F-3 because the counter, the hosts, and the same count are not stated. The record route fails at F-3 because the comparison changes the reward as well as the brand, which breaks R-1, and because the order, the read-on population, the difference-only condition, and the verifier are not stated. The reported result, that more players complete the branded version than the unbranded version, is a count of media engagement (C-3.2) and the seller's claim. It is not shown to be the brand's effect."
}
```

- The skill version is 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this reply.
- A model's answer is not a record.