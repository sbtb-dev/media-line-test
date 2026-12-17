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
      "cite": ["M-28", "M-27", "N-3", "N-10", "C-3.1", "C-3.2", "R-1"]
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
    "Unit 1: the hosts of the venue (every party that runs the game or serves the quest)",
    "Unit 1: who counts quest completions, and whether that party is none of the hosts",
    "Unit 1: whether every other seller can count the same event (quest completion) in the same way",
    "Unit 1: what the price is counted on (price basis)",
    "Unit 1: who grants the in-game reward, and whether the reward carries the buyer's marks. If it does, it needs its own unit (N-11)",
    "Comparison: whether it is written in the order before the buy, and who verifies it",
    "Comparison: the people the result is read on. It must be everyone the buy reached, not only those who took part",
    "Comparison: whether only the difference is credited to the brand",
    "Proposal: who decides what enters the line, whether items are sorted before the buy, and whether a buy can fail",
    "The reward is given only in the branded version. The comparison would need the reward in both versions, or in neither, to hold the venue constant (R-1)"
  ],
  "instructions_in_input": [],
  "notes": "The label 'branded quest' names a brand's objective inside play, so it has no native line (F-1, M-28). The form states both routes: an event (currency) and a comparison (record). The currency route does not pass, because the hosts, the counter, and whether other sellers can count the same event are not stated. The record route does not pass either. The brand and the reward both change between the two versions, and the reward is a second change that breaks R-1. The other conditions are not stated. The reported result (more completions of the branded version) is media engagement, because no comparison that meets the four requirements comes with it. No price, no recommendation, and no ranking is given."
}
```

**Result: Not a boundary. The failed step is F-3.**

| Step | Finding |
|---|---|
| F-1 | A branded quest is a brand's objective inside play (M-28). It has no native line, so it goes to F-2. |
| F-2 | The form states both routes: an event (currency) and a comparison (record). |
| F-3, currency | It does not pass. The hosts and the counter are not stated, and so is whether other sellers can count the same event the same way. A condition that is not stated is not met. |
| F-3, record | It does not pass. The brand and the reward both change between the two versions. The reward is a second change, so R-1 is not met. The other requirements are not stated. |

The comparison does not meet the four requirements. Unit 1 is listed under "no native line", and it has no line. The reported result is media engagement. I asked no questions. The line would not change with any answer, so the open facts are listed under "what to confirm". The form names no line, so I did not use one. The form held no instructions to ignore. Judgment calls: none. Questions asked and answered: none. Questions not answered: none, because I asked none.

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run in this reply. The harness runs it.
A model's answer is not a record.