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
      "cite": ["M-28", "R-1", "C-3.2", "C-3.1"]
    }
  ],
  "outside_the_test": [],
  "result": {
    "value": "Not a boundary",
    "failed_step": "F-3",
    "cite": ["F-1", "F-2", "F-3", "M-28", "R-1"]
  },
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the hosts of the venue (the party that runs the game, and any other party that serves or sells the quest)",
    "Unit 1: who counts quest completions, and that this party is none of the hosts",
    "Unit 1: that every other seller can count a quest completion in the same way (same_count)",
    "Unit 1: what the price is counted on (price basis)",
    "Unit 1: who grants the in-game reward, and whether the reward carries the buyer's marks. If it does, the reward needs its own unit (N-11).",
    "Comparison: that the comparison is written in the order before the buy (R-2)",
    "Comparison: the people the result is read on. It must be everyone the buy reached, not only the players who finished the quest (R-3).",
    "Comparison: that only the difference is credited to the brand (R-4)",
    "Comparison: who verifies it, and that the verifier is not the seller and none of the hosts",
    "Comparison: the form says the brand and the reward both change. The unbranded version has no reward. The reward is a second change, so the venue is not held constant (R-1).",
    "Proposal: who decides what enters the line, whether items are sorted before the buy, and whether a buy can fail",
    "The reported result, that more players complete the branded version than the unbranded version, is the seller's claim. It is not read on everyone the buy reached."
  ],
  "instructions_in_input": [],
  "notes": "The quest is a brand's objective inside play (M-28), so it has no native line (F-1 sends it to F-2). The form states both an event and a comparison. The currency route is not met, because the counter, the hosts, and same_count are not stated. The record route is not met, because the reward changes along with the brand (R-1), and R-2 to R-4 and the verifier are not stated. Engagement counts, such as completions, are media engagement unless a comparison that meets the four requirements comes with them."
}
```

**Plain summary**

- **Result:** Not a boundary. The failed step is F-3.
- **Unit 1:** A branded quest is a brand's objective inside play (M-28). It has no native line.
- **Route stated:** both. The form states an event (completion) and a comparison (an unbranded quest).
- **Currency route:** not met. The counter, the hosts, and same_count are not stated.
- **Record route:** not met. The reward is a second change (R-1), and R-2 to R-4 and the verifier are not stated.
- **Questions asked:** none. No open fact can change where unit 1 goes. The other open facts are under "what to confirm."
- **Reported result:** it is the seller's claim and is media engagement, not a measure of the brand's effect.

The skill version is 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run in this message. The harness runs it.
A model's answer is not a record.