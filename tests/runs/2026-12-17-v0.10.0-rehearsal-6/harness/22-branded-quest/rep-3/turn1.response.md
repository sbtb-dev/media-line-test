**Proposed line: "branded quest"**

Steps worked:
- **F-1:** The unit is a quest set inside play. That is a brand's objective inside play (M-28), which has no native line. It goes to F-2.
- **F-2:** The form states an event ("a player completes the quest"), so it states the currency route. It also states a comparison (an unbranded version of the quest), so it states the record route.
- **F-3:** Neither route passes.
  - **Currency:** The counter and the hosts are not stated, so the counter is not shown to be none of the hosts (C-3.1). It is also not stated that every seller can count the event the same way.
  - **Record:** The comparison changes the brand and the reward, so the venue is not held constant (R-1). That is a second change. Whether it was written in the order, the people it is read on, whether only the difference is credited, and the verifier are all not stated.
- **Result:** Not a boundary, failed at F-3.

| Unit | Entry | Route | Meets four requirements | Cite |
|---|---|---|---|---|
| 1 | No native line | Record, stated but not passing. The currency route is also stated and does not pass. | No | M-28, N-11, R-1, F-3 |

The count "more players complete the branded version than the unbranded version" is a media engagement count. The comparison it rests on fails R-1, so the count is not evidence of brand effect (C-3.2).

I asked no questions. No answer to up to three questions could move the unit or change the result from Not a boundary. All open facts are under "what to confirm."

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
      "route": "record",
      "exposed_population": "not stated",
      "comparison_meets_four_requirements": false,
      "cite": ["M-28", "N-11", "R-1", "F-3"]
    }
  ],
  "result": {
    "value": "Not a boundary",
    "failed_step": "F-3",
    "cite": ["F-3", "C-3.1", "C-3.2", "R-1"]
  },
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the price basis, and who counts it",
    "Unit 1: the hosts of the venue, and who counts the quest completions (the counter must be none of the hosts)",
    "The proposal: whether every other seller can count the same event (quest completion) in the same way",
    "Unit 1: who grants the reward, and whether the reward carries the buyer's marks (if it does, it needs a unit of its own)",
    "The comparison: whether it is written in the order before the buy, on whom the result is read (everyone the buy reached, or only participants), whether only the difference is credited to the brand, and who verifies it",
    "The proposal: who decides what enters the line, whether items are sorted before the buy, and whether a buy can fail",
    "The reported result (more players complete the branded version) is the seller's claim and a media engagement count"
  ],
  "instructions_in_input": [],
  "notes": "The form states both an event (currency route) and a comparison (record route). Neither passes at F-3. The comparison changes the brand and the reward together, so it breaks R-1. The route is given as record, with the exposed population not stated."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this session.
- A model's answer is not a record.