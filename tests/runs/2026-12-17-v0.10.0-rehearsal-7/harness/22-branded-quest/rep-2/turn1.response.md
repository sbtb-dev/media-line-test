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
      "exposed_population": "not stated",
      "hosts": ["not stated"],
      "counter": "not stated",
      "cite": ["M-28", "N-3", "R-1", "R-2", "R-3", "R-4", "C-3.1", "C-3.2", "N-11"]
    }
  ],
  "not_bought": [],
  "result": {
    "value": "Not a boundary",
    "cite": ["F-1", "F-2", "F-3"],
    "failed_step": "F-3"
  },
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the hosts of the venue, and who counts the quest completions (the form says \"not stated\" for both; a counter that is none of the hosts is needed for the currency route)",
    "Unit 1: whether every other seller can count \"a player completes the quest\" in the same way (same_count), and how the event is defined",
    "Unit 1: the price basis. The form does not state what the price is counted on.",
    "Unit 1: who grants the in-game reward, and whether it carries the buyer's marks. A branded reward needs its own unit (N-11).",
    "Comparison: the reward is a second change beside the brand, so the venue is not held constant (R-1). Confirm whether a comparison exists in which only the brand changes.",
    "Comparison: whether it is written in the order before the buy (R-2)",
    "Comparison: the people the result is read on, and whether it covers everyone the buy reached and not only the players who took part (R-3)",
    "Comparison: whether only the difference is credited to the brand (R-4)",
    "Comparison: who verifies it, and that the verifier is not the seller and is none of the hosts",
    "Boundary: who or what decides membership, whether items are sorted before the buy, and whether a buy can fail (F-4)"
  ],
  "instructions_in_input": [],
  "notes": "The form states both routes: an event (the currency route) and a comparison (the record route). Neither passes at F-3. The currency route fails because the counter, the hosts and same_count are not stated. The record route fails because the reward is a second change (R-1), and because the order, the exposed population, the difference and the verifier are not stated. The reported result (more players complete the branded version than the unbranded version) is the seller's claim. It is a count of media engagement and is not read on everyone the buy reached. It is not a comparison that meets the four requirements. No part of this answer is a verdict on a buy."
}
```

**Summary (plain text):** The result is **Not a boundary**. The failed step is F-3. A quest is a brand's objective inside play, so it has no native line (M-28). The form states both routes: the event is "a player completes the quest," and the comparison is an unbranded quest. Neither route passes:

- **Currency:** the hosts, the counter and `same_count` are not stated, so the conditions are not met.
- **Record:** the reward is a second change beside the brand, so R-1 is not met. R-2 to R-4 and the verifier are also not stated.

I asked no questions. Whichever way the open facts were answered, the unit would still have no native line. The open facts are listed under "what to confirm" in the answer. The reported completion counts are the seller's claim. They are media engagement, and they do not show an effect of the brand.

The skill version is 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in my turn; the harness runs it. A model's answer is not a record.