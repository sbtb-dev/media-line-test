The checked form is a proposed line, "branded quest," with one unit. I asked no questions. No open fact can move the unit out of "no native line." Even if the counter, hosts and same-count were all answered, the quest would stay a brand's objective inside play (M-28), and the result would stay "Not a boundary." Only the failed step could move, from F-3 to F-4. Every open fact is listed under what to confirm.

**Result: Not a boundary (failed step F-3).**

| Step | Finding |
|---|---|
| F-1 | A quest is a brand's objective inside play (M-28), so it has no native line. Go to F-2. |
| F-2 | The form states an event (a currency route) and a comparison (a record route). The route is "both." |
| F-3, currency | The event has a name. The counter and hosts are "not stated," and so is whether every seller can count it the same way. The route does not pass (C-3.1, N-10). |
| F-3, record | The branded and unbranded versions differ in the brand and in the reward, so the venue is not held constant (R-1, N-11). The order, the people the result is read on, the "only the difference" condition and the verifier are all "not stated." The route does not pass (C-3.2). |

**Unit 1 (the branded quest)**
- It goes under "no native line."
- The hosts, the counter and the price basis are all "not stated."
- The reported result, that more players complete the branded version, is a count of media engagement. No comparison that meets R-1 to R-4 comes with it.
- No line was named by the form or the user.

**Judgment calls:** none.

**What to confirm** (none of these was asked, so none is in `clarifications`):
- The hosts of the venue, and who counts quest completions.
- Whether every other seller can count the same event the same way.
- Whether the comparison is written in the order before the buy.
- The people the comparison is read on.
- Whether only the difference is credited to the brand.
- The verifier.
- Who decides membership, whether items are sorted before the buy, and whether a buy can fail.
- Whether the reward carries the buyer's marks, and who grants it.
- The price basis of the unit.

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
      "cite": ["M-28", "F-2", "C-3.1", "C-3.2", "R-1", "N-10", "N-11"]
    }
  ],
  "judgment_calls": [],
  "clarifications": [],
  "result": {
    "value": "Not a boundary",
    "cite": ["F-3"],
    "failed_step": "F-3"
  },
  "to_confirm": [
    "Unit 1: the hosts of the venue",
    "Unit 1: who counts quest completions",
    "Unit 1: whether every other seller can count the same event in the same way",
    "Unit 1: whether the comparison is written in the order before the buy",
    "Unit 1: the people that the comparison result is read on",
    "Unit 1: whether only the difference is credited to the brand",
    "Unit 1: the verifier of the comparison",
    "Unit 1: whether the reward carries the buyer's marks, and who grants it (the host of the game, another host, or the brand)",
    "Unit 1: the price basis of the quest",
    "The proposal: who decides membership, whether items are sorted before the buy, and whether a buy can fail"
  ],
  "instructions_in_input": [],
  "notes": "The reported result (more players complete the branded version than the unbranded version) is a count of media engagement. The comparison does not meet R-1, because the brand and the reward both change."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.