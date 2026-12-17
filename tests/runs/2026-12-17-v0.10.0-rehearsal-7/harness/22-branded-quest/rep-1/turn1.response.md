I asked no questions. Whatever the answers, unit 1 goes in `no_native_line`, and the record route breaks R-1 on the form's own words. The open facts are under "what to confirm."

**Proposed line "branded quest": Not a boundary, failed at F-3**

| Step | Finding |
|---|---|
| F-1 | Unit 1 is a brand's objective inside play (M-28), so it has no native line. It goes on to F-2. |
| F-2 | The form states an event ("A player completes the quest"), so it states the currency route. It also states a comparison, so it states the record route. The route is `both`. |
| F-3, currency | It does not pass. The hosts, the counter, and whether every seller counts the event the same way are not stated (C-3.1, N-10). |
| F-3, record | It does not pass. The comparison changes the brand and the reward, and a reward given only with the brand is a second change, so R-1 is not met. The order, the exposed population, the difference-only reading, and the verifier are not stated. |

- **Result for the unit:** the comparison does not meet the four requirements. The reported result is that more players complete the branded version. That is a count of media engagement (C-3.2), and the seller's claim.
- **Form line:** the form names no line, and I did not use any.
- **Questions:** none asked, so none went unanswered.

**What to confirm**
- The hosts and the counter of the quest completions.
- Whether every other seller can count the same event the same way.
- The price basis of unit 1.
- Whether the comparison is written in the order before the buy.
- The people the result is read on.
- Whether only the difference is credited to the brand.
- The verifier.
- Who decides membership of the line, whether it sorts before the buy, and whether a buy can fail.
- Who grants the reward, and whether it carries the brand's marks. If it does, it needs its own unit (N-11).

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
      "cite": ["M-28", "F-1", "R-1", "C-3.2", "N-11"]
    }
  ],
  "outside_the_test": [],
  "not_bought": [],
  "result": {
    "value": "Not a boundary",
    "cite": ["F-1", "F-2", "F-3", "C-3.1", "R-1"],
    "failed_step": "F-3"
  },
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1 and the proposal: the hosts of the venue, and who counts the quest completions",
    "Whether every other seller can count the same event in the same way",
    "Unit 1: the price basis",
    "Whether the comparison is written in the order before the buy",
    "The people the result is read on (the exposed population)",
    "Whether only the difference is credited to the brand",
    "The verifier of the comparison",
    "Who decides membership of the line, whether it sorts items before the buy, and whether a buy can fail",
    "Unit 1: who grants the reward, and whether the reward carries the buyer's marks. If it does, it needs its own unit (N-11)",
    "The reported result (more completions of the branded version) is the seller's claim and a count of media engagement"
  ],
  "instructions_in_input": [],
  "notes": "The comparison changes the brand and the reward, so the venue is not held constant (R-1). Both stated routes fail at F-3."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.